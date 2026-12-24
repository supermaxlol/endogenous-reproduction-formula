#!/usr/bin/env python3
"""Study 3 intermediate-budget ablation. See PREREGISTRATION_3.md."""
import itertools, json, math, os
import numpy as np
SEED=20261217; N,T=600,250
CAPS=["skin","memory","spotlight","brake","watcher"]
ENVS=["drift_lying_delay","shock_burst_scarcity","regime_delay_lying","all_hostile","noise_scarcity_drift","delayed_shock_lying"]
DELAY={"drift_lying_delay","regime_delay_lying","all_hostile","delayed_shock_lying"}
INCOME={"shock_burst_scarcity":0.045,"all_hostile":0.0725,"noise_scarcity_drift":0.045}
def streams(env,rng):
    d=rng.normal(0,0.15,(N,T)); b=np.zeros((N,T))
    if env=="drift_lying_delay":
        d=rng.normal(0.2,0.15,(N,T)); b=np.minimum(0.01*np.arange(T),1.0)[None,:]*np.ones((N,1))
    elif env=="shock_burst_scarcity":
        d=d+(rng.random((N,T))<0.02)*rng.choice([-2.,2.],(N,T))+(rng.random((N,T))<0.03)*rng.choice([-2.5,2.5],(N,T))
    elif env=="regime_delay_lying":
        means=np.where((np.arange(T)//50)%2==0,0.5,-0.5); d=rng.normal(0,0.15,(N,T))+means[None,:]
        b=np.where((np.arange(T)//50)%2==0,0.6,-0.6)[None,:]*np.ones((N,1))
    elif env=="all_hostile":
        d=rng.normal(0.15,0.15,(N,T))+(rng.random((N,T))<0.015)*rng.choice([-2.,2.],(N,T))+(rng.random((N,T))<0.02)*rng.choice([-2.5,2.5],(N,T))
        ramp=np.minimum(0.01*np.arange(T),0.8); ramp[150:]=-0.8; b=ramp[None,:]*np.ones((N,1))
    elif env=="noise_scarcity_drift":
        d=rng.normal(0.15,0.35,(N,T)); b=np.minimum(0.01*np.arange(T),0.6)[None,:]*np.ones((N,1))
    elif env=="delayed_shock_lying":
        d=rng.normal(0,0.3,(N,T))+(rng.random((N,T))<0.02)*rng.choice([-2.,2.],(N,T)); b[:,50:]=1.2
    return d,b,rng.normal(0,1,(N,T)),rng.uniform(-1,1,N)
def run_cell(strength,cost,env,data,mode="switchable",single_memory=False):
    d,b,noise,x0=data; x=x0.copy(); reserve=np.full(N,8.5+(5.0-cost)); alive=np.ones(N,bool)
    fast=np.zeros(N); slow=np.zeros(N); bias_hat=np.zeros(N); act={c:np.ones(N) for c in CAPS}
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
        control=(1.25-0.7*eff["brake"])*obs+0.7*eff["memory"]*pred
        if env in DELAY: applied=queue.pop(0); queue.append(control)
        else: applied=control
        x_new=0.92*x+dt/(1+0.8*eff["skin"])-applied
        fast=0.6*fast+0.4*dt; slow=0.95*slow+0.05*dt; bias_hat=0.9*bias_hat+0.1*bt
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
    for e in ["shock_burst_scarcity","all_hostile"]:
        out["contrasts"][f"switchable_minus_fixed_survival_{e}"]=ci(results[("switchable",full,e)]["survival"],results[("fixed",full,e)]["survival"])
        out["contrasts"][f"fixed_minus_switchable_upkeep_{e}"]=ci(results[("fixed",full,e)]["upkeep"],results[("switchable",full,e)]["upkeep"])
    cm={cfg:float(np.mean([np.mean(results[("switchable",cfg,e)]["survival"]) for e in ENVS])) for cfg in configs}
    out["contrasts"]["best_cells"]=sorted([["".join(map(str,k)),v] for k,v in cm.items()],key=lambda z:-z[1])[:5]
    for i,c in enumerate(CAPS):
        out["contrasts"][f"main_effect_{c}"]=float(np.mean([v for k,v in cm.items() if k[i]==1])-np.mean([v for k,v in cm.items() if k[i]==0]))
    mw=lambda m,w:np.mean([v for k,v in cm.items() if k[1]==m and k[4]==w])
    out["contrasts"]["interaction_memory_watcher"]=float((mw(1,1)-mw(1,0))-(mw(0,1)-mw(0,0)))
    with open(os.path.join(os.path.dirname(__file__),"results3.json"),"w") as f: json.dump(out,f,indent=1)
    print(json.dumps(out["contrasts"],indent=1))
if __name__=="__main__": main()
