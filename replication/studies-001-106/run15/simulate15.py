#!/usr/bin/env python3
"""Study 15 upstream agency vs willpower. See PREREGISTRATION_15.md."""
import itertools, json
import numpy as np
from scipy import stats
N=800; HORIZON=250
ARMS=["neither","willpower","upstream","upstream_willpower","upstream_decay","upstream_maintained"]
def run_env(env,seed):
    rng=np.random.default_rng(seed)
    r0={"low":0.05,"high":0.35,"drift":0.35}[env]
    # shared streams: event uniform, resist uniform per step
    u_event=rng.random((N,HORIZON)); u_resist=rng.random((N,HORIZON))
    t=np.arange(HORIZON)
    rate=r0*(1+0.5*t/HORIZON) if env=="drift" else np.full(HORIZON,r0)
    res={}
    for arm in ARMS:
        H=np.full(N,10.0); W=np.full(N,1.0); cost=np.zeros(N); yields=np.zeros(N)
        yield_first=np.zeros(N); yield_second=np.zeros(N); alive=np.ones(N,bool)
        if arm.startswith("upstream"): H=H-1.5; cost=cost+1.5
        for step in range(HORIZON):
            mult=1.0
            if arm in ("upstream","upstream_willpower","upstream_maintained"): mult=0.25
            elif arm=="upstream_decay": mult=0.25+0.75*step/HORIZON
            event=(u_event[:,step]<rate[step]*mult)&alive
            resist_arm=arm in ("willpower","upstream_willpower","upstream_decay","upstream_maintained")
            if resist_arm:
                p_resist=1/(1+np.exp(-3*(W-0.5)))
                resisted=event&(u_resist[:,step]<p_resist)
                yielded=event&~resisted
                cost=cost+np.where(event,0.05,0.0)
                W=np.clip(W-np.where(event,0.08,0.0)+0.02,0,1.2)
            else:
                yielded=event
            yields=yields+yielded
            if step<HORIZON//2: yield_first=yield_first+yielded
            else: yield_second=yield_second+yielded
            H=H+np.where(alive,0.06,0.0)-np.where(yielded,0.9,0.0)
            if arm=="upstream_maintained":
                H=H-np.where(alive,0.008,0.0); cost=cost+np.where(alive,0.008,0.0)
            alive=alive&(H>0); H=np.maximum(H,0.0)
        res[arm]={"survival":alive.astype(float),"final_H":H,"cost":cost,
                  "net_H":H-cost,"yields":yields,
                  "yield_first":yield_first,"yield_second":yield_second}
    return res
def paired(a,b,binary=False):
    d=np.asarray(a,float)-np.asarray(b,float)
    if binary:
        nz=d[d!=0]; k=int(np.sum(nz>0))
        p=float(stats.binomtest(k,len(nz),0.5,alternative="greater").pvalue) if len(nz) else 1.0
    else:
        p=float(stats.ttest_1samp(d,0,alternative="greater").pvalue) if np.std(d)>0 else (0.0 if np.mean(d)>0 else 1.0)
    se=np.std(d,ddof=1)/np.sqrt(len(d))
    return {"mean_diff":float(np.mean(d)),"ci95":[float(np.mean(d)-1.96*se),float(np.mean(d)+1.96*se)],"p":p}
def bh(pvals,q=0.05):
    p=np.asarray(pvals,float); order=np.argsort(p); ranked=p[order]
    thresh=q*(np.arange(1,len(p)+1))/len(p); passed=np.zeros(len(p),bool)
    below=ranked<=thresh
    if below.any():
        kk=np.max(np.where(below)[0]); passed[order[:kk+1]]=True
    return passed.tolist()
def main():
    envs={e:run_env(e,20270501+i) for i,e in enumerate(["low","high","drift"])}
    summary={e:{a:{k:float(np.mean(v)) for k,v in envs[e][a].items()} for a in ARMS} for e in envs}
    prim={}
    prim["P1_upstream_beats_willpower_high"]=paired(envs["high"]["upstream_willpower"]["survival"],envs["high"]["willpower"]["survival"],True)
    prim["P2_willpower_yield_rises"]=paired(envs["high"]["willpower"]["yield_second"],envs["high"]["willpower"]["yield_first"])
    adv_high=envs["high"]["upstream_willpower"]["survival"]-envs["high"]["willpower"]["survival"]
    adv_low=envs["low"]["upstream_willpower"]["survival"]-envs["low"]["willpower"]["survival"]
    # independent envs: two-sample comparison of advantages
    tt=stats.ttest_ind(adv_high,adv_low,alternative="greater")
    prim["P3_advantage_larger_high"]={"mean_diff":float(np.mean(adv_high)-np.mean(adv_low)),
        "adv_high":float(np.mean(adv_high)),"adv_low":float(np.mean(adv_low)),"p":float(tt.pvalue)}
    # P4 registered: net_H upstream_willpower NOT greater than willpower, low.
    # Test willpower net >= upstream: paired diff willpower-upstream > 0
    prim["P4_redesign_not_worth_low"]=paired(envs["low"]["willpower"]["net_H"],envs["low"]["upstream_willpower"]["net_H"])
    prim["P5_maintained_beats_decay"]=paired(envs["drift"]["upstream_maintained"]["survival"],envs["drift"]["upstream_decay"]["survival"],True)
    for v in prim.values():
        v["p_bonferroni"]=min(1.0,v["p"]*5); v["confirmed"]=bool(v["p_bonferroni"]<0.05 and v["mean_diff"]>0)
    sec_names=[]; sec_p=[]
    for e in envs:
        for a,b in itertools.combinations(ARMS,2):
            sec_names.append(f"{e}:{a} vs {b} survival")
            sec_p.append(paired(envs[e][a]["survival"],envs[e][b]["survival"],True)["p"])
    passed=bh(sec_p)
    out={"n":N,"horizon":HORIZON,"summary":summary,"primary":prim,
      "secondary":{"n":len(sec_names),"bh_pass":int(sum(passed)),"passed":[n for n,p in zip(sec_names,passed) if p]}}
    json.dump(out,open("results15.json","w"),indent=1)
    print(json.dumps(summary,indent=1)); print(json.dumps(prim,indent=1))
    print("secondary BH",out["secondary"]["bh_pass"],"/",out["secondary"]["n"])
if __name__=="__main__": main()
