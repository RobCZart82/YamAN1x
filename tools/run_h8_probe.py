"""Run the instrumented MAME research target against an unchanged user ROM.

This is a boot observation harness, not a complete AN1x emulator or plugin.
Use with the documented research patches applied to the locked MAME source.
"""
import argparse
import hashlib
import json
import re
import os
from pathlib import Path
import subprocess
import zipfile
from rom_inspect import read_input, identify
from sci_trace import parse_sci_observation
from sci_access_trace import parse_sci_access


def summarize_trace(lines):
    pcs = [int(match.group(1), 16) for line in lines
           if (match := re.search(r"YAMANIX PC tick=\d+ pc=([0-9a-fA-F]+)", line))]
    result = {"pc_samples": len(pcs), "unique_sampled_pcs": sorted(set(pcs)),
            "h8_cpu_progress_observed": len(set(pcs) - {0}) > 1,
            "read_addresses_observed": sum("YAMANIX READ" in line for line in lines),
            "write_addresses_observed": sum("YAMANIX WRITE" in line for line in lines)}
    sci_observation = parse_sci_observation(lines)
    if sci_observation is not None:
        result["sci_observation"] = sci_observation
    sci_access = parse_sci_access(lines)
    if sci_access is not None:
        result["sci_access_observation"] = sci_access
    dsp = set()
    for line in lines:
        match = re.search(r"YAMANIX (?:READ|WRITE).*address=([0-9a-fA-F]+)", line)
        if match:
            address = int(match.group(1), 16)
            if 0x440000 <= address < 0x440060 or 0x480000 <= address < 0x480060:
                dsp.add(address)
    result["dsp_mmio_addresses_observed"] = sorted(dsp)
    sample_passes = {}
    for line in lines:
        match = re.search(
            r"YAMANIX BRIDGE_END chip=(\d+) .*sample_passes=(\d+)", line)
        if match:
            sample_passes[int(match.group(1))] = int(match.group(2))
    if sample_passes:
        result["dsp_sample_passes"] = [sample_passes.get(chip, 0) for chip in range(2)]
    midi_rx = [int(match.group(1)) for line in lines if (match := re.search(
        r"YAMANIX MIDI_RX transitions=(\d+) hardware_validated=0", line))]
    if midi_rx:
        result["midi_rx_transitions"] = midi_rx[-1]
    sci0_scr = [match.group(1) for line in lines if (match := re.search(
        r"YAMANIX SCI0_SCR write=([0-9a-fA-F]{2}) pc=", line))]
    sci0_rdr_counts = [int(match.group(1)) for line in lines if (match := re.search(
        r"YAMANIX SCI0_RDR reads=(\d+) hardware_validated=0", line))]
    sci0_rdr = [dict(read=int(match.group(1)), data=int(match.group(2), 16),
                     pc=int(match.group(3), 16)) for line in lines if (match := re.search(
        r"YAMANIX SCI0_RDR read=(\d+) data=([0-9a-fA-F]{2,4}) pc=([0-9a-fA-F]+)", line))]
    if sci0_scr or sci0_rdr_counts:
        result["sci0"] = {"scr_writes": sci0_scr,
                          "rdr_reads": sci0_rdr_counts[-1] if sci0_rdr_counts else len(sci0_rdr),
                          "rdr_samples": sci0_rdr}
    summaries = [match for line in lines if (match := re.search(
        r"LCD_SUMMARY tick=(\d+) busy_reads=(\d+) ready_reads=(\d+) commands=(\d+) data=(\d+)", line))]
    if summaries:
        summary = summaries[-1]
        result["lcd_counters"] = dict(zip(
            ["tick", "busy_reads", "ready_reads", "commands", "data_writes"], map(int, summary.groups())))
    return result


def configure_panel_profile(environment, profile):
    """Select an explicit research input profile for this run."""
    if profile not in ("unmapped", "idle-experiment", "service"):
        raise ValueError("Unknown panel profile")
    environment.pop("YAMANIX_PANEL_PROFILE", None)
    if profile != "unmapped":
        environment["YAMANIX_PANEL_PROFILE"] = profile


def cycle_window(value):
    try:
        first, last = map(int, value.split(":"))
        if not 0 <= first <= last <= 600_000_000:
            raise ValueError
        return first, last
    except ValueError as error:
        raise argparse.ArgumentTypeError("Expected ordered FIRST:LAST cycle bounds") from error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mame", type=Path, required=True)
    parser.add_argument("--rom", type=Path, required=True)
    parser.add_argument("--member")
    parser.add_argument("--observe-result-reads", action="store_true",
                        help="Capture bounded ADC result and SCI status/receive reads")
    parser.add_argument("--observe-init-reads", action="store_true",
                        help="Capture up to 16 reads per ADC/SCI device after the first timer IRQ")
    parser.add_argument("--observe-init-writes", action="store_true",
                        help="Capture up to 32 ADC/SCI configuration writes after the first timer IRQ")
    parser.add_argument("--boot-cpu-window", type=cycle_window,
                        help="Capture up to 128 CPU dispatches in inclusive FIRST:LAST cycles")
    parser.add_argument("--observe-sci1-e5-origin", action="store_true",
                        help="Capture the last E5 value change before the selected SCI1 source load")
    parser.add_argument("--observe-sci1-source-writer", action="store_true",
                        help="Capture dispatches surrounding the selected SCI1 source write")
    parser.add_argument("--observe-sci1-source-origin", action="store_true",
                        help="Track writes to the selected SCI1 writer's source byte")
    parser.add_argument("--observe-sci1-writer-input", action="store_true",
                        help="Capture the bounded input to the selected SCI1 operand write")
    parser.add_argument("--observe-sci1-operand-origin", action="store_true",
                        help="Track writes to the selected SCI1 caller input byte")
    parser.add_argument("--observe-sci1-caller-condition", action="store_true",
                        help="Capture the bounded SCI1 caller condition and continuation")
    parser.add_argument("--init-write-window", type=cycle_window,
                        help="Restrict initialization writes to inclusive FIRST:LAST CPU cycles")
    parser.add_argument("--midi-control", choices=("note-on-90-3c-64",),
                        help="Opt-in synthetic cycle-scheduled MIDI line control")
    parser.add_argument("--observe-midi-boundary", action="store_true",
                        help="Capture bounded SCI0 control/status/receive around the MIDI control")
    parser.add_argument("--midi-file", type=Path,
                        help="Optional local .mid or .syx image for the emulated MIDI IN port")
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--seconds", type=int, default=1, choices=range(1, 31))
    parser.add_argument("--dsp-profile", choices=("passive", "firmware-contract"), default="passive",
                        help="firmware-contract is experimental, not hardware-validated")
    parser.add_argument("--dms-board", choices=("absent", "installed"), default="absent",
                        help="installed grounds P92 per service schematic; absent preserves the earlier input")
    parser.add_argument("--panel-profile", choices=("unmapped", "idle-experiment", "service"),
                        default="unmapped", help="Explicit research panel input; idle-experiment returns FF")
    parser.add_argument("--bridge", type=Path,
                        help="Explicit local VOP3 register bridge library; requires firmware-contract")
    parser.add_argument("--eg-readback", choices=("zero", "an1x-level-experiment"), default="zero",
                        help="Experimental selected-channel EG level readback; requires --bridge")
    parser.add_argument("--dsp-sample-clock", choices=("disabled", "assumed-48k"), default="disabled",
                        help="Opt in to the core's unverified 48 kHz model clock; requires --bridge")
    args = parser.parse_args()
    try:
        binary = args.mame.resolve(strict=True)
        bridge = args.bridge.resolve(strict=True) if args.bridge else None
        midi_file = args.midi_file.resolve(strict=True) if args.midi_file else None
        if args.observe_sci1_operand_origin and not args.observe_sci1_caller_condition:
            raise ValueError("SCI1 operand origin requires the caller condition observer")
        if args.observe_sci1_caller_condition and not args.boot_cpu_window:
            raise ValueError("SCI1 caller condition requires a boot CPU window")
        if args.init_write_window and not args.observe_init_writes:
            raise ValueError("An initialization write window requires --observe-init-writes")
        if args.midi_control and (midi_file or args.seconds < 11):
            raise ValueError("MIDI control requires at least 11 seconds and no MIDI file")
        if args.observe_midi_boundary and not args.midi_control:
            raise ValueError("MIDI boundary observation requires the explicit MIDI control")
        if midi_file and midi_file.suffix.lower() not in (".mid", ".syx"):
            raise ValueError("--midi-file must use the .mid or .syx extension")
        if midi_file and args.seconds <= 10:
            raise ValueError("MAME starts MIDI file playback after 10 seconds; use --seconds 11 or greater")
        if bridge and args.dsp_profile != "firmware-contract":
            raise ValueError("The live bridge requires --dsp-profile firmware-contract")
        if args.eg_readback != "zero" and not bridge:
            raise ValueError("Experimental EG readback requires --bridge")
        if args.dsp_sample_clock != "disabled" and not bridge:
            raise ValueError("The experimental DSP sample clock requires --bridge")
        raw = read_input(args.rom, args.member)
        identity = identify(raw)
        if not identity["matches_known_an1x_104"]:
            raise ValueError("Expected the known AN1x 1.04 ROM; refusing unknown image")
        work = args.work.resolve()
        # Require a fresh directory so previous logs/NVRAM cannot silently affect results.
        work.mkdir(parents=True, exist_ok=False)
        roms = work / "roms"
        roms.mkdir()
        with zipfile.ZipFile(roms / "an1x.zip", "w", zipfile.ZIP_DEFLATED) as archive:
            archive.writestr("yamaha an1x 1.04.ic2", raw)
        command = [str(binary), "an1x", "-noreadconfig", "-video", "none", "-sound", "none",
                   "-nothrottle", "-skip_gameinfo", "-seconds_to_run", str(args.seconds),
                   "-rompath", str(roms), "-nonvram_save", "-log", "-noplugins",
                   "-keyboardprovider", "none", "-mouseprovider", "none",
                   "-lightgunprovider", "none", "-joystickprovider", "none"]
        if midi_file:
            command.extend(["-midiin", str(midi_file)])
        environment = os.environ.copy()
        if args.boot_cpu_window or args.observe_init_writes or args.observe_init_reads or args.observe_result_reads or args.midi_control or args.observe_midi_boundary or args.observe_sci1_writer_input or args.observe_sci1_source_origin or args.observe_sci1_source_writer or args.observe_sci1_e5_origin:
            # The matched-input comparison must not inherit unrelated experiments.
            environment = {k: v for k, v in environment.items() if not k.startswith("YAMANIX_")}
        environment.pop("YAMANIX_BOOT_CPU_WINDOW", None)
        if args.boot_cpu_window:
            environment["YAMANIX_BOOT_CPU_WINDOW"] = ":".join(map(str, args.boot_cpu_window))
        environment.pop("YAMANIX_MIDI_CONTROL", None)
        environment.pop("YAMANIX_MIDI_BOUNDARY_TRACE", None)
        if args.midi_control:
            environment["YAMANIX_MIDI_CONTROL"] = args.midi_control
        if args.observe_midi_boundary:
            environment["YAMANIX_MIDI_BOUNDARY_TRACE"] = "1"
        environment.pop("YAMANIX_RESULT_READ_TRACE", None)
        if args.observe_result_reads:
            environment["YAMANIX_RESULT_READ_TRACE"] = "1"
        environment.pop("YAMANIX_INIT_READ_TRACE", None)
        if args.observe_init_reads:
            environment["YAMANIX_INIT_READ_TRACE"] = "1"
        environment.pop("YAMANIX_INIT_WRITE_WINDOW", None)
        if args.init_write_window:
            environment["YAMANIX_INIT_WRITE_WINDOW"] = ":".join(map(str, args.init_write_window))
        environment.pop("YAMANIX_SCI1_E5_ORIGIN", None)
        if args.observe_sci1_e5_origin:
            environment["YAMANIX_SCI1_E5_ORIGIN"] = "1"
        environment.pop("YAMANIX_SCI1_SOURCE_WRITER", None)
        if args.observe_sci1_source_writer:
            environment["YAMANIX_SCI1_SOURCE_WRITER"] = "1"
        environment.pop("YAMANIX_SCI1_SOURCE_ORIGIN", None)
        if args.observe_sci1_source_origin:
            environment["YAMANIX_SCI1_SOURCE_ORIGIN"] = "1"
        environment.pop("YAMANIX_SCI1_WRITER_INPUT", None)
        if args.observe_sci1_writer_input:
            environment["YAMANIX_SCI1_WRITER_INPUT"] = "1"
        environment.pop("YAMANIX_SCI1_OPERAND_ORIGIN", None)
        if args.observe_sci1_operand_origin:
            environment["YAMANIX_SCI1_OPERAND_ORIGIN"] = "1"
        environment.pop("YAMANIX_SCI1_CALLER_CONDITION", None)
        if args.observe_sci1_caller_condition:
            environment["YAMANIX_SCI1_CALLER_CONDITION"] = "1"
        environment.pop("YAMANIX_INIT_WRITE_TRACE", None)
        if args.observe_init_writes:
            environment["YAMANIX_INIT_WRITE_TRACE"] = "1"
        environment["YAMANIX_DSP_PROFILE"] = args.dsp_profile
        environment["YAMANIX_DMS_BOARD"] = args.dms_board
        environment["YAMANIX_EG_READBACK"] = args.eg_readback
        configure_panel_profile(environment, args.panel_profile)
        environment.pop("YAMANIX_VOP3_BRIDGE", None)
        environment.pop("YAMANIX_DSP_SAMPLE_CLOCK", None)
        if bridge:
            environment["YAMANIX_VOP3_BRIDGE"] = str(bridge)
        if args.dsp_sample_clock != "disabled":
            environment["YAMANIX_DSP_SAMPLE_CLOCK"] = args.dsp_sample_clock
        with (work / "console.log").open("w") as console:
            result = subprocess.run(command, cwd=work, stdout=console, stderr=subprocess.STDOUT,
                                    timeout=120, check=False, env=environment)
        log = work / "error.log"
        lines = log.read_text(errors="replace").splitlines() if log.exists() else []
        trace = [line for line in lines if "YAMANIX" in line]
        trace_bytes = "".join(line + "\n" for line in trace).encode("utf-8")
        (work / "trace.log").write_bytes(trace_bytes)
        bridge_completed = (bool(bridge) and (work / "live-vop3-state.bin").is_file()
                            and sum("YAMANIX BRIDGE_END" in line for line in trace) == 2)
        manifest = {"rom_identity": identity, "command": command, "returncode": result.returncode,
                    "midi_control": args.midi_control,
                    "midi_boundary_observation_enabled": args.observe_midi_boundary,
                    "midi_input": ({"filename": midi_file.name, "bytes": midi_file.stat().st_size,
                                    "sha256": hashlib.sha256(midi_file.read_bytes()).hexdigest()}
                                   if midi_file else None),
                    "result_read_observation_enabled": args.observe_result_reads,
                    "init_read_observation_enabled": args.observe_init_reads,
                    "init_write_observation_enabled": args.observe_init_writes,
                    "init_write_window": list(args.init_write_window) if args.init_write_window else None,
                    "boot_cpu_window": list(args.boot_cpu_window) if args.boot_cpu_window else None,
                    "sci1_caller_condition_enabled": args.observe_sci1_caller_condition,
                    "sci1_operand_origin_enabled": args.observe_sci1_operand_origin,
                    "sci1_writer_input_enabled": args.observe_sci1_writer_input,
                    "sci1_source_origin_enabled": args.observe_sci1_source_origin,
                    "sci1_source_writer_enabled": args.observe_sci1_source_writer,
                    "sci1_e5_origin_enabled": args.observe_sci1_e5_origin,
                    "dsp_profile": args.dsp_profile, "dsp_hardware_validated": False,
                    "dms_board": args.dms_board, "panel_profile": args.panel_profile,
                    "vop3_bridge": str(bridge) if bridge else None,
                    "dsp_sample_execution": args.dsp_sample_clock != "disabled",
                    "dsp_sample_clock": args.dsp_sample_clock,
                    "dsp_sample_rate_hz": 48000 if args.dsp_sample_clock == "assumed-48k" else None,
                    "eg_readback": args.eg_readback,
                    "live_bridge_completed": bridge_completed,
                    "mame_sha256": hashlib.sha256(binary.read_bytes()).hexdigest(),
                    "bridge_sha256": hashlib.sha256(bridge.read_bytes()).hexdigest() if bridge else None,
                    "trace_lines": len(trace),
                    "trace_sha256": hashlib.sha256(trace_bytes).hexdigest(),
                    "complete_an1x_boot": False,
                    "note": "Trace proves observation only; unmapped devices remain unimplemented."}
        manifest.update(summarize_trace(trace))
        (work / "run.json").write_text(json.dumps(manifest, indent=2) + "\n")
        if result.returncode != 0 or not manifest["h8_cpu_progress_observed"]:
            raise ValueError(f"Probe did not produce a valid run; inspect {work / 'console.log'}")
        if bridge and not bridge_completed:
            raise ValueError(f"Bridge did not complete; inspect {work / 'trace.log'}")
        sample_passes = manifest.get("dsp_sample_passes")
        if args.dsp_sample_clock != "disabled" and (
                not isinstance(sample_passes, list) or len(sample_passes) != 2):
            raise ValueError(f"Sample-pass counters are missing; inspect {work / 'trace.log'}")
        if args.dsp_sample_clock != "disabled" and not all(sample_passes):
            raise ValueError(f"DSP samples did not advance on both chips; inspect {work / 'trace.log'}")
        print(json.dumps(manifest, indent=2))
    except (OSError, ValueError, subprocess.TimeoutExpired, zipfile.BadZipFile) as error:
        parser.exit(2, f"H8 probe error: {error}\n")


if __name__ == "__main__":
    main()
