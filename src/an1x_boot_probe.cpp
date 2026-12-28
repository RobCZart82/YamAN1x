#include "sci1_stack_trace.h"
#include "an1x_sci_bus.h"
#include "an1x_init_write_observer.h"
#include "an1x_init_read_observer.h"
#include "an1x_result_read_observer.h"
#include "an1x_midi_boundary_observer.h"
#include "sci1_caller_condition_trace.h"
#include "sci1_operand_origin_trace.h"
#include "sci1_source_origin_trace.h"
#include "sci1_source_writer_trace.h"
#include "sci1_e5_origin_trace.h"
#include "sci1_writer_input_trace.h"
#include <functional>
#include "an1x_lcd_research_sink.h"
#include "an1x_meg_research_sink.h"
#include "an1x_vop3_research_sink.h"
#include "h8_first_instructions.h"
#include <charconv>
#include <array>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <optional>
#include <span>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
constexpr uint64_t max_probe_cycles=600000000;
constexpr uint64_t max_probe_slice_cycles=1000000;
constexpr uint64_t max_probe_callbacks=125000000;
constexpr std::size_t max_tstr_observations=64;
class An1xSciTxObserver {
public:
 static constexpr std::size_t capacity=4096;
 struct Event {
  unsigned channel;uint64_t cycle;bool level;bool first_observation;
  friend bool operator==(const Event&,const Event&)=default;
 };
 // The first callback per channel records the first observed level; later
 // callbacks are retained only when that level changes.
 void tx(unsigned channel,uint64_t cycle,bool level){
  if(channel>=last_level.size())throw std::out_of_range("SCI TX observer channel");
  const bool first=!last_level[channel].has_value();
  if(!first&&*last_level[channel]==level)return;
  last_level[channel]=level;
  if(count==events.size()){++dropped_count;return;}
  events[count++]={channel,cycle,level,first};
 }
 std::span<const Event> retained()const{return {events.data(),count};}
 std::size_t dropped()const{return dropped_count;}
private:
 std::array<Event,capacity> events{};
 std::array<std::optional<bool>,2> last_level{};
 std::size_t count=0,dropped_count=0;
};
// Records successful byte writes only; callers invoke this after bus completion.
class An1xSciAccessObserver {
public:
 static constexpr std::size_t capacity=256;
 struct Event {
  uint32_t address;uint16_t value;uint64_t cycle;unsigned width=1;
  friend bool operator==(const Event&,const Event&)=default;
 };
 void record(uint32_t raw,uint16_t value,uint64_t cycle,unsigned width=1){
  const auto address=raw&0xffffff;
  if(!((address>=0xffffb0&&address<=0xffffb5)||(address>=0xffffb8&&address<=0xffffbd)))return;
  if(count==events.size()){++dropped_count;return;}
  events[count++]={address,value,cycle,width};
 }
 std::span<const Event> retained()const{return {events.data(),count};}
 std::size_t dropped()const{return dropped_count;}
private:
 std::array<Event,capacity> events{};
 std::size_t count=0,dropped_count=0;
};
// MIDI at 31,250 bits/s on the probe's 16 MHz timeline. RXD0 is the historical default.
constexpr uint64_t midi_bit_cycles=512;
using MidiByteSchedule=std::array<yamanix::SciCycleTimeline::RxEvent,10>;
MidiByteSchedule schedule_midi_byte(uint64_t start,uint8_t byte,unsigned channel=0){
 if(start==0||start>max_probe_cycles-10*midi_bit_cycles)
  throw std::invalid_argument("MIDI byte must fit within the probe cycle range");
 MidiByteSchedule events{};
 events.front()={start,channel,false};
 for(unsigned bit=0;bit<8;++bit)
  events[bit+1]={start+(bit+1)*midi_bit_cycles,channel,bool(byte&(1u<<bit))};
 events.back()={start+9*midi_bit_cycles,channel,true};
 return events;
}
struct CpuContext {uint32_t pc=0,ppc=0,state=0,substate=0;uint8_t ccr=0;};
struct CycleWindow {
 uint64_t first,last;
 bool contains(uint64_t cycle)const{return cycle>=first&&cycle<=last;}
};
CycleWindow parse_cycle_window(std::string_view window){
 const auto split=window.find(':');
 if(split==std::string_view::npos)throw std::invalid_argument("Expected FIRST:LAST");
 auto endpoint=[](std::string_view token){
  uint64_t value=0;
  const auto [end,error]=std::from_chars(token.data(),token.data()+token.size(),value);
  if(error!=std::errc{}||end!=token.data()+token.size()||value>max_probe_cycles)
   throw std::invalid_argument("Invalid cycle endpoint");
  return value;
 };
 const CycleWindow result{endpoint(window.substr(0,split)),endpoint(window.substr(split+1))};
 if(result.first>result.last)throw std::invalid_argument("Reversed cycle window");
 return result;
}
uint8_t parse_panel_pressed_mask(std::string_view token){
 uint64_t value=0;
 const auto [end,error]=std::from_chars(token.data(),token.data()+token.size(),value);
 if(token.empty()||error!=std::errc{}||end!=token.data()+token.size()||value>255)
  throw std::invalid_argument("Invalid panel pressed mask");
 return uint8_t(value);
}
struct PanelReadObserver {
 static constexpr std::size_t capacity=256;
 struct Event {uint8_t selector,value;uint64_t cycle;CpuContext context;};
 bool enabled=false;
 std::optional<CycleWindow> window;
 std::array<Event,capacity> events{};
 std::size_t count=0,dropped=0;
 void record(uint8_t selector,uint8_t value,uint64_t cycle,const CpuContext&context){
  if(!enabled||(window&&!window->contains(cycle)))return;
  if(count==capacity){++dropped;return;}
  events[count++]={selector,value,cycle,context};
 }
 void write()const{
  if(!enabled){std::cout<<"null";return;}
  std::cout<<"{\"capacity\":"<<capacity<<",\"dropped\":"<<dropped<<",\"events\":[";
  for(std::size_t i=0;i<count;++i){if(i)std::cout<<',';const auto&e=events[i];
   std::cout<<"{\"selector\":"<<unsigned(e.selector)<<",\"value\":"<<unsigned(e.value)
    <<",\"cycle\":"<<e.cycle<<",\"pc\":"<<e.context.pc<<",\"ppc\":"<<e.context.ppc
    <<",\"instruction_state\":"<<e.context.state<<",\"instruction_substate\":"<<e.context.substate
    <<",\"raw_ccr\":"<<unsigned(e.context.ccr)<<'}';
  }
  std::cout<<"]}";
 }
};
struct DataWindow {
 struct Event {uint64_t cycle;uint32_t ppc,address;unsigned width,value;bool write;};
 std::optional<CycleWindow> window;
 std::vector<Event> events;
 static constexpr unsigned capacity=256;
 std::size_t dropped=0;
 uint32_t ppc=0;
 void record(uint64_t cycle,uint32_t address,unsigned width,unsigned value,bool write){
  if(!window||!window->contains(cycle))return;
  if(events.size()==capacity){++dropped;return;}
  events.push_back({cycle,ppc,address&0xffffff,width,value,write});
 }
 void print()const{
  std::cout<<"{\"first_cycle\":"<<window->first<<",\"last_cycle\":"<<window->last
   <<",\"capacity\":"<<capacity<<",\"dropped\":"<<dropped<<",\"events\":[";
  for(std::size_t i=0;i<events.size();++i){
   const auto&e=events[i];
   if(i)std::cout<<',';
   std::cout<<"{\"bus_cycle\":"<<e.cycle<<",\"ppc\":"<<e.ppc
    <<",\"address\":"<<e.address<<",\"width\":"<<e.width
    <<",\"value\":"<<e.value<<",\"operation\":\""<<(e.write?"write":"read")<<"\"}";
  }
  std::cout<<"]}";
 }
};
struct StartupPrefix {
 struct Instruction {uint32_t pc;uint16_t opcode;uint8_t ccr;uint64_t bus_cycle,cpu_cycle;};
 std::array<Instruction,128> instructions{};
 std::size_t count=0,dropped=0;
 std::optional<CycleWindow> window;
 void record(uint32_t pc,uint16_t opcode,uint8_t ccr,uint64_t cycle,uint64_t cpu_cycle){
  if(window&&!window->contains(cycle))return;
  if(count<instructions.size())instructions[count++]={pc,opcode,ccr,cycle,cpu_cycle};
  else if(window)++dropped;
 }
 void write()const{
  std::cout<<'[';
  for(std::size_t i=0;i<count;++i){
   if(i)std::cout<<',';
   const auto&e=instructions[i];
   std::cout<<"{\"pc\":"<<e.pc<<",\"opcode\":"<<e.opcode<<",\"raw_ccr\":"<<unsigned(e.ccr)
    <<",\"bus_cycle\":"<<e.bus_cycle<<",\"cpu_cycle\":"<<e.cpu_cycle<<'}';
  }
  std::cout<<']';
 }
 void write_window()const{
  if(!window){std::cout<<"null";return;}
  std::cout<<"{\"first_cycle\":"<<window->first<<",\"last_cycle\":"<<window->last
    <<",\"capacity\":"<<instructions.size()<<",\"dropped\":"<<dropped<<'}';
 }
};
struct TstrObservation {
 uint32_t address=0;uint8_t width=1,value=0;uint64_t cycle=0;CpuContext before{};
 bool continuation_available=false;CpuContext continuation{};
};
struct IrqObserver {
 static constexpr std::size_t capacity=512;
 struct Event {unsigned vector;uint64_t cycle;std::optional<uint32_t> handler;uint8_t ccr;std::optional<uint64_t> cpu_cycle;};
 bool enabled=false;
 uint64_t first_cycle=0;
 std::array<Event,capacity> events{};
 std::size_t count=0,dropped=0;
 void record(unsigned vector,uint64_t cycle,std::optional<uint32_t> handler={},uint8_t ccr=0,std::optional<uint64_t> cpu_cycle={}){
  if(!enabled||cycle<first_cycle)return;
  if(count==capacity){++dropped;return;}
  events[count++]={vector,cycle,handler,ccr,cpu_cycle};
 }
 void write()const{
  if(!enabled){std::cout<<"null";return;}
  std::cout<<"{\"capacity\":"<<capacity;
  if(first_cycle)std::cout<<",\"first_cycle\":"<<first_cycle;
  std::cout<<",\"dropped\":"<<dropped<<",\"events\":[";
  for(std::size_t i=0;i<count;++i){
   if(i)std::cout<<',';
   const auto&e=events[i];
   std::cout<<"{\"vector\":"<<e.vector<<",\"bus_cycle\":"<<e.cycle<<",\"kind\":"
    <<std::quoted(e.handler?"accepted":"request");
   if(e.handler)std::cout<<",\"handler_pc\":"<<*e.handler<<",\"raw_ccr\":"<<unsigned(e.ccr);
   if(e.cpu_cycle)std::cout<<",\"cpu_cycle\":"<<*e.cpu_cycle;
   std::cout<<'}';
  }
  std::cout<<"]}";
 }
};
struct Sink {
 IrqObserver irq_observer;
 PanelReadObserver panel_observer;
 CpuContext panel_cpu_context{};
 std::unique_ptr<yamanix::An1xLcdResearchSink> lcd;
 std::unique_ptr<yamanix::An1xMegResearchSink> meg;
 std::unique_ptr<yamanix::An1xVop3ResearchSink> vop3;
 bool idle_panel;
 bool service_panel=false;
 uint64_t panel_chord_end=67200000;
 uint64_t panel_menu_delay=0;
 uint8_t panel_selector=7;
 std::array<uint64_t,8> panel_counts{};
 uint8_t panel_rows5=0x08,panel_rows6=0x88;
 std::optional<CycleWindow> panel_window;
 std::array<uint64_t,8> panel_first{};
 uint64_t panel_pressed_reads=0;
 uint8_t panel_read(uint64_t cycle) {
  if(panel_counts[panel_selector]++==0)panel_first[panel_selector]=cycle;
  const auto value=panel_value(cycle);
  panel_observer.record(panel_selector,value,cycle,panel_cpu_context);
  if(value!=0xff)++panel_pressed_reads;
  return value;
 }
 uint8_t panel_value(uint64_t cycle) const {
  if(!service_panel|| (panel_window&&!panel_window->contains(cycle)))return 0xff;
  if(cycle<panel_chord_end)return panel_selector==5?uint8_t(~panel_rows5):panel_selector==6?uint8_t(~panel_rows6):0xff;
  if(cycle<panel_menu_delay)return 0xff;
  cycle-=panel_menu_delay;
  if(cycle>=80000000&&cycle<96000000&&((cycle-80000000)%3200000)<1600000)
   return panel_selector==5?uint8_t(~panel_rows5):0xff;
  if(cycle>=99200000&&cycle<101120000)return panel_selector==5?0xbf:0xff;
  return 0xff;
 }
 std::optional<uint16_t> an3_sample;
 uint64_t an3_sample_count=0,an3_first_sample_cycle=0;
 std::optional<std::array<uint16_t,8>> adc_scan_samples;
 std::array<uint64_t,8> adc_scan_sample_counts{};
 std::array<std::optional<uint64_t>,8> adc_scan_first_sample_cycles{};
 bool observe_sci_tx=false;
 bool midi_observation_enabled=false;
 unsigned midi_channel=0;
 struct MidiInputSample {uint64_t cycle; bool level; uint8_t scr,ssr;};
 std::array<MidiInputSample,30> midi_input_samples{};
 std::size_t midi_input_count=0;
 void midi_input_observe(unsigned channel,uint64_t cycle,bool level,uint8_t scr,uint8_t ssr) {
  if(channel!=midi_channel||midi_input_count>=midi_input_samples.size())
   throw std::logic_error("MIDI boundary input observation exceeded its bound");
  midi_input_samples[midi_input_count++]={cycle,level,scr,ssr};
 }
 An1xSciTxObserver sci_tx_observer;
 explicit Sink(bool enabled,bool meg_enabled,bool source_status,bool native,bool level,bool panel,bool vop3_clocked):idle_panel(panel){
  if(native)vop3=std::make_unique<yamanix::An1xVop3ResearchSink>(16,
   yamanix::An1xVop3ResearchSink::Adapter::ControlPolicy::experimental_firmware_contract,
   yamanix::MegSourceStatus::Policy::original_zero_stubs,
   level?yamanix::Vop3LevelReadPolicy::experimental_an1x_level:yamanix::Vop3LevelReadPolicy::reject,vop3_clocked);
  else if(meg_enabled)meg=std::make_unique<yamanix::An1xMegResearchSink>(16,source_status?yamanix::MegSourceStatus::Policy::original_zero_stubs:yamanix::MegSourceStatus::Policy::reject);
  else if(enabled)lcd=std::make_unique<yamanix::An1xLcdResearchSink>(16);
 }
 uint16_t adc_an3_sample(uint64_t cycle){
  const auto sample=an3_sample?an3_sample:(adc_scan_samples?std::optional<uint16_t>(adc_scan_samples->at(3)):std::nullopt);
  if(!sample)throw std::logic_error("Unsupported ADC conversion or IRQ enable");
  if(an3_sample_count++==0)an3_first_sample_cycle=cycle;
  return *sample;
 }
 uint16_t adc_scan_sample(unsigned channel,uint64_t cycle){
  if(!adc_scan_samples||channel>=adc_scan_sample_counts.size())
   throw std::logic_error("Unsupported ADC control mode");
  if(adc_scan_sample_counts[channel]++==0)adc_scan_first_sample_cycles[channel]=cycle;
  return adc_scan_samples->at(channel);
 }
 bool adc_an3_enabled()const{return an3_sample.has_value()||adc_scan_samples.has_value();}
 yamanix::An1xMegResearchSink* meg_sink()const{return vop3?static_cast<yamanix::An1xMegResearchSink*>(vop3.get()):meg.get();}
 bool idle_panel_read_enabled()const{return idle_panel;}
 bool vop3_word_enabled()const{return bool(vop3);}
 void vop3_write_word(uint32_t a,uint64_t t,uint16_t v){if(!vop3)throw std::out_of_range("VOP3 profile disabled");vop3->vop3_write_word(a,t,v);}
 uint16_t vop3_read_word(uint32_t a,uint64_t t){if(!vop3)throw std::out_of_range("VOP3 profile disabled");return vop3->vop3_read_word(a,t);}
 bool meg_read_enabled()const{return meg_sink()&&meg_sink()->meg_read_enabled();}
 uint8_t meg_read_byte(uint32_t a,uint64_t t){if(!meg_sink())throw std::out_of_range("MEG profile disabled");return meg_sink()->meg_read_byte(a,t);}
 bool meg_write_enabled()const{return bool(meg_sink());}
 void meg_write_byte(uint32_t a,uint64_t t,uint8_t v){if(!meg_sink())throw std::out_of_range("MEG profile disabled");meg_sink()->meg_write_byte(a,t,v);}
 uint64_t tx_count=0,clock_count=0,gpio_writes=0;
 void tx(unsigned channel,uint64_t cycle,bool level){++tx_count;if(observe_sci_tx)sci_tx_observer.tx(channel,cycle,level);}
 void clock(unsigned,uint64_t,bool){++clock_count;}
 bool dma_request(unsigned vector,uint64_t at){irq_observer.record(vector,at);return false;}
 uint8_t gpio_read(unsigned p,uint64_t t){if(meg_sink())return meg_sink()->gpio_read(p,t);if(lcd)return lcd->gpio_read(p,t);throw std::logic_error("Unmodeled external GPIO input");}
 void gpio_write(unsigned p,uint64_t t,uint8_t v,uint8_t d){++gpio_writes;if(p==6){
  // The pinned MAME service profile wires P6.2 to selector bit 0 and P6.0 to bit 2.
  panel_selector=service_panel ? ((v>>2)&1)|(v&2)|((v&1)<<2) : v&7;
 }if(meg_sink())meg_sink()->gpio_write(p,t,v,d);else if(lcd)lcd->gpio_write(p,t,v,d);}
};
struct Host {
 Sink& sink;
 yamanix::An1xSciBus<Sink> bus;
 bool fixed_two_cycle_bus_control=false;
 bool fault=false;const char*kind="none";uint32_t address=0;unsigned width=0;
 bool fault_has_value=false;uint16_t fault_value=0;
 bool observe_result_reads=false;
 bool observe_midi_boundary=false;
 yamanix::An1xMidiBoundaryObserver midi_boundary;
 yamanix::An1xResultReadObserver result_reads;
 bool observe_init_reads=false;
 yamanix::An1xInitReadObserver init_reads;
 bool observe_init_writes=false;
 yamanix::An1xInitWriteObserver init_writes;
 std::function<yamanix::An1xInitWriteObserver::Cpu()> init_cpu_sample;
 bool observe_sci_writes=false;An1xSciAccessObserver sci_writes;
 bool observe_sci0_rx_reads=false,observe_sci1_rx_reads=false;
 An1xSciAccessObserver sci0_rx_reads,sci1_rx_reads;
 uint64_t sci_first_cycle=0,sci_last_cycle=UINT64_MAX;
 bool observe_startup_prefix=false;StartupPrefix startup_prefix;DataWindow data_window;
 bool observe_sci1_operand_origin=false;
 yamanix::Sci1OperandOriginTrace sci1_operand_origin;
 bool observe_sci1_source_origin=false;
 yamanix::Sci1SourceOriginTrace sci1_source_origin;
 yamanix::Sci1StackTrace stack_trace;
 bool observe_sci1_e5_origin=false;
 yamanix::Sci1E5OriginTrace sci1_e5_origin;
 bool observe_sci1_source_writer=false;
 yamanix::Sci1SourceWriterTrace sci1_source_writer;
 bool observe_sci1_writer_input=false;
 yamanix::Sci1WriterInputTrace sci1_writer_input;
 bool observe_sci1_caller_condition=false;
 yamanix::Sci1CallerConditionTrace sci1_caller_condition;
 std::function<std::array<uint16_t,16>()> condition_registers;
 bool observe_panel_reads=false;
 bool observe_tstr=false;CpuContext cpu_context{};std::array<TstrObservation,max_tstr_observations> tstr_observations{};
 std::size_t tstr_observation_count=0,tstr_observation_dropped=0;
 Host(std::span<const uint8_t>rom,Sink&s,bool observe=false,std::span<const yamanix::SciCycleTimeline::RxEvent> input={}):sink(s),bus(rom,input,s),observe_tstr(observe){}
 void observe_cpu_dispatch(uint32_t pc,uint32_t ppc,uint32_t state,uint32_t substate,uint8_t ccr,uint64_t cpu_cycle){
  if(observe_sci1_e5_origin&&!sci1_e5_origin.reached()&&state<0x10000&&substate==0){
   const auto registers=condition_registers();
   sci1_e5_origin.dispatch(ppc&0xffffff,uint16_t(state),ccr,cpu_cycle,registers.data());
  }
  if(observe_sci1_source_writer&&state<0x10000&&substate==0&&
     yamanix::Sci1SourceWriterTrace::selected(cpu_cycle)){
   const auto registers=condition_registers();
   sci1_source_writer.dispatch(ppc&0xffffff,uint16_t(state),ccr,cpu_cycle,registers.data());
  }
  if(observe_sci1_writer_input&&state<0x10000&&substate==0&&
     yamanix::Sci1WriterInputTrace::selected(ppc&0xffffff,cpu_cycle)){
   const auto registers=condition_registers();
   sci1_writer_input.dispatch(ppc&0xffffff,uint16_t(state),ccr,cpu_cycle,registers.data());
  }
  if(observe_sci1_caller_condition&&state<0x10000&&substate==0&&
     yamanix::Sci1CallerConditionTrace::selected(ppc&0xffffff)){
   const auto registers=condition_registers();
   sci1_caller_condition.observe(ppc&0xffffff,uint16_t(state),ccr,cpu_cycle,registers.data());
  }
  if(observe_midi_boundary&&midi_boundary.pending()&&state<0x10000&&substate==0)
   midi_boundary.dispatch(ppc,init_cpu_sample().opcode,ccr,cpu_cycle);
  if(observe_result_reads&&result_reads.pending()&&state<0x10000&&substate==0)
   result_reads.dispatch(ppc,init_cpu_sample().opcode,ccr,cpu_cycle);
  if(observe_init_reads&&init_reads.pending()&&state<0x10000&&substate==0)
   init_reads.dispatch(ppc,init_cpu_sample().opcode,ccr,cpu_cycle);
  if(observe_init_writes&&init_writes.pending()&&state<0x10000&&substate==0)
   init_writes.dispatch(ppc,init_cpu_sample().opcode,ccr,cpu_cycle);
  if(data_window.window)data_window.ppc=ppc&0xffffff;
  if(observe_startup_prefix&&state<0x10000&&substate==0)
   startup_prefix.record(ppc&0xffffff,uint16_t(state),ccr,bus.cycle(),cpu_cycle);
  if(observe_panel_reads)
   sink.panel_cpu_context={pc&0xffffff,ppc&0xffffff,state,substate,ccr};
  if(!observe_tstr)return;
  cpu_context={pc&0xffffff,ppc&0xffffff,state,substate,ccr};
 }
 void observe_cpu_dispatch_continuation(uint32_t pc,uint32_t ppc,uint32_t state,uint32_t substate,uint8_t ccr,bool completed){
  if(!observe_tstr||!completed)return;
  if(substate!=0)return;
  const CpuContext continuation{pc&0xffffff,ppc&0xffffff,state,substate,ccr};
  for(std::size_t i=0;i<tstr_observation_count;++i){
   if(tstr_observations[i].continuation_available)continue;
   tstr_observations[i].continuation_available=true;
   tstr_observations[i].continuation=continuation;
  }
 }
 void observe_tstr_write(uint32_t a,uint8_t v){
  if(!observe_tstr||(a&0xffffff)!=0xffff60)return;
  if(tstr_observation_count==tstr_observations.size()){++tstr_observation_dropped;return;}
  tstr_observations[tstr_observation_count++]={a&0xffffff,1,v,bus.cycle(),cpu_context,false,{}};
 }
 void write_tstr_observations()const{
  if(!observe_tstr){std::cout<<"null";return;}
  auto write_context=[](const CpuContext&c){std::cout<<"{\"pc\":"<<c.pc<<",\"ppc\":"<<c.ppc<<",\"instruction_state\":"<<c.state<<",\"instruction_substate\":"<<c.substate<<",\"raw_ccr\":"<<unsigned(c.ccr)<<'}';};
  std::cout<<"{\"capacity\":"<<max_tstr_observations<<",\"dropped\":"<<tstr_observation_dropped<<",\"writes\":[";
  for(std::size_t i=0;i<tstr_observation_count;++i){if(i)std::cout<<',';const auto&e=tstr_observations[i];
   std::cout<<"{\"address\":"<<e.address<<",\"width\":"<<unsigned(e.width)<<",\"value\":"<<unsigned(e.value)<<",\"cycle\":"<<e.cycle<<",\"raw_ccr\":"<<unsigned(e.before.ccr)<<",\"before\":{\"pc\":"<<e.before.pc<<",\"ppc\":"<<e.before.ppc<<",\"instruction_state\":"<<e.before.state<<",\"raw_ccr\":"<<unsigned(e.before.ccr)<<'}';
   std::cout<<",\"continuation\":";if(e.continuation_available)write_context(e.continuation);else std::cout<<"null";std::cout<<'}';
  }
  std::cout<<"]}";
 }
 template<class F>decltype(auto) access(const char*k,uint32_t a,unsigned w,F f,std::optional<uint16_t> write_value=std::nullopt){
  try{return f();}catch(...){fault=true;kind=k;address=a&0xffffff;width=w;if(write_value){fault_has_value=true;fault_value=*write_value;}throw;}
 }
 uint16_t read_instruction_word(uint32_t a){return access("instruction_read",a,2,[&]{return bus.read_instruction_word(a);});}
 uint8_t read_byte(uint32_t a){
  return access("data_read",a,1,[&]{
   const auto value=bus.read_byte(a);
   if(data_window.window)data_window.record(bus.cycle(),a,1,value,false);
   observe_init_read(a,1,value);
   observe_writer_input(false,a,1,value);
   const auto address=a&0xffffff;
   if(observe_sci1_source_origin&&address==yamanix::Sci1SourceOriginTrace::address)
    sci1_source_origin.read(address&~1u,value,0x00ff,bus.cycle());
   if(observe_sci1_operand_origin&&address==yamanix::Sci1OperandOriginTrace::address)
    sci1_operand_origin.read(address&~1u,value,0x00ff,bus.cycle());
   if(observe_sci1_caller_condition)sci1_caller_condition.read(address,value,bus.cycle());
   if(observe_sci0_rx_reads&&(address==0xffffb4||address==0xffffb5))
    sci0_rx_reads.record(address,value,bus.cycle());
   if(observe_sci1_rx_reads&&(address==0xffffbc||address==0xffffbd))
    sci1_rx_reads.record(address,value,bus.cycle());
   return value;
  });
 }
 uint16_t read_word(uint32_t a){
  return access("data_read",a,2,[&]{
   const auto value=bus.read_word(a);
   if(data_window.window)data_window.record(bus.cycle(),a,2,value,false);
   if(observe_sci1_e5_origin)sci1_e5_origin.read(a&0xffffff,value,0xffff,bus.cycle());
   if(observe_sci1_operand_origin)sci1_operand_origin.read(a&0xffffff,value,0xffff,bus.cycle());
   observe_init_read(a,2,value);
   observe_writer_input(false,a,2,value);
   if(observe_sci1_source_origin)sci1_source_origin.read(a&0xffffff,value,0xffff,bus.cycle());
   if(observe_sci0_rx_reads&&(a&0xffffff)==0xffffb4)
    sci0_rx_reads.record(a,value,bus.cycle(),2);
   if(observe_sci1_rx_reads&&(a&0xffffff)==0xffffbc)
    sci1_rx_reads.record(a,value,bus.cycle(),2);
   return value;
  });
 }
 void observe_boundary(bool write,uint32_t a,unsigned width,uint16_t value){
  if(observe_midi_boundary&&midi_boundary.wants(write,a,width,bus.cycle()))
   midi_boundary.observe(write,a,width,value,bus.cycle(),init_cpu_sample());
 }
 void observe_result_read(uint32_t a,unsigned width,uint16_t value){
  if(observe_result_reads&&result_reads.wants(a,width,bus.cycle()))
   result_reads.read(a,width,value,bus.cycle(),init_cpu_sample());
 }
 void observe_init_read(uint32_t a,unsigned width,uint16_t value){
  observe_boundary(false,a,width,value);
  observe_result_read(a,width,value);
  if(observe_init_reads&&init_reads.wants(a,width,bus.cycle()))
   init_reads.read(a,width,value,bus.cycle(),init_cpu_sample());
 }
 void observe_init_write(uint32_t a,unsigned width,uint16_t value){
  observe_boundary(true,a,width,value);
  if(observe_init_writes&&init_writes.wants(a,width,bus.cycle()))
   init_writes.write(a,width,value,bus.cycle(),init_cpu_sample());
 }
 void observe_writer_input(bool write,uint32_t raw,unsigned width,uint16_t value){
  if(!observe_sci1_writer_input)return;
  const auto a=raw&0xffffff, aligned=a&~1u;
  const uint16_t mask=width==2?0xffff:(a&1?0x00ff:0xff00);
  const uint16_t data=width==2?value:uint16_t(value<<(a&1?0:8));
  if(!sci1_writer_input.wants_access(write,aligned,mask,bus.cycle()))return;
  const auto cpu=init_cpu_sample();
  sci1_writer_input.access(write,aligned,data,mask,cpu.pc,cpu.ccr,bus.cycle());
 }
 void observe_source_write(uint32_t raw,unsigned width,uint16_t value){
  if(!observe_sci1_source_origin&&!observe_sci1_e5_origin)return;
  const auto a=raw&0xffffff, aligned=a&~1u;
  const uint16_t mask=width==2?0xffff:(a&1?0x00ff:0xff00);
  const uint16_t data=width==2?value:uint16_t(value<<(a&1?0:8));
  if(observe_sci1_e5_origin&&(aligned==0x2301aa||aligned==0x2301ac)){
   const auto cpu=init_cpu_sample();
   stack_trace.write(aligned,data,mask,cpu.pc,cpu.ccr,bus.cycle());
  }
  if(!observe_sci1_source_origin||!sci1_source_origin.wants_write(aligned,mask,bus.cycle()))return;
  const auto cpu=init_cpu_sample();
  sci1_source_origin.write(aligned,data,mask,cpu.pc,cpu.ccr,bus.cycle());
 }
 void observe_operand_write(uint32_t raw,unsigned width,uint16_t value){
  if(!observe_sci1_operand_origin)return;
  const auto a=raw&0xffffff, aligned=a&~1u;
  const uint16_t mask=width==2?0xffff:(a&1?0x00ff:0xff00);
  const uint16_t data=width==2?value:uint16_t(value<<(a&1?0:8));
  if(!sci1_operand_origin.wants_write(aligned,mask,bus.cycle()))return;
  const auto cpu=init_cpu_sample();
  sci1_operand_origin.write(aligned,data,mask,cpu.pc,cpu.ccr,bus.cycle());
 }
 void write_byte(uint32_t a,uint8_t v){access("data_write",a,1,[&]{bus.write_byte(a,v);
   if(data_window.window)data_window.record(bus.cycle(),a,1,v,true);
   observe_writer_input(true,a,1,v);observe_source_write(a,1,v);observe_operand_write(a,1,v);observe_tstr_write(a,v);observe_init_write(a,1,v);const auto cycle=bus.cycle();if(observe_sci_writes&&cycle>=sci_first_cycle&&cycle<=sci_last_cycle)sci_writes.record(a,v,cycle);},v);}
 void write_word(uint32_t a,uint16_t v){access("data_write",a,2,[&]{bus.write_word(a,v);
   if(data_window.window)data_window.record(bus.cycle(),a,2,v,true);
   observe_writer_input(true,a,2,v);observe_source_write(a,2,v);observe_operand_write(a,2,v);observe_init_write(a,2,v);},v);}
 void bus_cycle(uint64_t t){bus.bus_cycle(t);}
 uint64_t update(uint64_t t){return bus.update(t);}
 int access_cycles(uint32_t a,unsigned w)const{return fixed_two_cycle_bus_control?2:bus.access_cycles(a,w);}
 uint64_t next_bus_event()const{return bus.next_bus_event();}
 uint8_t syscr_value()const{return bus.syscr_value();}
 void sync_cpu_ccr(uint8_t v){bus.sync_cpu_ccr(v);}
 // Preserve the last bus time and separately sample the CPU at IRQ acceptance.
 void observe_irq_taken(unsigned vector,uint32_t handler,uint8_t ccr,uint64_t cpu_cycle){
  sink.irq_observer.record(vector,bus.cycle(),handler&0xffffff,ccr,cpu_cycle);
 }
};
uint64_t number(const char*s,uint64_t maximum){
 const std::string_view v(s);uint64_t n=0;auto [end,error]=std::from_chars(v.data(),v.data()+v.size(),n);
 if(error!=std::errc{}||end!=v.data()+v.size()||n==0||n>maximum)throw std::invalid_argument("Invalid bounded numeric argument");
 return n;
}
uint16_t parse_adc_an3(std::string_view argument){
 constexpr std::string_view prefix="--adc-an3=";
 if(!argument.starts_with(prefix))throw std::invalid_argument("Expected --adc-an3=0..1023");
 const auto value=argument.substr(prefix.size());uint64_t n=0;
 const auto [end,error]=std::from_chars(value.data(),value.data()+value.size(),n);
 if(error!=std::errc{}||end!=value.data()+value.size()||n>1023)
  throw std::invalid_argument("AN3 sample must be an integer from 0 through 1023");
 return uint16_t(n);
}
std::array<uint16_t,8> parse_adc_scan(std::string_view argument){
 constexpr std::string_view prefix="--adc-scan=";
 if(!argument.starts_with(prefix))throw std::invalid_argument("Expected --adc-scan=AN0,AN1,AN2,AN3,AN4,AN5,AN6,AN7");
 std::array<uint16_t,8> values{};auto rest=argument.substr(prefix.size());
 for(std::size_t channel=0;channel<values.size();++channel){
  const auto comma=rest.find(',');const auto token=rest.substr(0,comma);
  uint64_t value=0;const auto [end,error]=std::from_chars(token.data(),token.data()+token.size(),value);
  if(token.empty()||error!=std::errc{}||end!=token.data()+token.size()||value>1023)
   throw std::invalid_argument("ADC scan samples must contain eight integers from 0 through 1023");
  values[channel]=uint16_t(value);
  if(channel+1<values.size()){
   if(comma==std::string_view::npos)throw std::invalid_argument("ADC scan requires exactly eight channel samples");
   rest.remove_prefix(comma+1);
  }else if(comma!=std::string_view::npos)throw std::invalid_argument("ADC scan requires exactly eight channel samples");
 }
 return values;
}
std::vector<uint8_t>load(const char*path){
 std::ifstream in(path,std::ios::binary|std::ios::ate);
 if(!in||in.tellg()!=std::streamoff(yamanix::An1xMemoryMap::rom_size))throw std::invalid_argument("Expected exactly 1048576 ROM bytes");
 std::vector<uint8_t>rom(yamanix::An1xMemoryMap::rom_size);in.seekg(0);
 if(!in.read(reinterpret_cast<char*>(rom.data()),std::streamsize(rom.size()))||in.peek()!=std::char_traits<char>::eof())
  throw std::runtime_error("ROM read failed or size changed");
 return rom;
}
}
#ifndef YAMANIX_AN1X_BOOT_PROBE_OBSERVER_TEST
int main(int argc,char**argv){
 try{
  if(argc<6||argc>20)throw std::invalid_argument("Usage: yamanix_an1x_boot_probe ROM cycles slice callbacks raw|swap16 [LCD_PROFILE] [--fixed-two-cycle-bus-control] [--vop3-clock-48k] [--adc-an3=0..1023|--adc-scan=AN0,AN1,AN2,AN3,AN4,AN5,AN6,AN7] [--observe-tstr] [--observe-sci-tx] [--observe-sci-writes[=FIRST:LAST]] [--observe-init-writes[=FIRST:LAST]] [--observe-init-reads] [--observe-result-reads] [--midi-rxd1] [--midi-byte=CYCLE:BYTE ...] [--observe-sci0-rx-reads] [--observe-sci1-rx-reads] [--observe-sci1-caller-condition] [--observe-sci1-operand-origin] [--observe-sci1-writer-input] [--observe-sci1-source-origin] [--observe-sci1-source-writer] [--observe-sci1-e5-origin] [--observe-irq[=FIRST]] [--observe-startup-prefix[=FIRST:LAST]] [--observe-panel=FIRST:LAST]");
  const auto cycles=number(argv[2],max_probe_cycles),slice=number(argv[3],max_probe_slice_cycles),limit=number(argv[4],max_probe_callbacks);
  const std::string view=argv[5];if(view!="raw"&&view!="swap16")throw std::invalid_argument("Expected raw or swap16 ROM view");
  std::string_view profile="disabled";bool profile_seen=false,observe_sci1_e5_origin=false,observe_sci1_source_writer=false,observe_sci1_operand_origin=false,observe_sci1_source_origin=false,observe_sci1_writer_input=false,observe_sci1_caller_condition=false,observe_midi_boundary=false,observe_result_reads=false,observe_init_reads=false,observe_init_writes=false,observe_startup_prefix=false,observe_irq=false,observe_tstr=false,observe_sci_tx=false,observe_sci_writes=false,vop3_clocked=false;std::optional<uint16_t> adc_sample;std::optional<std::array<uint16_t,8>> adc_scan_samples;
  uint64_t sci_first_cycle=0,sci_last_cycle=UINT64_MAX;
  std::optional<CycleWindow> init_write_window;
  std::optional<CycleWindow> prefix_window,data_window;
  std::optional<CycleWindow> panel_observation_window;
  struct ScheduledMidiByte {uint64_t cycle;uint8_t value;};
  std::vector<yamanix::SciCycleTimeline::RxEvent> midi;
  uint64_t irq_first=0;
  bool midi_rxd1=false;
  std::vector<ScheduledMidiByte> midi_bytes;
  std::optional<std::array<yamanix::SciCycleTimeline::RxEvent,30>> sci1_reply;
  std::optional<uint64_t> panel_chord_end,panel_menu_delay;uint8_t panel_rows5=8,panel_rows6=136;
  std::optional<CycleWindow> panel_window;
  bool panel_rows_seen=false,fixed_two_cycle_bus_control=false;
  bool observe_sci0_rx_reads=false,observe_sci1_rx_reads=false;
  for(int i=6;i<argc;++i){
   const std::string_view option(argv[i]);
   if(option=="--fixed-two-cycle-bus-control"){
    if(fixed_two_cycle_bus_control)throw std::invalid_argument("Duplicate fixed bus control option");
    fixed_two_cycle_bus_control=true;
   }
   else if(option=="--vop3-clock-48k"){if(vop3_clocked)throw std::invalid_argument("Duplicate VOP3 clock option");vop3_clocked=true;}
   else if(option.starts_with("--adc-an3=")){if(adc_sample)throw std::invalid_argument("Duplicate AN3 sample");adc_sample=parse_adc_an3(option);}
   else if(option.starts_with("--adc-scan=")){if(adc_scan_samples)throw std::invalid_argument("Duplicate ADC scan samples");adc_scan_samples=parse_adc_scan(option);}
   else if(option.starts_with("--panel-window=")){
    if(panel_window)throw std::invalid_argument("Duplicate panel window");
    panel_window=parse_cycle_window(option.substr(std::string_view("--panel-window=").size()));
   }
   else if(option.starts_with("--panel-rows=")){
    if(panel_rows_seen)throw std::invalid_argument("Duplicate panel row mask option");
    panel_rows_seen=true;
    const std::string fields(option.substr(13));const auto colon=fields.find(':');
    if(colon==std::string::npos)throw std::invalid_argument("Expected --panel-rows=SF:SG");
    const auto a=parse_panel_pressed_mask(std::string_view(fields).substr(0,colon));
    const auto b=parse_panel_pressed_mask(std::string_view(fields).substr(colon+1));
    panel_rows5=uint8_t(a);panel_rows6=uint8_t(b);
   }
   else if(option.starts_with("--observe-panel=")){
    if(panel_observation_window)throw std::invalid_argument("Duplicate panel observer option");
    panel_observation_window=parse_cycle_window(option.substr(std::string_view("--observe-panel=").size()));
   }
   else if(option.starts_with("--panel-menu-delay=")){
    if(panel_menu_delay)throw std::invalid_argument("Duplicate panel menu delay");
    panel_menu_delay=number(std::string(option.substr(std::string_view("--panel-menu-delay=").size())).c_str(),max_probe_cycles);
   }
   else if(option.starts_with("--panel-chord-end=")){
    if(panel_chord_end)throw std::invalid_argument("Duplicate panel chord end");
    panel_chord_end=number(std::string(option.substr(std::string_view("--panel-chord-end=").size())).c_str(),max_probe_cycles);
   }
   else if(option.starts_with("--sci1-reply=")){
    if(sci1_reply)throw std::invalid_argument("Duplicate SCI1 reply");
    const std::string fields(option.substr(13));
    const auto split=fields.find(':');
    if(split==std::string::npos||fields.size()-split!=7)
     throw std::invalid_argument("Expected SCI1 reply CYCLE:XXXXXX");
    const auto start=number(fields.substr(0,split).c_str(),max_probe_cycles);
    if(cycles<30*midi_bit_cycles||start>cycles-30*midi_bit_cycles)
     throw std::invalid_argument("SCI1 reply exceeds requested cycles");
    sci1_reply.emplace();
    for(unsigned i=0;i<3;++i){
     const auto digits=std::string_view(fields).substr(split+1+2*i,2);
     unsigned byte=0;
     const auto [end,error]=std::from_chars(digits.data(),digits.data()+digits.size(),byte,16);
     if(error!=std::errc{}||end!=digits.data()+digits.size())
      throw std::invalid_argument("Invalid SCI1 reply byte");
     const auto frame=schedule_midi_byte(start+i*10*midi_bit_cycles,uint8_t(byte),1);
     std::copy(frame.begin(),frame.end(),sci1_reply->begin()+i*10);
    }
   }
   else if(option=="--midi-rxd1"){
    if(midi_rxd1)throw std::invalid_argument("Duplicate RXD1 route");
    midi_rxd1=true;
   }
   else if(option.starts_with("--midi-byte=")){
    const std::string fields(option.substr(12));
    const auto separator=fields.find(':');
    if(separator==std::string::npos)throw std::invalid_argument("Expected MIDI CYCLE:BYTE");
    const auto start=number(fields.substr(0,separator).c_str(),max_probe_cycles);
    const auto digits=std::string_view(fields).substr(separator+1);
    unsigned byte=0;
    const auto [end,error]=std::from_chars(digits.data(),digits.data()+digits.size(),byte);
    if(error!=std::errc{}||end!=digits.data()+digits.size()||byte>255||
       cycles<10*midi_bit_cycles||start>cycles-10*midi_bit_cycles)
     throw std::invalid_argument("Invalid MIDI byte or frame exceeds requested cycles");
    if(!midi_bytes.empty()&&start<midi_bytes.back().cycle+10*midi_bit_cycles)
     throw std::invalid_argument("MIDI byte frames must be ordered and non-overlapping");
    const auto frame=schedule_midi_byte(start,uint8_t(byte));
    midi.insert(midi.end(),frame.begin(),frame.end());
    midi_bytes.push_back({start,uint8_t(byte)});
   }
   else if(option=="--observe-midi-boundary"){
    if(observe_midi_boundary)throw std::invalid_argument("Duplicate MIDI boundary observer");
    observe_midi_boundary=true;
   }
   else if(option=="--observe-sci0-rx-reads"){
    if(observe_sci0_rx_reads)throw std::invalid_argument("Duplicate SCI0 receive read observer option");
    observe_sci0_rx_reads=true;
   }
   else if(option=="--observe-sci1-rx-reads"){
    if(observe_sci1_rx_reads)throw std::invalid_argument("Duplicate SCI1 receive read observer option");
    observe_sci1_rx_reads=true;
   }
   else if(option=="--observe-sci1-e5-origin"){
    if(observe_sci1_e5_origin)throw std::invalid_argument("Duplicate SCI1 E5 origin observer");
    observe_sci1_e5_origin=true;
   }
   else if(option=="--observe-sci1-source-writer"){
    if(observe_sci1_source_writer)throw std::invalid_argument("Duplicate SCI1 source writer observer");
    observe_sci1_source_writer=true;
   }
   else if(option=="--observe-sci1-source-origin"){
    if(observe_sci1_source_origin)throw std::invalid_argument("Duplicate SCI1 source origin observer");
    observe_sci1_source_origin=true;
   }
   else if(option=="--observe-sci1-writer-input"){
    if(observe_sci1_writer_input)throw std::invalid_argument("Duplicate SCI1 writer input observer");
    observe_sci1_writer_input=true;
   }
   else if(option=="--observe-sci1-operand-origin"){
    if(observe_sci1_operand_origin)throw std::invalid_argument("Duplicate SCI1 operand origin observer");
    observe_sci1_operand_origin=true;
   }
   else if(option=="--observe-sci1-caller-condition"){
    if(observe_sci1_caller_condition)throw std::invalid_argument("Duplicate SCI1 caller observer");
    observe_sci1_caller_condition=true;
   }
   else if(option.starts_with("--observe-data-window=")){
    if(data_window)throw std::invalid_argument("Duplicate data window");
    data_window=parse_cycle_window(option.substr(std::string_view("--observe-data-window=").size()));
   }
   else if(option=="--observe-startup-prefix"){if(observe_startup_prefix)throw std::invalid_argument("Duplicate startup prefix option");observe_startup_prefix=true;}
   else if(option.starts_with("--observe-startup-prefix=")){
    if(observe_startup_prefix)throw std::invalid_argument("Duplicate startup prefix option");
    prefix_window=parse_cycle_window(option.substr(std::string_view("--observe-startup-prefix=").size()));
    observe_startup_prefix=true;
   }
   else if(option=="--observe-irq"||option.starts_with("--observe-irq=")){
    if(observe_irq)throw std::invalid_argument("Duplicate IRQ observer option");
    observe_irq=true;
    if(option.starts_with("--observe-irq="))
     irq_first=number(std::string(option.substr(14)).c_str(),cycles);
   }
   else if(option=="--observe-tstr"){if(observe_tstr)throw std::invalid_argument("Duplicate TSTR observer option");observe_tstr=true;}
   else if(option=="--observe-result-reads"){
    if(observe_result_reads)throw std::invalid_argument("Duplicate result read observer option");
    observe_result_reads=true;
   }
   else if(option=="--observe-init-reads"){
    if(observe_init_reads)throw std::invalid_argument("Duplicate initialization read observer option");
    observe_init_reads=true;
   }
   else if(option=="--observe-init-writes"){
    if(observe_init_writes)throw std::invalid_argument("Duplicate initialization observer option");
    observe_init_writes=true;
   }
   else if(option.starts_with("--observe-init-writes=")){
    if(observe_init_writes)throw std::invalid_argument("Duplicate initialization observer option");
    init_write_window=parse_cycle_window(option.substr(std::string_view("--observe-init-writes=").size()));
    observe_init_writes=true;
   }
   else if(option=="--observe-sci-writes"){if(observe_sci_writes)throw std::invalid_argument("Duplicate SCI write observer option");observe_sci_writes=true;}
   else if(option.starts_with("--observe-sci-writes=")){
    if(observe_sci_writes)throw std::invalid_argument("Duplicate SCI write observer option");
    const auto window=parse_cycle_window(option.substr(std::string_view("--observe-sci-writes=").size()));
    sci_first_cycle=window.first;
    sci_last_cycle=window.last;
    observe_sci_writes=true;
   }
   else if(option=="--observe-sci-tx"){if(observe_sci_tx)throw std::invalid_argument("Duplicate SCI TX observer option");observe_sci_tx=true;}
   else if(option=="lcd-16mhz"||option=="lcd-meg-observe-16mhz"||
           option=="lcd-meg-source-stubs-16mhz"||option=="lcd-meg-vop3-register-experiment-16mhz"||
           option=="lcd-meg-vop3-level-experiment-16mhz"||option=="lcd-meg-vop3-idle-panel-experiment-16mhz"||option=="lcd-meg-vop3-t6-panel-experiment-16mhz"){
    if(profile_seen)throw std::invalid_argument("Duplicate LCD profile");profile=option;profile_seen=true;
   }
   else throw std::invalid_argument("Unexpected or duplicate probe option");
  }
  if(adc_sample&&adc_scan_samples)throw std::invalid_argument("Choose either --adc-an3 or --adc-scan, not both");
  const bool lcd_enabled=profile_seen;
  const bool service_panel=profile=="lcd-meg-vop3-t6-panel-experiment-16mhz";
  if(midi_rxd1){
   if(midi_bytes.empty()||midi_bytes.size()>3||sci1_reply||observe_midi_boundary)
    throw std::invalid_argument("RXD1 requires 1-3 MIDI bytes without SCI1 reply or SCI0 boundary observer");
   for(auto& event:midi)event.channel=1;
  }
  if(sci1_reply&&(!service_panel||!midi.empty()))
   throw std::invalid_argument("SCI1 reply requires the T6 panel profile and a separate run from MIDI input");
  if((panel_chord_end||panel_menu_delay)&&!service_panel)throw std::invalid_argument("Panel timing requires T6 panel profile");
  const bool panel=service_panel||profile=="lcd-meg-vop3-idle-panel-experiment-16mhz";
  if((panel_window||panel_rows_seen)&&!service_panel)throw std::invalid_argument("Panel stimulus options require the T6 panel profile");
  if(panel_observation_window&&!panel)throw std::invalid_argument("Panel observer requires a panel profile");
  const bool level=panel||profile=="lcd-meg-vop3-level-experiment-16mhz";
  const bool native=level||profile=="lcd-meg-vop3-register-experiment-16mhz";
  if(vop3_clocked&&!native)throw std::invalid_argument("VOP3 sample clock requires a native VOP3 profile");
  const bool source_status=native||profile=="lcd-meg-source-stubs-16mhz";
  const bool meg_enabled=source_status||profile=="lcd-meg-observe-16mhz";
  if(lcd_enabled&&!meg_enabled&&profile!="lcd-16mhz")throw std::invalid_argument("Unknown LCD profile");
  auto rom=load(argv[1]);if(view=="swap16")for(std::size_t i=0;i<rom.size();i+=2)std::swap(rom[i],rom[i+1]);
  const auto reset_target=((uint32_t(rom[1])<<16)|(uint32_t(rom[2])<<8)|rom[3]);
  if(reset_target&1)throw std::invalid_argument("Odd reset target;verify explicit ROM byte order");
  Sink sink(lcd_enabled,meg_enabled,source_status,native,level,panel,vop3_clocked);sink.service_panel=service_panel;if(panel_chord_end)sink.panel_chord_end=*panel_chord_end;sink.panel_menu_delay=panel_menu_delay.value_or(0);sink.panel_rows5=uint8_t(panel_rows5);sink.panel_rows6=uint8_t(panel_rows6);sink.panel_window=panel_window;sink.panel_observer.enabled=panel_observation_window.has_value();sink.panel_observer.window=panel_observation_window;sink.irq_observer.enabled=observe_irq;sink.an3_sample=adc_sample;sink.adc_scan_samples=adc_scan_samples;sink.observe_sci_tx=observe_sci_tx;Host host(rom,sink,observe_tstr,sci1_reply ? std::span<const yamanix::SciCycleTimeline::RxEvent>(*sci1_reply) : std::span<const yamanix::SciCycleTimeline::RxEvent>(midi));host.observe_startup_prefix=observe_startup_prefix;host.startup_prefix.window=prefix_window;host.data_window.window=data_window;host.observe_panel_reads=panel_observation_window.has_value();host.observe_sci0_rx_reads=observe_sci0_rx_reads;host.observe_sci1_rx_reads=observe_sci1_rx_reads;host.observe_sci_writes=observe_sci_writes;host.sci_first_cycle=sci_first_cycle;host.sci_last_cycle=sci_last_cycle;yamanix::H8FirstInstructions<Host>cpu(host,0,&host.bus.irq());
  host.observe_sci1_operand_origin=observe_sci1_operand_origin;
  host.observe_sci1_e5_origin=observe_sci1_e5_origin;
  host.observe_sci1_source_origin=observe_sci1_source_origin;
  host.observe_sci1_source_writer=observe_sci1_source_writer;
  host.observe_sci1_writer_input=observe_sci1_writer_input;
  host.observe_sci1_caller_condition=observe_sci1_caller_condition;
  if(observe_sci1_caller_condition||observe_sci1_writer_input||observe_sci1_source_writer||observe_sci1_e5_origin)host.condition_registers=[&]{return cpu.snapshot().registers;};
  host.observe_init_writes=observe_init_writes;
  if(init_write_window)host.init_writes=yamanix::An1xInitWriteObserver(init_write_window->first,init_write_window->last);
  host.observe_init_reads=observe_init_reads;
  host.observe_result_reads=observe_result_reads;
  sink.irq_observer.first_cycle=irq_first;
  host.observe_midi_boundary=observe_midi_boundary;
  sink.midi_channel=midi_rxd1?1:0;
  sink.midi_observation_enabled=observe_midi_boundary||midi_rxd1;
  if(observe_init_writes||observe_init_reads||observe_result_reads||observe_midi_boundary||observe_sci1_operand_origin||observe_sci1_writer_input||observe_sci1_source_origin||observe_sci1_e5_origin)host.init_cpu_sample=[&]{
   const auto state=cpu.snapshot();
   return yamanix::An1xInitWriteObserver::Cpu{state.npc,state.pir,state.ccr};
  };
  host.fixed_two_cycle_bus_control=fixed_two_cycle_bus_control;
  uint64_t completed=0,calls=0;std::string error;
  try{while(completed<cycles){const auto count=std::min(slice,cycles-completed);
   calls+=cpu.run(completed,int(count),std::size_t(limit-calls));completed+=count;
   if(sink.vop3)sink.vop3->advance_vop3_clock(host.bus.cycle());
  }}catch(const std::exception&e){error=e.what();}
  const auto state=cpu.snapshot();
  yamanix_vop3_metrics metrics{};bool metrics_available=true;
  try{if(sink.vop3)metrics=sink.vop3->vop3_metrics();}catch(const std::exception&){metrics_available=false;}
  auto pair=[&](const uint64_t* values){if(metrics_available)std::cout<<'['<<values[0]<<','<<values[1]<<']';else std::cout<<"null";};
  const char*stop_reason=error.empty()?"cycle_limit":error=="H8 execution callback limit"?"callback_limit":"execution_error";
  std::cout<<"{\"schema_version\":1,\"status\":"<<std::quoted(error.empty()?"cycle_limit":"stopped")
   <<",\"stop_reason\":"<<std::quoted(stop_reason)<<",\"callback_limit_requested\":"<<limit
   <<",\"lcd_profile\":"<<std::quoted(profile)
   <<",\"bus_cost_profile\":"<<std::quoted(fixed_two_cycle_bus_control?"fixed-two-cycle-control":"an1x-wait-profile")
   <<",\"adc_an3_input_profile\":"<<std::quoted(adc_sample?"explicit-constant":adc_scan_samples?"explicit-constant-from-eight-channel-scan":"disabled")
   <<",\"adc_an3_value\":";
  if(adc_sample)std::cout<<*adc_sample;else if(adc_scan_samples)std::cout<<adc_scan_samples->at(3);else std::cout<<"null";
  std::cout<<",\"adc_an3_samples\":"<<sink.an3_sample_count<<",\"adc_an3_first_sample_cycle\":";
  if(sink.an3_sample_count)std::cout<<sink.an3_first_sample_cycle;else std::cout<<"null";
  std::cout<<",\"adc_scan_input_profile\":"<<std::quoted(adc_scan_samples?"explicit-constant-eight-channel":"disabled")<<",\"adc_scan_values\":";
  if(adc_scan_samples){std::cout<<'[';for(std::size_t i=0;i<adc_scan_samples->size();++i){if(i)std::cout<<',';std::cout<<adc_scan_samples->at(i);}std::cout<<']';}else std::cout<<"null";
  std::cout<<",\"adc_scan_sample_counts\":[";for(std::size_t i=0;i<sink.adc_scan_sample_counts.size();++i){if(i)std::cout<<',';std::cout<<sink.adc_scan_sample_counts[i];}std::cout<<']';
  std::cout<<",\"adc_scan_first_sample_cycles\":[";for(std::size_t i=0;i<sink.adc_scan_first_sample_cycles.size();++i){if(i)std::cout<<',';if(sink.adc_scan_first_sample_cycles[i])std::cout<<*sink.adc_scan_first_sample_cycles[i];else std::cout<<"null";}std::cout<<']';
  std::cout
   <<",\"meg_observed_controls\":"<<(sink.meg_sink()?sink.meg_sink()->meg_observation().count:0)
   <<",\"meg_source_status_reads\":"<<(sink.meg_sink()?sink.meg_sink()->meg_status_reads():0)
   <<",\"vop3_profile\":"<<std::quoted(vop3_clocked?"clocked-native-registers-experimental-upload":level?"native-registers-experimental-upload-and-level":native?"native-registers-experimental-upload":"disabled")
   <<",\"vop3_sample_clock_hz\":"<<(vop3_clocked?48000:0)
   <<",\"vop3_metrics_available\":"<<(metrics_available?"true":"false")
   <<",\"vop3_writes\":";pair(metrics.writes);
  std::cout<<",\"vop3_reads\":";pair(metrics.reads);
  std::cout<<",\"vop3_sample_passes\":";pair(metrics.sample_passes);
  std::cout
   <<",\"audio_accepted\":false"
   <<",\"firmware_boot_accepted\":false,\"rom_view\":"<<std::quoted(view)<<",\"reset_target\":"<<reset_target<<",\"cycles_requested\":"<<cycles<<",\"completed_slice_cycles\":"<<completed
   <<",\"midi_input_events_consumed\":"<<host.bus.consumed_input()
   <<",\"midi_rx_channel\":"<<(midi.empty()?"null":(midi_rxd1?"1":"0"))
   <<",\"midi_byte_schedule\":";
  if(midi_bytes.empty())std::cout<<"null";
  else{std::cout<<'[';for(std::size_t i=0;i<midi_bytes.size();++i){if(i)std::cout<<',';const auto& event=midi_bytes[i];std::cout<<"{\"cycle\":"<<event.cycle<<",\"byte\":"<<unsigned(event.value)<<'}';}std::cout<<']';}
  std::cout<<",\"completed_slice_callbacks\":"<<calls<<",\"peripheral_cycle\":"<<host.bus.cycle()
   <<",\"pc\":"<<state.pc<<",\"instruction_state\":"<<state.state<<",\"instruction_substate\":"<<state.substate
   <<",\"cpu_failed\":"<<(cpu.failed()?"true":"false")<<",\"fault_access\":";
  if(host.fault){std::cout<<"{\"kind\":"<<std::quoted(host.kind)<<",\"address\":"<<host.address<<",\"width\":"<<host.width;
   if(host.fault_has_value)std::cout<<",\"value\":"<<host.fault_value;
   std::cout<<'}';}
  else std::cout<<"null";
  if(data_window){std::cout<<",\"data_window\":";host.data_window.print();}
  std::cout<<",\"startup_prefix\":";if(observe_startup_prefix)host.startup_prefix.write();else std::cout<<"null";
  std::cout<<",\"startup_prefix_window\":";host.startup_prefix.write_window();
  std::cout<<",\"sci1_writer_input\":";
  if(!observe_sci1_writer_input)std::cout<<"null";
  else{
   const auto& t=host.sci1_writer_input;
   std::cout<<"{\"capacity\":"<<t.capacity<<",\"dropped\":"<<t.dropped()<<",\"dispatches\":[";
   for(std::size_t i=0;i<t.dispatch_count();++i){if(i)std::cout<<',';const auto& e=t.dispatch_at(i);
    std::cout<<"{\"pc\":"<<e.pc<<",\"opcode\":"<<e.opcode<<",\"ccr\":"<<unsigned(e.ccr)
     <<",\"cycle\":"<<e.cycle<<",\"registers\":[";
    for(std::size_t j=0;j<e.registers.size();++j){if(j)std::cout<<',';std::cout<<e.registers[j];}
    std::cout<<"]}";
   }
   std::cout<<"],\"accesses\":[";
   for(std::size_t i=0;i<t.access_count();++i){if(i)std::cout<<',';const auto& e=t.access_at(i);
    std::cout<<"{\"write\":"<<(e.write?"true":"false")<<",\"address\":"<<e.address<<",\"pc\":"<<e.pc
     <<",\"mask\":"<<e.mask<<",\"value\":"<<unsigned(e.value)<<",\"ccr\":"<<unsigned(e.ccr)
     <<",\"cycle\":"<<e.cycle<<'}';
   }
   std::cout<<"]}";
  }
  if(observe_sci1_e5_origin){
   std::cout<<",\"sci1_stack\":[";
   for(unsigned i=0;i<4;++i){
    const auto& l=host.stack_trace.lanes[i];
    if(i)std::cout<<',';
    std::cout<<'['<<0x2301aa+i<<','<<l.count<<','<<l.cycle<<','<<l.value<<','<<l.mask<<','<<l.pc<<','<<l.ccr<<']';
   }
   std::cout<<']';
  }
  std::cout<<",\"sci1_e5_origin\":";
  if(!observe_sci1_e5_origin)std::cout<<"null";
  else{
   const auto& t=host.sci1_e5_origin;
   auto write_dispatch=[](const yamanix::Sci1E5OriginTrace::Dispatch* e){
    if(!e){std::cout<<"null";return;}
    std::cout<<"{\"pc\":"<<e->pc<<",\"opcode\":"<<e->opcode<<",\"ccr\":"<<unsigned(e->ccr)
     <<",\"cycle\":"<<e->cycle<<",\"registers\":[";
    for(std::size_t i=0;i<e->registers.size();++i){if(i)std::cout<<',';std::cout<<e->registers[i];}
    std::cout<<"]}";
   };
   std::cout<<"{\"reached\":"<<(t.reached()?"true":"false")<<",\"before\":";write_dispatch(t.before());
   std::cout<<",\"after\":";write_dispatch(t.after());
   std::cout<<",\"predecessor\":";write_dispatch(t.predecessor());
   std::cout<<",\"target\":";write_dispatch(t.target());
   std::cout<<",\"dropped\":"<<t.dropped()<<",\"reads\":[";
   for(std::size_t i=0;i<t.read_count();++i){if(i)std::cout<<',';const auto& r=t.read_at(i);
    std::cout<<"{\"address\":"<<r.address<<",\"value\":"<<r.value<<",\"mask\":"<<r.mask<<",\"cycle\":"<<r.cycle<<'}';
   }
   std::cout<<"]}";
  }
  std::cout<<",\"sci1_source_writer\":";
  if(!observe_sci1_source_writer)std::cout<<"null";
  else{
   const auto& t=host.sci1_source_writer;
   std::cout<<"{\"capacity\":"<<t.capacity<<",\"dropped\":"<<t.dropped()<<",\"dispatches\":[";
   for(std::size_t i=0;i<t.count();++i){if(i)std::cout<<',';const auto& e=t.event(i);
    std::cout<<"{\"pc\":"<<e.pc<<",\"opcode\":"<<e.opcode<<",\"ccr\":"<<unsigned(e.ccr)
     <<",\"cycle\":"<<e.cycle<<",\"registers\":[";
    for(std::size_t j=0;j<e.registers.size();++j){if(j)std::cout<<',';std::cout<<e.registers[j];}
    std::cout<<"]}";
   }
   std::cout<<"]}";
  }
  std::cout<<",\"sci1_source_origin\":";
  if(!observe_sci1_source_origin)std::cout<<"null";
  else{
   const auto& origin=host.sci1_source_origin;
   std::cout<<"{\"writes\":"<<origin.writes()<<",\"reads\":"<<origin.reads()<<",\"last_write\":";
   if(const auto& w=origin.last_write())
    std::cout<<"{\"value\":"<<unsigned(w->value())<<",\"mask\":"<<w->mask<<",\"pc\":"<<w->pc
     <<",\"ccr\":"<<unsigned(w->ccr)<<",\"cycle\":"<<w->cycle<<'}';
   else std::cout<<"null";
   std::cout<<",\"read\":";
   if(const auto& r=origin.selected_read())
    std::cout<<"{\"value\":"<<unsigned(r->value())<<",\"cycle\":"<<r->cycle<<'}';
   else std::cout<<"null";
   std::cout<<'}';
  }
  std::cout<<",\"sci1_operand_origin\":";
  if(!observe_sci1_operand_origin)std::cout<<"null";
  else{
   const auto& origin=host.sci1_operand_origin;
   std::cout<<"{\"writes\":"<<origin.writes()<<",\"reads\":"<<origin.reads()<<",\"last_write\":";
   if(const auto& w=origin.last_write())
    std::cout<<"{\"value\":"<<unsigned(w->value())<<",\"mask\":"<<w->mask<<",\"pc\":"<<w->pc
     <<",\"ccr\":"<<unsigned(w->ccr)<<",\"cycle\":"<<w->cycle<<'}';
   else std::cout<<"null";
   std::cout<<",\"read\":";
   if(const auto& r=origin.selected_read())
    std::cout<<"{\"value\":"<<unsigned(r->value())<<",\"cycle\":"<<r->cycle<<'}';
   else std::cout<<"null";
   std::cout<<'}';
  }
  std::cout<<",\"sci1_caller_condition\":";
  if(!observe_sci1_caller_condition)std::cout<<"null";
  else{
   const auto& trace=host.sci1_caller_condition;
   std::cout<<"{\"capacity\":"<<trace.capacity<<",\"dropped\":"<<trace.dropped()<<",\"events\":[";
   for(std::size_t i=0;i<trace.count();++i){
    if(i)std::cout<<',';const auto&e=trace.event(i);
    std::cout<<"{\"pc\":"<<e.pc<<",\"opcode\":"<<e.opcode<<",\"ccr\":"<<unsigned(e.ccr)
     <<",\"cycle\":"<<e.cycle<<",\"registers\":[";
    for(std::size_t j=0;j<e.registers.size();++j){if(j)std::cout<<',';std::cout<<e.registers[j];}
    std::cout<<"]}";
   }
   std::cout<<"],\"reads\":[";
   for(std::size_t i=0;i<trace.read_count();++i){
    if(i)std::cout<<',';const auto&r=trace.read_event(i);
    std::cout<<"{\"address\":"<<r.address<<",\"value\":"<<unsigned(r.value)<<",\"cycle\":"<<r.cycle<<'}';
   }
   std::cout<<"]}";
  }
  std::cout<<",\"irq_observations\":";sink.irq_observer.write();
  std::cout<<",\"tstr_observations\":";host.write_tstr_observations();
  std::cout<<",\"result_read_observations\":";
  if(!observe_result_reads)std::cout<<"null";
  else{
   std::cout<<"{\"capacity_per_group\":"<<yamanix::An1xResultReadObserver::per_group
    <<",\"first_cycle\":"<<yamanix::An1xResultReadObserver::first_cycle<<",\"events\":[";
   bool first=true;
   for(const auto&e:host.result_reads.events()){
    if(!first)std::cout<<',';first=false;
    std::cout<<"{\"address\":"<<e.address<<",\"data\":"<<e.data<<",\"mask\":"<<e.mask
     <<",\"pc\":"<<e.pc<<",\"ccr\":"<<unsigned(e.ccr)<<",\"cycle\":"<<e.cycle<<",\"continuation\":";
    if(!e.continuation)std::cout<<"null";
    else {const auto&c=*e.continuation;
     std::cout<<"{\"pc\":"<<c.pc<<",\"opcode\":"<<c.opcode<<",\"ccr\":"<<unsigned(c.ccr)<<",\"cycle\":"<<c.cycle<<'}';}
    std::cout<<'}';
   }
   std::cout<<"]}";
  }
  std::cout<<",\"init_read_observations\":";
  if(!observe_init_reads)std::cout<<"null";
  else{
   std::cout<<"{\"capacity_per_device\":"<<yamanix::An1xInitReadObserver::per_device
    <<",\"first_cycle\":"<<yamanix::An1xInitReadObserver::first_cycle<<",\"events\":[";
   bool first=true;
   for(const auto&e:host.init_reads.events()){
    if(!first)std::cout<<',';first=false;
    std::cout<<"{\"address\":"<<e.address<<",\"data\":"<<e.data<<",\"mask\":"<<e.mask
     <<",\"pc\":"<<e.pc<<",\"ccr\":"<<unsigned(e.ccr)<<",\"cycle\":"<<e.cycle<<",\"continuation\":";
    if(!e.continuation)std::cout<<"null";
    else {const auto&c=*e.continuation;
     std::cout<<"{\"pc\":"<<c.pc<<",\"opcode\":"<<c.opcode<<",\"ccr\":"<<unsigned(c.ccr)<<",\"cycle\":"<<c.cycle<<'}';}
    std::cout<<'}';
   }
   std::cout<<"]}";
  }
  std::cout<<",\"init_write_observations\":";
  if(!observe_init_writes)std::cout<<"null";
  else{
   std::cout<<"{\"capacity\":"<<yamanix::An1xInitWriteObserver::capacity
    <<",\"first_cycle\":"<<host.init_writes.first();
   if(init_write_window)std::cout<<",\"last_cycle\":"<<host.init_writes.last();
   std::cout<<",\"events\":[";
   bool first=true;
   for(const auto&e:host.init_writes.events()){
    if(!first)std::cout<<',';first=false;
    std::cout<<"{\"address\":"<<e.address<<",\"data\":"<<e.data<<",\"mask\":"<<e.mask
     <<",\"pc\":"<<e.pc<<",\"ccr\":"<<unsigned(e.ccr)<<",\"cycle\":"<<e.cycle<<",\"continuation\":";
    if(!e.continuation)std::cout<<"null";
    else {const auto&c=*e.continuation;
     std::cout<<"{\"pc\":"<<c.pc<<",\"opcode\":"<<c.opcode<<",\"ccr\":"<<unsigned(c.ccr)<<",\"cycle\":"<<c.cycle<<'}';}
    std::cout<<'}';
   }
   std::cout<<"]}";
  }
  std::cout<<",\"midi_input_snapshots\":";
  if(!sink.midi_observation_enabled)std::cout<<"null";
  else {
   std::cout<<'[';
   for(std::size_t i=0;i<sink.midi_input_count;++i){
    if(i)std::cout<<',';
    const auto& e=sink.midi_input_samples[i];
    std::cout<<"{\"cycle\":"<<e.cycle<<",\"level\":"<<unsigned(e.level)
     <<",\"scr\":"<<unsigned(e.scr)<<",\"ssr\":"<<unsigned(e.ssr)<<'}';
   }
   std::cout<<']';
  }
  std::cout<<",\"midi_boundary_observations\":";
  if(!observe_midi_boundary)std::cout<<"null";
  else {
   std::cout<<"{\"first\":"<<yamanix::An1xMidiBoundaryObserver::first
    <<",\"last\":"<<yamanix::An1xMidiBoundaryObserver::last<<",\"per_group\":8,\"events\":[";
   bool first=true;
   const auto events=host.midi_boundary.events();
   for(std::size_t i=0;i<events.size();++i){
    if(!first)std::cout<<',';first=false;
    const auto& e=events[i];
    std::cout<<"{\"group\":"<<host.midi_boundary.event_group(i)<<",\"address\":"<<e.address
     <<",\"data\":"<<e.data<<",\"mask\":"<<e.mask<<",\"pc\":"<<e.pc
     <<",\"ccr\":"<<unsigned(e.ccr)<<",\"cycle\":"<<e.cycle<<",\"continuation\":";
    if(!e.continuation)std::cout<<"null";
    else {const auto& c=*e.continuation;
     std::cout<<"{\"pc\":"<<c.pc<<",\"opcode\":"<<c.opcode<<",\"ccr\":"<<unsigned(c.ccr)<<",\"cycle\":"<<c.cycle<<'}';}
    std::cout<<'}';
   }
   std::cout<<"]}";
  }
  std::cout<<",\"sci_write_observations\":";
  if(!observe_sci_writes)std::cout<<"null";
  else{
   std::cout<<"{\"capacity\":"<<An1xSciAccessObserver::capacity<<",\"dropped\":"<<host.sci_writes.dropped()<<",\"events\":[";
   bool first=true;for(const auto&e:host.sci_writes.retained()){
    if(!first)std::cout<<',';first=false;
    std::cout<<"{\"address\":"<<e.address<<",\"value\":"<<unsigned(e.value)<<",\"cycle\":"<<e.cycle<<'}';
   }std::cout<<"]}";
  }
  auto print_rx_trace=[](bool enabled,const An1xSciAccessObserver& trace){
  if(!enabled)std::cout<<"null";
  else{
   std::cout<<"{\"capacity\":"<<An1xSciAccessObserver::capacity<<",\"dropped\":"<<trace.dropped()<<",\"events\":[";
   bool first=true;
   for(const auto& event:trace.retained()){
    if(!first)std::cout<<',';
    first=false;
    std::cout<<"{\"address\":"<<event.address<<",\"width\":"<<event.width<<",\"value\":"<<unsigned(event.value)<<",\"cycle\":"<<event.cycle<<'}';
   }
   std::cout<<"]}";
  }
  };
  std::cout<<",\"sci0_rx_read_observations\":";
  print_rx_trace(observe_sci0_rx_reads,host.sci0_rx_reads);
  std::cout<<",\"sci1_rx_read_observations\":";
  print_rx_trace(observe_sci1_rx_reads,host.sci1_rx_reads);
  std::cout<<",\"sci_tx_observations\":";
  if(!observe_sci_tx)std::cout<<"null";
  else{
   const auto events=sink.sci_tx_observer.retained();
   std::cout<<"{\"capacity\":"<<An1xSciTxObserver::capacity<<",\"dropped\":"<<sink.sci_tx_observer.dropped()<<",\"events\":[";
   for(std::size_t i=0;i<events.size();++i){if(i)std::cout<<',';const auto&e=events[i];
    std::cout<<"{\"channel\":"<<e.channel<<",\"cycle\":"<<e.cycle<<",\"level\":"<<(e.level?"true":"false")<<",\"first_observation\":"<<(e.first_observation?"true":"false")<<'}';
   }
   std::cout<<"]}";
  }
  if(panel){
   std::cout<<",\"panel_pressed_reads\":"<<sink.panel_pressed_reads<<",\"panel_counts\":[";
   for(unsigned i=0;i<8;++i){if(i)std::cout<<',';std::cout<<sink.panel_counts[i];}
   std::cout<<"],\"panel_first_cycles\":[";
   for(unsigned i=0;i<8;++i){if(i)std::cout<<',';if(sink.panel_counts[i])std::cout<<sink.panel_first[i];else std::cout<<"null";}
   std::cout<<"]";
   const auto& state=sink.meg_sink()->lcd_state();
   std::cout<<",\"panel_lcd_ddram\":[";
   for(unsigned i=0;i<state.ddram.size();++i){if(i)std::cout<<',';std::cout<<unsigned(state.ddram[i]);}
   std::cout<<"],\"panel_read_observations\":";
   sink.panel_observer.write();
  }
  std::cout<<",\"tx_edges\":"<<sink.tx_count<<",\"clock_edges\":"<<sink.clock_count<<",\"gpio_writes\":"<<sink.gpio_writes
   <<",\"error\":"<<std::quoted(error)<<"}\n";
  return error.empty()?0:2;
 }catch(const std::exception&e){std::cout<<"{\"schema_version\":1,\"status\":\"input_error\",\"firmware_boot_accepted\":false,\"error\":"<<std::quoted(e.what())<<"}\n";return 1;}
}
#endif
