#!/usr/bin/env python3
"""Study 7 regime-identity memory test. See PREREGISTRATION_7.md."""
import itertools, json, math, os
from scipy import stats
import numpy as np
SEED=20270401; N,T=800,250
CAPS=["skin","memory","spotlight","brake","watcher"]
DWELLS=[2,5,10,20,40,80,160,100000]
def streams(L,rng):
    # regime mean +/-0.45, dwell L with per-seed phase jitter
    sign=rng.choice([-1.,1.],N)
    phase=rng.integers(0,max(L,1),N) if L<T else np.zeros(N,int)
    t=np.arange(T)[None,:]
    flips=((t+phase[:,None])//L)%2 if L<T else np.zeros((N,T),int)
    mu=0.45*sign[:,None]*(1-2*flips)
    d=mu+rng.normal(0,0.25,(N,T))+(rng.random((N,T))<0.01)*rng.choice([-2.,2.],(N,T))
    b=np.zeros((N,T))
    return d,b,rng.normal(0,1,(N,T)),rng.uniform(-1,1,N)
def run_cell(strength,cost,data,mode="switchable",single_memory=False,memory_mode="regime"):
    d,b,noise,x0=data; x=x0.copy(); reserve=np.full(N,8.5+(5.0-cost)); alive=np.ones(N,bool)
    fast=np.zeros(N); slow=np.zeros(N); bias_hat=np.zeros(N); err_ema=np.full(N,0.1); belief=np.zeros(N); act={c:np.ones(N) for c in CAPS}
    upkeep=np.zeros(N); regret=np.zeros(N); steps=np.zeros(N); queue=[np.zeros(N),np.zeros(N)]
    income=0.10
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
        if memory_mode=="old":
            mem_term=0.7*eff["memory"]*pred
        elif memory_mode=="new":
            trust=1.0/(1.0+err_ema/0.45**2)
            mem_term=eff["memory"]*trust*0.7/(1+0.8*eff["skin"])*pred
        else:
            mem_term=eff["memory"]*0.7/(1+0.8*eff["skin"])*0.45*np.tanh(belief/2)
        control=(1.25-0.7*eff["brake"])*obs+mem_term
        applied=queue.pop(0); queue.append(control)  # 2-step delay, all timescales
        x_new=0.92*x+dt/(1+0.8*eff["skin"])-applied
        err=dt-pred; err_ema=0.9*err_ema+0.1*err**2
        fast=0.6*fast+0.4*dt
        slow=(0.95*slow+0.05*dt) if memory_mode=="old" else (0.93*slow+0.07*dt)
        belief=np.clip((0.90 if single_memory else 0.97)*belief+3.6*dt,-6,6)
        bias_hat=0.9*bias_hat+0.1*bt
        reserve=reserve+income-0.0125*x_new**2-up; x=np.where(alive,x_new,x)
        regret+=alive*x**2; steps+=alive; alive=alive&(np.abs(x)<=2.875)&(reserve>0)
    return {"survival":alive.astype(float),"regret":regret/np.maximum(steps,1),"upkeep":upkeep,"final_reserve":reserve}
def summ(r): return {k:float(np.mean(v)) for k,v in r.items()}
def p_one(diff,direction,margin=0.0):
    x=np.asarray(diff,float)-margin
    if np.std(x,ddof=1)==0:
        return 0.0 if (np.mean(x)>0)==(direction>0) and np.mean(x)!=0 else 1.0
    tt=stats.ttest_1samp(x,0.0)
    return float(tt.pvalue/2 if (tt.statistic>0)==(direction>0) else 1-tt.pvalue/2)
def ci_z(diff,z=2.498):  # 98.75% for Bonferroni family of 4
    diff=np.asarray(diff,float); se=np.std(diff,ddof=1)/math.sqrt(len(diff)); m=float(np.mean(diff))
    return [m,m-z*se,m+z*se]
def main():
    master=np.random.default_rng(SEED)
    data={L:streams(L,np.random.default_rng(master.integers(1<<31))) for L in DWELLS}
    configs=list(itertools.product([0,1],repeat=5)); results={}
    for mode in ["switchable","fixed"]:
        for cfg in configs:
            s={c:float(v) for c,v in zip(CAPS,cfg)}
            for L in DWELLS: results[(mode,cfg,L)]=run_cell(s,sum(cfg),data[L],mode)
    alts={"generalist":({c:0.55 for c in CAPS},5.,False),
      "merged_memory_watcher":({"skin":1,"memory":0.8,"spotlight":1,"brake":1,"watcher":0.8},5.,False),
      "single_memory":({c:1. for c in CAPS},5.,True),
      "distributed_monitor":({"skin":1,"memory":1,"spotlight":1,"brake":1,"watcher":0.7},5.,False),
      "robust_no_watcher":({"skin":1,"memory":1,"spotlight":1,"brake":1,"watcher":0},4.,False),
      "resource_only":({c:0. for c in CAPS},0.,False),
      "old_memory_full":({c:1. for c in CAPS},5.,False),
      "redesigned_memory_full":({c:1. for c in CAPS},5.,False)}
    ar={(n,L):run_cell(s,c,data[L],"switchable",sm,"old" if n=="old_memory_full" else ("new" if n=="redesigned_memory_full" else "regime")) for n,(s,c,sm) in alts.items() for L in DWELLS}
    full=(1,1,1,1,1); nomem=(1,0,1,1,1)
    out={"seed":SEED,"n":N,"horizon":T,"dwells":DWELLS,"cells":{},"alts":{},"contrasts":{}}
    for mode in ["switchable","fixed"]:
        for cfg in configs:
            out["cells"][f"{mode}:{''.join(map(str,cfg))}"]={str(L):summ(results[(mode,cfg,L)]) for L in DWELLS}
    for n in alts: out["alts"][n]={str(L):summ(ar[(n,L)]) for L in DWELLS}
    # Memory LOO by timescale (paired per seed)
    E={L:results[("switchable",full,L)]["survival"]-results[("switchable",nomem,L)]["survival"] for L in DWELLS}
    out["contrasts"]["full_survival_by_dwell"]={str(L):float(np.mean(results[("switchable",full,L)]["survival"])) for L in DWELLS}
    out["contrasts"]["nomem_survival_by_dwell"]={str(L):float(np.mean(results[("switchable",nomem,L)]["survival"])) for L in DWELLS}
    out["contrasts"]["memory_loo_by_dwell"]={str(L):ci_z(E[L],1.96) for L in DWELLS}
    out["contrasts"]["memory_regret_loo_by_dwell"]={str(L):float(np.mean(results[("switchable",nomem,L)]["regret"]-results[("switchable",full,L)]["regret"])) for L in DWELLS}
    # Primary family
    logL=np.array([math.log2(min(L,500)) for L in DWELLS])
    # per-seed slope: regress paired diffs (8 obs per seed) on centred log dwell
    X=np.stack([E[L] for L in DWELLS],axis=1)  # N x 8
    xc=logL-logL.mean(); slopes=(X@xc)/float(xc@xc)
    slow=np.mean([E[160],E[100000]],axis=0); fast=np.mean([E[2],E[5]],axis=0)
    Eold={L:ar[("old_memory_full",L)]["survival"]-results[("switchable",nomem,L)]["survival"] for L in DWELLS}
    out["contrasts"]["old_full_survival_by_dwell"]={str(L):float(np.mean(ar[("old_memory_full",L)]["survival"])) for L in DWELLS}
    out["contrasts"]["memory_loo_old_by_dwell"]={str(L):ci_z(Eold[L],1.96) for L in DWELLS}
    pooled_new=np.mean([results[("switchable",full,L)]["survival"] for L in DWELLS],axis=0)
    pooled_old=np.mean([ar[("old_memory_full",L)]["survival"] for L in DWELLS],axis=0)
    pooled_red=np.mean([ar[("redesigned_memory_full",L)]["survival"] for L in DWELLS],axis=0)
    Ered={L:ar[("redesigned_memory_full",L)]["survival"]-results[("switchable",nomem,L)]["survival"] for L in DWELLS}
    out["contrasts"]["redesigned_full_survival_by_dwell"]={str(L):float(np.mean(ar[("redesigned_memory_full",L)]["survival"])) for L in DWELLS}
    out["contrasts"]["memory_loo_redesigned_by_dwell"]={str(L):ci_z(Ered[L],1.96) for L in DWELLS}
    prim={
      "P1_slow_regime_identity_pays":{"effect_ci":ci_z(slow),"p_raw":p_one(slow,+1)},
      "P2_regime_identity_beats_redesigned_pooled":{"effect_ci":ci_z(pooled_new-pooled_red),"p_raw":p_one(pooled_new-pooled_red,+1)},
      "P3_trend_slope_per_doubling":{"effect_ci":ci_z(slopes),"p_raw":p_one(slopes,+1)},
      "P4_fast_harm_reduced":{"effect_ci":ci_z(fast-np.mean([Eold[2],Eold[5]],axis=0)),"p_raw":p_one(fast-np.mean([Eold[2],Eold[5]],axis=0),+1)},
    }
    for v in prim.values():
        v["p_bonferroni"]=min(1.0,4*v["p_raw"]); v["confirmed"]=bool(v["p_bonferroni"]<0.05)
    out["primary"]=prim
    # crossover dwell: first L where E(L)>0 (descriptive)
    out["contrasts"]["crossover_dwell"]=next((L for L in DWELLS if np.mean(E[L])>0),None)
    # Secondary BH family
    sec={}
    for L in DWELLS: sec[f"memory_loo_dwell_{L}"]=float(stats.ttest_rel(results[("switchable",full,L)]["survival"],results[("switchable",nomem,L)]["survival"]).pvalue) if np.std(E[L],ddof=1)>0 else 1.0
    for L in DWELLS: sec[f"memory_loo_redesigned_dwell_{L}"]=float(stats.ttest_rel(ar[("redesigned_memory_full",L)]["survival"],results[("switchable",nomem,L)]["survival"]).pvalue) if np.std(Ered[L],ddof=1)>0 else 1.0
    for L in DWELLS: sec[f"memory_loo_old_dwell_{L}"]=float(stats.ttest_rel(ar[("old_memory_full",L)]["survival"],results[("switchable",nomem,L)]["survival"]).pvalue) if np.std(Eold[L],ddof=1)>0 else 1.0
    pooled_full=np.mean([results[("switchable",full,L)]["survival"] for L in DWELLS],axis=0)
    for i,c in enumerate(CAPS):
        if c=="memory": continue
        loo=tuple(0 if j==i else 1 for j in range(5))
        pooled_loo=np.mean([results[("switchable",loo,L)]["survival"] for L in DWELLS],axis=0)
        sec[f"loo_{c}_pooled"]=p_one(pooled_full-pooled_loo,+1)
        out["contrasts"][f"loo_{c}_pooled_effect"]=ci_z(pooled_full-pooled_loo,1.96)
    for n in alts:
        pooled_alt=np.mean([ar[(n,L)]["survival"] for L in DWELLS],axis=0)
        sec[f"full_vs_{n}_pooled"]=float(stats.ttest_rel(pooled_full,pooled_alt).pvalue) if np.std(pooled_full-pooled_alt,ddof=1)>0 else 1.0
        out["contrasts"][f"full_minus_alt_{n}_pooled"]=ci_z(pooled_full-pooled_alt,1.96)
    for L in DWELLS:
        rd=results[("switchable",nomem,L)]["regret"]-results[("switchable",full,L)]["regret"]
        sec[f"memory_regret_dwell_{L}"]=float(stats.ttest_1samp(rd,0).pvalue) if np.std(rd,ddof=1)>0 else 1.0
    items=sorted(sec.items(),key=lambda kv:kv[1]); m=len(items); bh={}; prev=1.0
    for rank in range(m,0,-1):
        k,pv=items[rank-1]; q=min(prev,pv*m/rank); prev=q
        bh[k]={"p_raw":pv,"q_bh":min(1.0,q),"fdr_05":bool(q<0.05)}
    out["secondary_bh"]=bh
    cm={cfg:float(np.mean([np.mean(results[("switchable",cfg,L)]["survival"]) for L in DWELLS])) for cfg in configs}
    out["contrasts"]["best_cells_pooled"]=sorted([["".join(map(str,k)),v] for k,v in cm.items()],key=lambda z:-z[1])[:5]
    for i,c in enumerate(CAPS):
        out["contrasts"][f"main_effect_{c}_pooled"]=float(np.mean([v for k,v in cm.items() if k[i]==1])-np.mean([v for k,v in cm.items() if k[i]==0]))
    # best cell by dwell
    out["contrasts"]["best_cell_by_dwell"]={}
    for L in DWELLS:
        cml={cfg:float(np.mean(results[("switchable",cfg,L)]["survival"])) for cfg in configs}
        bk=max(cml,key=cml.get); out["contrasts"]["best_cell_by_dwell"][str(L)]=["".join(map(str,bk)),cml[bk]]
    with open(os.path.join(os.path.dirname(__file__),"results7.json"),"w") as f: json.dump(out,f,indent=1)
    print(json.dumps({"contrasts":out["contrasts"],"primary":out["primary"],
      "secondary_fdr_hits":{k:v for k,v in bh.items() if v["fdr_05"]}},indent=1))
if __name__=="__main__": main()
