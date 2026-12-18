#pragma once
#include "an1x_meg_research_sink.h"
#include "vop3_native_backend.h"
#include "vop3_host_word_adapter.h"
#include <limits>
namespace yamanix {
// Explicit VOP3 research composition. Sample advancement is opt-in;no audio.
class An1xVop3ResearchSink:public An1xMegResearchSink {
public:
 using Adapter=Vop3HostWordAdapter<Vop3NativeBackend>;
 explicit An1xVop3ResearchSink(uint64_t scale,
   Adapter::ControlPolicy control=Adapter::ControlPolicy::reject,
   MegSourceStatus::Policy status=MegSourceStatus::Policy::reject,
   Vop3LevelReadPolicy level=Vop3LevelReadPolicy::reject,bool sample_clock=false)
  :An1xMegResearchSink(scale,status),policy_(control),level_(level),sample_clock_(sample_clock),vop3_(std::make_unique<State>(control,level)){}
 void advance_vop3_clock(uint64_t cycle){
  if(!sample_clock_)return;
  access(cycle,[&]{advance_clock(cycle);});
 }
 bool vop3_word_enabled()const{return true;}
 void vop3_write_word(uint32_t address,uint64_t cycle,uint16_t value){
  access(cycle,[&]{advance_clock(cycle);vop3_->adapter.write_word(address,value);});
 }
 uint16_t vop3_read_word(uint32_t address,uint64_t cycle){
  return access(cycle,[&]{advance_clock(cycle);return vop3_->adapter.read_word(address);});
 }
 Vop3NativeBackend::Snapshot vop3_snapshot(){return vop3_->backend.snapshot();}
 yamanix_vop3_metrics vop3_metrics(){return vop3_->backend.metrics();}
 // External sink reset is explicit while machine stopped;subset bus reset retains it.
 void cold_reset() override{auto next=std::make_unique<State>(policy_,level_);An1xMegResearchSink::cold_reset();vop3_.swap(next);clock_ns_=0;}
private:
 static uint64_t cycle_to_ns(uint64_t cycle){
  if(cycle/2>std::numeric_limits<uint64_t>::max()/125)throw std::overflow_error("VOP3 clock cycle overflow");
  return (cycle/2)*125+(cycle%2)*62;
 }
 void advance_clock(uint64_t cycle){
  if(!sample_clock_)return;
  const auto target=cycle_to_ns(cycle);
  while(clock_ns_<target){
   const auto next=target-clock_ns_>80000000?clock_ns_+80000000:target;
   vop3_->backend.advance(next);
   clock_ns_=next;
  }
 }
 struct State {Vop3NativeBackend backend;Adapter adapter;
  explicit State(Adapter::ControlPolicy policy,Vop3LevelReadPolicy level):backend(level),adapter(backend,policy,level){}
 };
 Adapter::ControlPolicy policy_;Vop3LevelReadPolicy level_;bool sample_clock_;uint64_t clock_ns_=0;std::unique_ptr<State> vop3_;
};
}
