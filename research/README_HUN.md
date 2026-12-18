# H8 kutatási futtató

2026-10-27: a forrásverzió és a patch-lánc megismételhető ellenőrzését a
[`prepare_mame_research.py`](../tools/prepare_mame_research.py) végzi.
Rögzített upstream commit, külön teljes MAME CI-build és az igazolás határai:
[forrásazonosítás és build](../docs/source-identity-recovery.md).
A segédprogrammal előkészített checkouton ne alkalmazzuk újra az alábbi
patch-eket; a parancssor a kézi előkészítés alternatíváját mutatja.

A `mame-headless-trace.patch` kizárólag a `docs/source-lock.json` MAME ZIP-jéből kibontott munkapéldányhoz készült. A Yamaha firmware tartalmát nem módosítja. Az upstream MAME-forrás változatlanul újra előállítható az eredeti archívumból.

Az első patch elhagyja az upstream, még nem bekötött MULCD eszközt és annak font/SVG követelményeit. A harmadik, `mame-lcd-controller.patch` valódi LC7985 vezérlőmodellt köt a H8 portjaihoz; a két változat közötti különbség mérhető a naplókban. Az első négy patch megfigyelő tapjai nem írják át az olvasási/írási adatot; az ötödik és hatodik patch kísérleti válaszai külön kapcsolhatók be, lásd lent. Az első 512 különböző olvasási és 512 írási címet rögzítik a `0x300000–0xFFFFFF` tartományban; ez nem teljes utasítás- vagy busztrace. PC-mintavételezés az első másodpercben 10 ms-onként, utána másodpercenként történik a legfeljebb 10 másodperces próbához.

macOS kutatási build (a kibontott MAME gyökerében):

```sh
patch -p1 < /absolute/path/to/mame-headless-trace.patch
patch -p1 < /absolute/path/to/mame-no-cocoa.patch
patch -p1 < /absolute/path/to/mame-lcd-controller.patch
patch -p1 < /absolute/path/to/mame-dsp-capture.patch
patch -p1 < /absolute/path/to/mame-upload-control-experiment.patch
patch -p1 < /absolute/path/to/mame-live-register-bridge.patch
patch -p1 < /absolute/path/to/mame-eg-readback-experiment.patch
patch -p1 < /absolute/path/to/mame-timed-vop3-experiment.patch
patch -p1 < /absolute/path/to/mame-midi-input.patch
patch -p1 < /absolute/path/to/mame-sci-state-observation.patch
patch -p1 < /absolute/path/to/mame-sci-access-observation.patch
patch -p1 < /absolute/path/to/mame-pks-operand-context.patch
patch -p1 < /absolute/path/to/mame-pks-source-context.patch
patch -p1 < /absolute/path/to/mame-pks-instruction-context.patch
patch -p1 < /absolute/path/to/mame-boot-irq-observation.patch
patch -p1 < /absolute/path/to/mame-boot-prefix-observation.patch
patch -p1 < /absolute/path/to/mame-boot-dispatch-window.patch
patch -p1 < /absolute/path/to/mame-panel-scan-observation.patch
patch -p1 < /absolute/path/to/mame-panel-held-control.patch
patch -p1 < /absolute/path/to/mame-idle-panel-experiment.patch
patch -p1 < /absolute/path/to/mame-init-write-observation.patch
patch -p1 < /absolute/path/to/mame-init-read-observation.patch
patch -p1 < /absolute/path/to/mame-result-read-observation.patch
patch -p1 < /absolute/path/to/mame-midi-boundary-control.patch
make SUBTARGET=yamanix SOURCES=src/mame/yamaha/yman1x.cpp OSD=mac NO_USE_MIDI=1 NO_USE_PORTAUDIO=1 USE_QTDEBUG=0 USE_TAPTUN=0 USE_PCAP=0 REGENIE=1 -j4
```

Indítás a saját projekt gyökeréből, új munkamappával:

```sh
python3 tools/run_h8_probe.py --mame /absolute/path/to/yamanix --rom '/absolute/path/to/YAMAHA AN1x 1.04.zip' --work /absolute/path/to/new-probe-directory --seconds 5
```

A futtató változatlan tartalmú, helyi kutatási ROM-ZIP-et készít, majd naplókat ment. Ezek a ROM-adatok nem valók nyilvános repositoryba. NVRAM-mentés kikapcsolva. A megfigyelés nem jelenti a teljes gép sikeres bootját: PKS letiltva, VOP3 és effektintegráció hiányos. Ez külön MAME-kutatási program, nem a pluginba linkelt CPU-könyvtár; a MAME teljes licencfeltételei érvényesek rá.

A `mame-no-cocoa.patch` a kutatási Mac-változatból elhagyja a Cocoa alkalmazásindítást, és `-video none` esetén csak memóriabeli rendercélt készít. Nem nyit ablakot és nem igényel monitort. Ezt a változatot csak a fenti headless parancssorral használjuk, nem általános MAME grafikus futtatásra. A H8 CPU vagy perifériák logikáját nem módosítja.

A `mame-lcd-controller.patch` új saját fejlécet is telepít a driver mellé; annak forrása a projekt `src/lcd_bus.h` állománya. A MAME LC7985 regiszter-, memória- és busy-időzítését változatlanul használja. Csak a nem használt grafikus karakterkészlet helyén van üres, helyi régió; a betűrajzok így nem hitelesek és nem kerülnek megjelenítésre. A firmware és a H8 mag változatlan. A patch néhány korai utasítás disassemblyjét is naplózza a kézfogás ellenőrzéséhez.

A jelenlegi mérés friss processzusú hidegindításra készült. Save-state, visszatöltés és több egymást követő szoftveres reset működését még nem validáltuk.

## PKS hívói utasítások hosszabb előtörténete — helyi jelölt

A jelenlegi helyi jelölt 65 536 előző és 2 048 következő H8-utasítás-pillanatképet
rögzít négy, statikusan azonosított PKS-hívói olvasás körül. A rögzített
MAME-forrás commitja `706dbb73281320c54d7c2f16262c1c3786f2be01`; az újonnan
fordított program kivonata
`8e87662234394eb9e8ebb69b870412e8e9be4e4e169a7512a34132ae305becc2`. Két
friss, kilenc másodperces, passzív futás egyenként 270 336 eseményt, négy teljes
ablakot, nulla elveszett sort és 328 749 nyomvonalsort eredményezett. Azonos
műszerezett bináris mellett a nyom SHA-256 mindkét futásban
`482566f32ac2509db8dc0e06cef63fd77d71dcb8e4710730cfd16ba0ff5b9645`, a
kanonikus eseménykivonat
`56087248c4027da217d9dc84f7db9f83f7fc5451a35a453e67022c7c79e82c70` volt; a
26 nem nyomvonalas jegyzékmező is megegyezett.

A hosszabb ablakban mindkét megfigyelt bemeneti olvasás előtti, megfelelő
kiválasztott bájtsávú írás szerepelt. A CPU-utasítás pillanatképe PC és időpont
alapján egyezett a külön operandusmegfigyelő CCR- és ER0–ER7-rekordjával; a
nyers CCR értelmezés nélkül marad. Ez korlátozott MAME-megfigyelés, nem adat-
szemantika, okozatiság, hardveregyezés, teljes indulás, MIDI, DSP, hang vagy
REAPER-elfogadás. A ROM változatlan maradt és Git-en kívül van.

Helyi ellenőrzés: a 14 patch-es előkészítés és a teljes macOS MAME-build
sikeres; a Release-build, CTest 139/139, Python 146/146, célzott optimalizált
audit 14/14, adattár-audit 701/201 és forrás/értesítés-lefedettség 232/5
sikerült. A módosítások nem jelentenek jogi vagy terjesztési engedélyt.

## PKS forrásbájtos környezetmegfigyelő — helyi jelölt

A tizenharmadik patch csak a CPU környezetét figyeli három forrás-RAM-szócímen,
valamint a payload- és vezérlőszó-címeken; a korlát 4096 esemény, az adatvesztés
jelzett. Passzív: nem változtatja meg a busz értékeit, a firmware-t vagy az
eszközök viselkedését. A segédfejléc a projekt `src/pks_source_context_trace.h`
fájljából készül, az elemző pedig ellenőrzi a cím/bájtsáv/érték párosítást, a
sorrendet, az időbélyegeket és a regiszter-pillanatképeket. A korlátozott helyi
evidencia a [PKS payload-útvonal dokumentumban](../docs/pks-payload-path_HUN.md)
található. Nem igazolja a PKS szemantikáját, a hardveregyezést, a teljes indulást,
a MIDI-t vagy a hangot.

## PKS operandus CPU-környezet megfigyelője

A tizenkettedik patch csak olvasó, legfeljebb 4096 eseményes pillanatképet rögzít a PC-ről, az emulált időről, a nyers CCR-ről és az ER0–ER7 regiszterekről három korábban megfigyelt, igazított RAM-szócímen. Számolja a túlcsordulást, és egyértelmű befejező láblécet ír; az ellenőrző elutasítja a hibás vagy befejezetlen kimenetet. A megfigyelő nem módosít értéket, és nem állít adatjelentést vagy hardveregyezést. A segédfejléc forrása a projekt `src/pks_operand_context_trace.h` fájlja; az előkészítés ellenőrzi az egyezést. Lásd a [korlátozott CPU-környezet jelöltet](../docs/pks-payload-path_HUN.md).

## Teljes DSP-regiszternapló

A tizenegyedik patch időbélyeges, PC-vel ellátott SCI-regiszterírásokat és
RDR-olvasásokat figyel meg. A napló korlátos; veszteséges vagy befejezetlen
felvételt az auditor elutasít. Ez nem PKS-emuláció és nem igazolt MIDI-vétel.
A teljes, tizennégy patchből álló MAME-cél fordítása és regisztrációs próbája már
sikeres a külön macOS-folyamatban; a friss SCI-hozzáféréses firmware-elfogadás még
nyitott. Részletek és következő kísérlet:
[M1 SCI-hozzáférések](../docs/m1-sci-access-milestone.md).

A negyedik patch minden olvasást és írást rögzít a `0x440000–0x4400FF` és `0x480000–0x4800FF` tartományból, a korábbi címenkénti mintavétel mellett. A CPU által látott adatot és memóriamaszkot nem módosítja. Megmarad az eseménysorrend, a nanomásodpercben megadott gépidő és a programcím. A 200 000 eseményes korlát elérésekor a napló veszteségesnek minősül, és az ellenőrző elutasítja. A szabályos kilépéskor kiírt zárósor kötelező; összeomláskor megmaradt résznaplóból nem lesz elfogadott teljes felvétel.

Az elemzés és visszajátszás a saját projekt gyökeréből:

```sh
python3 tools/dsp_trace.py /absolute/path/to/trace.log --events-out /absolute/path/to/events.tsv --snapshot-out /absolute/path/to/python-state.bin
/absolute/path/to/yamanix_dsp_replay /absolute/path/to/events.tsv /absolute/path/to/cpp-state.bin
cmp /absolute/path/to/python-state.bin /absolute/path/to/cpp-state.bin
```

Ez feltöltési audit. A C++ eszköz a tényleges VOP3 könyvtár `write()` interfészén játssza vissza a rögzített írásokat, de DSP-mintát nem futtat, a rögzített olvasásokat nem tekinti helyes hardverválasznak. A Python és a C++ kimenetének egyezése a SELECT/program/együttható/tag/slot állapotot ellenőrzi; nem bizonyít teljes chipállapot- vagy hangazonosságot. Részleges szóhozzáférés egyelőre hiba. A nyers felvételek és állapotképek a `work/` alatt maradnak, nem részei a publikálható saját forrásnak.

## Kísérleti feltöltésvezérlő profil

Az ötödik patch alapból csak megfigyel: a passzív módban az előző 6441 esemény változatlanul reprodukálható. A külön `--dsp-profile firmware-contract` kapcsoló egy nem hardvervalidált, logikai kézfogást engedélyez a 0x01 regiszteren. Csak ebben a profilban írja át a memóriatap a státuszolvasás eredményét. A vezérlőparancs 1 értékéhez 0x8000 státuszt, 0 értékéhez 0 státuszt rendel; az elismerés késleltetése és a többi bit nullája feltételezés. Ismeretlen parancs és részleges hozzáférés hibát okoz.

```sh
python3 tools/run_h8_probe.py --mame /absolute/path/to/yamanix --rom '/absolute/path/to/YAMAHA AN1x 1.04.zip' --work /absolute/path/to/new-contract-run --seconds 5 --dsp-profile firmware-contract
python3 tools/an1x_upload.py /absolute/path/to/VOP3-main/docs/vop3_an1x/voice.bin --trace /absolute/path/to/new-contract-run/trace.log --events-out /absolute/path/to/image-upload.tsv
/absolute/path/to/yamanix_dsp_replay /absolute/path/to/image-upload.tsv /absolute/path/to/image-state.bin
```

A futtató a gyermekprocesszus környezetében beállítja a `YAMANIX_DSP_PROFILE` értékét, a kiválasztott profilt pedig a manifeszt és a trace megőrzi. Direkt MAME-indításkor az elmaradó változó passzív módot jelent, ismeretlen érték hiba. A képfeltöltő adapter statikus, nullás időbélyegű referenciaírásokat állít elő; nem valós idejű feltöltési ütemezés. A 128 slot egyedi nemnulla csoportoffsetjét az első DSP tényleges firmware-feltöltése visszaigazolta ehhez a voice.bin képhez. Más, ellentmondó képet az adapter elutasít.

## DMS-panel és élő regiszterkapcsolat (macOS)

A hatodik patch a második panel érzékelését teszi választhatóvá, megfigyeli a firmware jelenlétflag-írását, és opcionális C ABI könyvtárbetöltőt ad a kutatási Mac-driverhez. Alapból továbbra is a korábbi passzív, hiányzó panelt mutató állapot aktív, bridge nélkül. A két környezeti változó: `YAMANIX_DMS_BOARD=absent|installed` és `YAMANIX_VOP3_BRIDGE=/absolute/path/to/library`; a futtató ezeket mindig explicit kezeli. A bridge csak a `firmware-contract` profil mellett engedélyezett. Ismeretlen profil, ABI-eltérés és részleges szóhozzáférés hiba.

A saját projekt gyökeréből előbb fordítsd le a CMake projektet a gyökér README szerint; ez készíti a `libyamanix_vop3_bridge.dylib` könyvtárat. Az új patchben lévő C fejléc a saját `src/vop3_bridge.h` másolata. A VOP3 külső kódja változatlan marad; a MAME nem tartalmaz közvetlen VOP3-fordítási függőséget. Ez a futtatási felület külön kutatási programhoz készült, nem kész plugin-motor; az egyes komponensek licencfeltételei továbbra is érvényesek.

```sh
python3 tools/run_h8_probe.py --mame /absolute/path/to/yamanix --rom '/absolute/path/to/YAMAHA AN1x 1.04.zip' --work /absolute/path/to/new-live-run --seconds 5 --dsp-profile firmware-contract --dms-board installed --bridge /absolute/path/to/libyamanix_vop3_bridge.dylib
python3 tools/dsp_trace.py /absolute/path/to/new-live-run/trace.log --events-out /absolute/path/to/events.tsv
/absolute/path/to/yamanix_dsp_replay /absolute/path/to/events.tsv /absolute/path/to/replay-state.bin
python3 tools/live_bridge_audit.py /absolute/path/to/new-live-run --replay-snapshot /absolute/path/to/replay-state.bin
python3 tools/an1x_upload.py /absolute/path/to/VOP3-main/docs/vop3_an1x/voice.bin --trace /absolute/path/to/new-live-run/trace.log --chip 0
python3 tools/an1x_upload.py /absolute/path/to/VOP3-main/docs/vop3_an1x/voice.bin --trace /absolute/path/to/new-live-run/trace.log --chip 1
```

A `--dms-board installed` csak P92 bemeneti szintjét húzza alacsonyra, a szervizrajz DM CN11 pin 1 → DMS CN1 pin 1 → DG útvonala alapján. A jelenlétflaget a változatlan firmware állítja be. A flag megfigyelője az érintett RAM-bájt írásait naplózza, nem módosítja őket.

A bridge az írásokat ténylegesen, a H8 futása közben továbbítja a két VOP3-objektumhoz. Nem hív `Vop3::run()` mintafuttatást; az ABI 1 egyetlen szálú, regiszterekre korlátozott felület. A 0x01 olvasást a kísérleti feltöltésvezérlő, a többit a VOP3 `read()` kezeli. **Az AN1x által olvasott 0x22 a jelenlegi VOP3 magban nincs modellezve: nulla helyettesítő választ kap, külön nem támogatott olvasásként számlálva.** Az egyes konfigurációs és host-RAM írások modellje is hiányos.

Kilépéskor `live-vop3-state.bin` és két chipzárósor készül. Az auditor megköveteli a teljes trace-t, a konzisztens profiljelölést és számlálókat, majd a SELECT/program/együttható/tag/slot mezőket hasonlítja össze a független rekonstrukcióval és az opcionális natív visszajátszással. Nem teljes chipállapotot vagy hangazonosságot auditál. A nyers felvételek és firmware-eredetű állapotképek helyi kutatási adatok, nem nyilvános csomag részei. Részletes eredmény: `docs/live-register-milestone.md`.

## Kiválasztott EG-szint és ABI 2

A következő bekezdések a hetedik patch korabeli, még mintafuttatás nélküli
mérföldkövét írják le. A jelenlegi teljes láncban a nyolcadik patch kapcsolja
be az opcionális időléptetést. A VOP3 későbbi konstruktorjavítását külön
provenance rekord őrzi; az EG-modell célon tartási szabálya nem változott.

A hetedik, `mame-eg-readback-experiment.patch` az AN1x 1.04 szint-visszaolvasási rutinjait naplózza disassemblyként, és a `--eg-readback zero|an1x-level-experiment` kapcsolót vezeti be. A MAME és a saját bridge egyaránt újrafordítandó: a driver ABI 2-t követel, a régi ABI 1 könyvtárat elutasítja. Az első hat patch önmagában az előző ABI 1 kutatási állapotot állítja elő. A mostani auditor mindkét formátum korábbi felvételeit ellenőrzi.

Az új profil a szoftveres EG `level × 64` értékét adja vissza a kiválasztott 0..15 csatornára, nulla felé csonkolva, int16-ra telítve. Ez részben firmware-ből levezetett, **nem hardvervalidált kísérlet**, ezért alapból a korábbi `zero` profil marad. A 0x21 státusz és a 0x22 szint külön felület. Nem érvényes csatorna, ismeretlen profil vagy bridge nélküli kísérleti profil hiba. A futtató explicit beállítja a `YAMANIX_EG_READBACK` értékét, tehát a gyermekprocesszus nem örökölhet észrevétlenül másik profilt.

```sh
python3 tools/run_h8_probe.py --mame /absolute/path/to/yamanix --rom '/absolute/path/to/YAMAHA AN1x 1.04.zip' --work /absolute/path/to/new-eg-run --seconds 5 --dsp-profile firmware-contract --dms-board installed --bridge /absolute/path/to/libyamanix_vop3_bridge.dylib --eg-readback an1x-level-experiment
python3 tools/eg_readback_audit.py /absolute/path/to/new-eg-run
python3 tools/live_bridge_audit.py /absolute/path/to/new-eg-run
ctest --test-dir /absolute/path/to/own-build --output-on-failure
```

A library új `yamanix_vop3_advance(handle, absolute_ns)` függvényét ebben a mérföldkőben kizárólag a saját szintetikus teszt hívja. Mindkét chip valódi `run()` függvényét lépteti, legfeljebb 4096 mintával/hívás a core modelljének 48 kHz-én. Az AN1x hardverórajele ezzel nincs igazolva. A MAME-driver nem hívja az időléptetőt: az élő firmware-próba továbbra is regiszterkezelést mér, nulla mintafuttatással. A 14. csatorna firmware-beli 0xC000 feltétele a jelenlegi, nullás modellállapottal nem teljesül.

Az új teszt a külső EG-modellben eltérést mutat a célszinten megállást állító leíráshoz képest: a cél keresztezése után is közelít az aim felé. A sikertelen célon tartást a `docs/eg-readback-milestone/model-finding.json` rögzíti; a sikeres tesztek nem jelentik ennek a viselkedésnek a hardveres validálását. A VOP3 forrása változatlan. Az eredmények és a következő motorfeladatok: `docs/eg-readback-milestone.md`.

## Kísérleti H8–VOP3 mintaléptetés

A nyolcadik patch a bridge már létező `advance(absolute_ns)` függvényét köti a MAME szimulációs idejéhez. Alapértelmezetten kikapcsolva marad. Csak a `--dsp-sample-clock assumed-48k` és a kötelező élő bridge mellett fut; 48 kHz a külső VOP3-modell beállítása, **nem igazolt AN1x-órajel**. A DSP-MMIO esemény előtt a MAME-idő szerint esedékes minták futnak le, így a mintahatárral egybeeső tick megelőzi az olvasást/írást. A legfeljebb 80 ms-os lépések tartják a bridge 4096-mintás hívási korlátját.

```sh
python3 tools/run_h8_probe.py --mame /absolute/path/to/yamanix --rom '/absolute/path/to/YAMAHA AN1x 1.04.zip' --work /absolute/path/to/new-timed-run --seconds 5 --dsp-profile firmware-contract --dms-board installed --bridge /absolute/path/to/libyamanix_vop3_bridge.dylib --dsp-sample-clock assumed-48k
```

A futás manifesztje elmenti a kiválasztott profilt, modellfrekvenciát és mindkét chip mintaszámlálóját. A profil bekapcsolása nem aktiválódhat örökölt környezeti változótól. A teljes MAME-kutatási target lefordult, az 1 és 5 másodperces firmware-próba sikeresen befejeződött, és mindkét chip számlálója 48 799, illetve 240 799 volt. Az öt másodperces mintaszám a MAME frame-végéig futásából adódó 799-es többletet tartalmaz; ez nem hardverórajel-mérés. Nincs táblarom-bekötés, soros hangút vagy AN1x-hardveres validálás; lásd [az időzített kísérlet feljegyzését](../docs/timed-vop3-experiment.md).

## Kísérleti MIDI IN soros bemenet

A kilencedik, `mame-midi-input.patch` a szervizkönyv pin-táblája alapján a
MAME `midiin` portját az H8 RXD0 / SCI0 bemenetére köti. A `run_h8_probe.py`
`--midi-file` kapcsolóval külső `.mid` vagy `.syx` fájlt ad át a MAME-nek; a
fájl nem másolódik be a futásmappába. A MAME a fájlból legalább 10 másodperc
után kezd adatot küldeni, ezért a próbához `--seconds 11` vagy több szükséges.

Egy generált note-on/note-off MIDI-fájl javított bájtsávfigyelőkkel végzett
30 másodperces futása 21 RXD0-vonalátmenetet adott. Az SCI0 SCR egyetlen megfigyelt írása `0x00` volt,
az RDR-t pedig a firmware nem olvasta. Ez a bekötést és a soros vonal aktivitását
igazolja; a UART-bájt-vételt, a firmware eseményfeldolgozását és a hangot nem.
Részletek: [MIDI IN mérföldkő](../docs/midi-input-milestone.md).

## SCI-eszközállapot és billentyűzet-port

A tizedik patch másodpercenként közvetlen, mellékhatások nélküli állapotmintát
vesz mindkét SCI-modellből, és számlálja az SCI1 TDR-írásokat, RDR-olvasásokat.
A `tools/sci_trace.py` ellenőrzi a teljes megfigyelési rekordot; az új próba
manifestje `sci_observation` alatt is megőrzi az eredményt. A párosított helyi
futások SCI1-en bekapcsolt vevőt és adót, de nulla RDR-olvasást mutatnak;
SCI0 a mintavételi pontokon kikapcsolt. A protokoll és a boot okozati függése
még nyitott kérdés: [SCI-megfigyelések](../docs/sci-state-milestone.md).

## Tizennegyedik patch: bemeneti utasításkörnyezet

A `mame-pks-instruction-context.patch` négy, egyenként 2048 H8-utasításnyi
ablakban rögzíti a PC-t, opkódot, időbélyeget, nyers CCR-t és R0–R7/ER0–ER7
értékeket két korábban megfigyelt bemeneti olvasás körül. A rögzítés csak olvasó,
a puffer és a lábléc jelzi az elveszett vagy befejezetlen adatot. A független
ellenőrző összeveti a statikus utasításlistát, a dinamikus programszámláló-
sorrendet, az olvasási bájtot és sávot, a regiszterpillanatképeket, a busz-
megfigyeléseket és a folytatást. A CCR nyers adat marad, jelentését nem
értelmezzük. Ez nem okozati, szemantikai vagy hardveregyezési bizonyíték, és
nem jelent indulási, MIDI-, DSP-, hang- vagy REAPER-elfogadást. A segédfejléc
forrása a projekt saját `src/pks_instruction_context_trace.h` fájlja. Az angol
kanonikus részletek külön dokumentumban vannak: [PKS payload path](../docs/pks-payload-path.md).

## Egyeztetett üres panel és időzítés

A `--panel-profile idle-experiment` a projekt üres paneljéhez igazított
`FF` felső bájtot ad a `0x680000` olvasására. Az alapértelmezett
`unmapped` változatlan. Ez feltételezett bemenet, fizikai mérés nem igazolja.
A futtató a választott profilt a manifesztben rögzíti. A helyi, két
szeletmérettel készült jelentések összehasonlítását és a futtatási példát az
[angol útmutató](README.md#matched-idle-panel-timer-comparison) tartalmazza.
A megfigyelt időeltérés nem bizonyít teljes firmware- vagy hangelfogadást.

## ADC- és SCI-inicializálási írások megfigyelése

A választható `--observe-init-writes` legfeljebb 32 konfigurációs írást
rögzít a 65 442 118. ciklustól. Az igazított cím, a bájtmaszk, az adat,
a MAME által mutatott PC, a nyers CCR és a CPU-ciklus mellett a következő
utasításindítás megfigyelése is megmarad. A 32 eseményes határ szándékos.
Az alapértelmezett futtatás változatlan. Az olvasásokat ez a próba nem méri,
és nem igazol hardveres egyezést.

Használd a változatlan helyi 1.04 ROM-ot, a nyugalmi panelt és a közös,
kísérleti DSP-t kikapcsolt mintavételi órajellel. A
`tools/run_h8_probe.py` kapja meg a `--observe-init-writes` kapcsolót.
A helyi próba kapcsolói
`--fixed-two-cycle-bus-control --adc-scan=0,0,0,0,0,0,0,0 --observe-init-writes`.
Futtasd 112 000 000 ciklusig 4 096 és 1 000 000 ciklusos szeletekkel.
A nyomot és a két jelentést a `tools/compare_init_writes.py` hasonlítja
össze. A nyers felvételek és a ROM helyben maradnak. A rögzített MAME-verzió
és a javítások sorrendje a `research/mame-source-lock.json` fájlban található.

## ADC- és SCI-olvasások összehasonlítása

A `--observe-init-reads` az első időzítő-megszakítás után eszközönként
legfeljebb 16 olvasást rögzít. A cím, bájtmaszk, adat, PC, nyers CCR és
CPU-ciklus mellett a következő utasításindítás is szerepel. A két külön
határ megakadályozza, hogy az ADC ismételt lekérdezése elfedje az SCI-t.
A megfigyelés választható, az alapértelmezett futás változatlan.

A MAME futtatójának add meg a `--observe-init-reads` kapcsolót. A helyi
próba kapcsolói `--fixed-two-cycle-bus-control`,
`--adc-scan=0,0,0,0,0,0,0,0` és `--observe-init-reads`. Használd a
nyugalmi panelt, a közös kísérleti DSP-t mintavételi órajel nélkül és a
változatlan helyi 1.04 ROM-ot. Futtasd 112 000 000 ciklusig 4 096 és
1 000 000 ciklusos szeletekkel.

A `tools/compare_init_reads.py` a `--mame-trace`, `--mame-manifest`
és ismételt `--native-report` argumentumokkal az első eltérést jelzi.
A felvételek helyben maradnak. A próba az ADC kontrollablakot és az első
SCI-olvasásokat vizsgálja, a későbbi eredményregisztereket és a teljes
hardveres működést nem igazolja.

## ADC-eredmény és SCI-állapot, illetve -vétel

A `--observe-result-reads` az első időzítő-megszakítás után csoportonként
legfeljebb 8 ADC-eredmény-, SCI-állapot- és SCI-vételi olvasást rögzít.
A cím, bájtmaszk, adat, PC, nyers CCR és CPU-ciklus mellett a következő
utasításindítás is szerepel. A három külön határ megőrzi a későbbi olvasásokat
az ismételt lekérdezések mellett.

A MAME futtatójának és a helyi próbának is add meg a
`--observe-result-reads` kapcsolót. A helyi próba további kapcsolói
`--fixed-two-cycle-bus-control` és `--adc-scan=0,0,0,0,0,0,0,0`.
A nyugalmi panellel, közös kísérleti DSP-vel és kikapcsolt mintavételi
órajel mellett futtasd 112 000 000 ciklusig, 4 096 és 1 000 000 ciklusos
szeletekkel. A `tools/compare_result_reads.py` a `--mame-trace`,
`--mame-manifest` és ismételt `--native-report` argumentumokkal jelzi
az első eltérést. A ROM és a nyers felvételek helyben maradnak.

A MIDI nélküli vételi olvasás önmagában nem igazolja egy hangjegy fogadását.
