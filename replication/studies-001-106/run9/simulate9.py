#!/usr/bin/env python3
"""Study 9 institutional analogue ablation. See PREREGISTRATION_9.md."""
import itertools, json, math, os
from scipy import stats
import numpy as np
SEED=20270501; N,T=800,250
CAPS=["skin","memory","spotlight","brake","watcher"]
ENVS=["demand_shock","credit_freeze_scarcity","regulatory_drift","delayed_policy","misreporting","regime_switch_hostile"]
DELAY={"delayed_policy","misreporting","regime_switch_hostile"}
INCOME={"credit_freeze_scarcity":0.05,"regime_switch_hostile":0.065}
def streams(env,rng):
    d=rng.normal(0,0.15,(N,T)); b=np.zeros((N,T))
    if env=="demand_shock":
        d=rng.normal(0.12,0.18,(N,T))+(rng.random((N,T))<0.01)*rng.choice([-2.2,2.2],(N,T))
        ramp=np.minimum(0.008*np.arange(T),0.9); ramp[180:]=-0.7; b=ramp[None,:]*np.ones((N,1))
    elif env=="credit_freeze_scarcity":
        d=rng.normal(0,0.3,(N,T))+(rng.random((N,T))<0.025)*rng.choice([-1.8,1.8],(N,T))
    elif env=="regulatory_drift":
        means=np.where((np.arange(T)//40)%2==0,0.4,-0.4); d=rng.normal(0,0.22,(N,T))+means[None,:]
        b=np.where((np.arange(T)//40)%2==0,0.5,-0.5)[None,:]*np.ones((N,1))
    elif env=="delayed_policy":
        d=rng.normal(0.18,0.2,(N,T))+(rng.random((N,T))<0.015)*rng.choice([-2.,2.],(N,T))
        b=np.minimum(0.006*np.arange(T),0.5)[None,:]*np.ones((N,1))
    elif env=="misreporting":
        d=rng.normal(0,0.25,(N,T))+(rng.random((N,T))<0.018)*rng.choice([-2.,2.],(N,T)); b[:,70:]=-1.0
    elif env=="regime_switch_hostile":
        d=rng.normal(0.1,0.2,(N,T))+(rng.random((N,T))<0.012)*rng.choice([-2.3,2.3],(N,T))+(rng.random((N,T))<0.018)*rng.choice([-2.6,2.6],(N,T))
        ramp=np.minimum(0.009*np.arange(T),0.7); ramp[120:]=-0.7; b=ramp[None,:]*np.ones((N,1))
    return d,b,rng.normal(0,1,(N,T)),rng.uniform(-1,1,N)
def run_cell(strength,cost,env,data,mode="switchable",single_memory=False):
    d,b,noise,x0=data; x=x0.copy(); reserve=np.full(N,8.5+(5.0-cost)); alive=np.ones(N,bool)
    fast=np.zeros(N); slow=np.zeros(N); bias_hat=np.zeros(N); err_ema=np.full(N,0.1); act={c:np.ones(N) for c in CAPS}
    upkeep=np.zeros(N); regret=np.zeros(N); steps=np.zeros(N); queue=[np.zeros(N),np.zeros(N)]
    income=INCOME.get(env,0.10)
    for t in range(T):
        dt,bt=d[:,t],b[:,t]
        demand=(np.abs(dt)>0.3)|(np.abs(x)>0.5)|(np.abs(bt)>0.1); up=np.zeros(N)
        for c in CAPS:
            if strength[c]<=0: act[c]=np.zeros(N); continue
            target=np.ones(N) if mode=="fixed" else demand.astype(float)
            new=act[c]+0.3*(target-act[c]); up+=0.025*new+0.005*np.abs(new-act[c]); act[c]=new
        upkeep+=alive*up; eff={c:strength[c]*(0.25+0.75*act[c]) for c in CAPS}
        obs=x+(bt-eff["watcher"]*bias_hat)+(0.4/(1+3*eff["spotlight"]))*noise[:,t]
        pred=fast if single_memory else 0.6*fast+0.4*slow
        trust=1.0/(1.0+err_ema/0.45**2)
        control=(1.25-0.7*eff["brake"])*obs+eff["memory"]*trust*0.7/(1+0.8*eff["skin"])*pred
        if env in DELAY: applied=queue.pop(0); queue.append(control)
        else: applied=control
        x_new=0.92*x+dt/(1+0.8*eff["skin"])-applied
        err=dt-pred; err_ema=0.9*err_ema+0.1*err**2
        fast=0.6*fast+0.4*dt; slow=0.93*slow+0.07*dt; bias_hat=0.9*bias_hat+0.1*bt
        reserve=reserve+income-0.0125*x_new**2-up; x=np.where(alive,x_new,x)
        regret+=alive*x**2; steps+=alive; alive=alive&(np.abs(x)<=2.875)&(reserve>0)
    return {"survival":alive.astype(float),"regret":regret/np.maximum(steps,1),"upkeep":upkeep,"final_reserve":reserve}
def summ(r): return {k:float(np.mean(v)) for k,v in r.items()}
def ci(a,b):
    diff=a-b; se=np.std(diff,ddof=1)/math.sqrt(len(diff)); m=float(np.mean(diff)); return [m,m-1.96*se,m+1.96*se]
def main():
    master=np.random.default_rng(SEED); data={e:streams(e,np.random.default_rng(master.integers(1<<31))) for e in ENVS}
    configs=list(itertools.product([0,1],repeat=5)); results={}
    for mode in ["switchable","fixed"]:
        for cfg in configs:
            s={c:float(v) for c,v in zip(CAPS,cfg)}
            for e in ENVS: results[(mode,cfg,e)]=run_cell(s,sum(cfg),e,data[e],mode)
    alts={"generalist":({c:0.55 for c in CAPS},5.,False),
      "merged_memory_watcher":({"skin":1,"memory":0.8,"spotlight":1,"brake":1,"watcher":0.8},5.,False),
      "single_memory":({c:1. for c in CAPS},5.,True),
      "distributed_monitor":({"skin":1,"memory":1,"spotlight":1,"brake":1,"watcher":0.7},5.,False),
      "robust_no_watcher":({"skin":1,"memory":1,"spotlight":1,"brake":1,"watcher":0},4.,False),
      "resource_only":({c:0. for c in CAPS},0.,False)}
    ar={(n,e):run_cell(s,c,e,data[e],"switchable",sm) for n,(s,c,sm) in alts.items() for e in ENVS}
    full=(1,1,1,1,1); comp=lambda store,kf:np.mean([store[kf(e)]["survival"] for e in ENVS],axis=0)
    out={"seed":SEED,"n":N,"horizon":T,"cells":{},"alts":{},"contrasts":{}}
    for mode in ["switchable","fixed"]:
        for cfg in configs: out["cells"][f"{mode}:{''.join(map(str,cfg))}"]={e:summ(results[(mode,cfg,e)]) for e in ENVS}
    for n in alts: out["alts"][n]={e:summ(ar[(n,e)]) for e in ENVS}
    fh=comp(results,lambda e:("switchable",full,e)); out["contrasts"]["full_composite_survival"]=float(np.mean(fh))
    out["contrasts"]["full_by_env"]={e:float(np.mean(results[("switchable",full,e)]["survival"])) for e in ENVS}
    out["contrasts"]["full_regret_by_env"]={e:float(np.mean(results[("switchable",full,e)]["regret"])) for e in ENVS}
    for i,c in enumerate(CAPS):
        loo=tuple(0 if j==i else 1 for j in range(5))
        out["contrasts"][f"full_minus_no_{c}_composite"]=ci(fh,comp(results,lambda e,loo=loo:("switchable",loo,e)))
        for e in ENVS: out["contrasts"][f"full_minus_no_{c}_{e}"]=ci(results[("switchable",full,e)]["survival"],results[("switchable",loo,e)]["survival"])
        out["contrasts"][f"regret_no_{c}_minus_full_composite"]=float(np.mean([np.mean(results[("switchable",loo,e)]["regret"])-np.mean(results[("switchable",full,e)]["regret"]) for e in ENVS]))
    for n in alts: out["contrasts"][f"full_minus_alt_{n}_composite"]=ci(fh,comp(ar,lambda e,n=n:(n,e)))
    for e in ["credit_freeze_scarcity","regime_switch_hostile"]:
        out["contrasts"][f"switchable_minus_fixed_survival_{e}"]=ci(results[("switchable",full,e)]["survival"],results[("fixed",full,e)]["survival"])
        out["contrasts"][f"fixed_minus_switchable_upkeep_{e}"]=ci(results[("fixed",full,e)]["upkeep"],results[("switchable",full,e)]["upkeep"])
    cm={cfg:float(np.mean([np.mean(results[("switchable",cfg,e)]["survival"]) for e in ENVS])) for cfg in configs}
    out["contrasts"]["best_cells"]=sorted([["".join(map(str,k)),v] for k,v in cm.items()],key=lambda z:-z[1])[:5]
    for i,c in enumerate(CAPS):
        out["contrasts"][f"main_effect_{c}"]=float(np.mean([v for k,v in cm.items() if k[i]==1])-np.mean([v for k,v in cm.items() if k[i]==0]))
    mw=lambda m,w:np.mean([v for k,v in cm.items() if k[1]==m and k[4]==w])
    out["contrasts"]["interaction_memory_watcher"]=float((mw(1,1)-mw(1,0))-(mw(0,1)-mw(0,0)))

    # Study 4 confirmatory analysis
    def p_one(diff, direction, margin=0.0):
        # H1: mean(diff) > margin if direction=+1; mean(diff) < margin if -1
        x=np.asarray(diff,float)-margin
        if np.std(x,ddof=1)==0:
            return 0.0 if (np.mean(x)>0)==(direction>0) and np.mean(x)!=0 else 1.0
        tt=stats.ttest_1samp(x,0.0)
        return float(tt.pvalue/2 if (tt.statistic>0)==(direction>0) else 1-tt.pvalue/2)
    def ci99(a,b):
        diff=a-b; se=np.std(diff,ddof=1)/math.sqrt(len(diff)); m=float(np.mean(diff)); z=2.576
        return [m,m-z*se,m+z*se]
    loo_arr={c:comp(results,lambda e,loo=tuple(0 if j==i else 1 for j in range(5)):("switchable",loo,e)) for i,c in enumerate(CAPS)}
    merged=comp(ar,lambda e:("merged_memory_watcher",e))
    prim={}
    prim["P1_brake"]={"effect_ci99":ci99(fh,loo_arr["brake"]),"p_raw":p_one(fh-loo_arr["brake"],+1)}
    prim["P2_skin"]={"effect_ci99":ci99(fh,loo_arr["skin"]),"p_raw":p_one(fh-loo_arr["skin"],+1)}
    prim["P3_watcher_misreporting"]={"effect_ci99":ci99(results[("switchable",full,"misreporting")]["survival"],results[("switchable",(1,1,1,1,0),"misreporting")]["survival"]),"p_raw":p_one(results[("switchable",full,"misreporting")]["survival"]-results[("switchable",(1,1,1,1,0),"misreporting")]["survival"],+1)}
    prim["P4_merged_noninferior"]={"effect_ci99":ci99(merged,fh),"p_raw":p_one(merged-fh,+1,margin=-0.01)}
    inter=["credit_freeze_scarcity","regime_switch_hostile"]
    sw_surv=np.mean([results[("switchable",full,e)]["survival"] for e in inter],axis=0)
    fx_surv=np.mean([results[("fixed",full,e)]["survival"] for e in inter],axis=0)
    sw_up=np.mean([results[("switchable",full,e)]["upkeep"] for e in inter],axis=0)
    fx_up=np.mean([results[("fixed",full,e)]["upkeep"] for e in inter],axis=0)
    p5a=p_one(fx_up-sw_up,+1); p5b=p_one(sw_surv-fx_surv,+1,margin=-0.01)
    prim["P5_switchable"]={"upkeep_saved_ci99":ci99(fx_up,sw_up),"survival_diff_ci99":ci99(sw_surv,fx_surv),
        "p_upkeep":p5a,"p_survival_noninferior":p5b,"p_raw":max(p5a,p5b)}
    for k,v in prim.items():
        v["p_bonferroni"]=min(1.0,5*v["p_raw"]); v["confirmed"]=bool(v["p_bonferroni"]<0.05)
    out["primary"]=prim
    # secondary exploratory family with BH FDR
    sec={}
    for c in ["spotlight","watcher"]:
        sec[f"loo_{c}"]=p_one(fh-loo_arr[c],+1)
    for n in alts:
        if n!="merged_memory_watcher":
            sec[f"full_vs_{n}"]=p_one(fh-comp(ar,lambda e,n=n:(n,e)),+1)
    for i,c in enumerate(CAPS):
        for e in ENVS:
            loo=tuple(0 if j==i else 1 for j in range(5))
            sec[f"loo_{c}_{e}"]=float(stats.ttest_rel(results[("switchable",full,e)]["survival"],results[("switchable",loo,e)]["survival"]).pvalue) if np.std(results[("switchable",full,e)]["survival"]-results[("switchable",loo,e)]["survival"],ddof=1)>0 else 1.0
    items=sorted(sec.items(),key=lambda kv:kv[1]); m=len(items); bh={}
    prev=1.0
    for rank in range(m,0,-1):
        k,pv=items[rank-1]; q=min(prev,pv*m/rank); prev=q; bh[k]={"p_raw":pv,"q_bh":min(1.0,q),"fdr_05":bool(q<0.05)}
    out["secondary_bh"]=bh
    with open(os.path.join(os.path.dirname(__file__),"results9.json"),"w") as f: json.dump(out,f,indent=1)
    print(json.dumps({"contrasts":out["contrasts"],"primary":out["primary"],"secondary_fdr_hits":{k:v for k,v in out["secondary_bh"].items() if v["fdr_05"]}},indent=1))
if __name__=="__main__": main()
