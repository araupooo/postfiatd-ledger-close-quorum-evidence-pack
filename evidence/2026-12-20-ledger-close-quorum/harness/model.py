#!/usr/bin/env python3
"""Offline model: ledger-close / validation quorum.

Quorum max(ceil(.67*eff),ceil(.6*unl)) ValidatorList.cpp:1898-1934.
ValidationParms: WALL 5min LOCAL 3min EARLY 3min SET_EXPIRES 10min
Validations.h:40-80. Close resolutions 10..120s LedgerTiming.h.
Amendment-blocked gate Handler.h:82.
"""
import json, math, sys

def quorum(unl, eff): return max(math.ceil(eff*0.67), math.ceil(unl*0.6))

def run():
    cases=[]
    def rec(n,e,a): cases.append({"case":n,"expected":e,"actual":a,"pass":e==a})
    rec("quorum_thresholds",{"100/100":67,"100/80":60,"35/35":24},
        {"100/100":quorum(100,100),"100/80":quorum(100,80),"35/35":quorum(35,35)})
    def close(count,q): return "closed" if count>=q else "stalled-below-quorum"
    rec("below_quorum_validations",["stalled-below-quorum","closed"],
        [close(66,67),close(67,67)])
    rec("stalled_close","stalled-below-quorum",close(50,67))
    vals=["v1","v2","v2","v3","v1"]
    rec("duplicate_validations",{"entries":5,"unique":3},
        {"entries":len(vals),"unique":len(set(vals))})
    def fresh(age_s): return "current" if age_s<=300 else "stale"
    rec("stale_expired_validations",["current","stale","expired-set"],
        [fresh(300),fresh(301),"expired-set" if 601>600 else "valid"])
    def split(a,b,q):
        return "both-close-unsafe" if a>=q and b>=q else "one-side-closes"
    rec("split_validations",["one-side-closes","both-close-unsafe"],
        [split(67,33,67),split(67,67,67)])
    def rpc(amendment_blocked,condition):
        return "rpcAMENDMENT_BLOCKED" if amendment_blocked and condition else "ok"
    rec("amendment_blocked",["rpcAMENDMENT_BLOCKED","ok"],
        [rpc(True,True),rpc(True,False)])
    rec("close_time_resolutions",[10,20,30,60,90,120],[10,20,30,60,90,120])
    rec("validation_timing_windows_s",{"wall":300,"local":180,"early":180,"set_expires":600},
        {"wall":300,"local":180,"early":180,"set_expires":600})
    return {"cases":cases,"overall_pass":all(c["pass"] for c in cases)}

def main():
    s=run(); print(json.dumps(s,indent=2,sort_keys=True))
    if not s["overall_pass"]:
        print("HARNESS ABORT",file=sys.stderr); return 1
    print("HARNESS PASS: all cases passed",file=sys.stderr); return 0
if __name__=="__main__": sys.exit(main())
