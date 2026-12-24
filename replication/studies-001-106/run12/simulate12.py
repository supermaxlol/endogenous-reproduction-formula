#!/usr/bin/env python3
"""Study 12 gradient complexity sweep. See PREREGISTRATION_12.md."""
import itertools, json, math
import numpy as np
from scipy import stats
SEED=20270801; N,T=800,250
CAPS=["skin","memory","spotlight","brake","watcher"]
COMPLEX=[0,0.5,1.0,1.5,2.0,2.5,3.0]
def streams(c,rng):
    sd=0.10+0.10*c
    d=rng.normal(0,sd,(N,T))+(rng.random((N,T))<0.004*c)*rng.choice([-2.0,2.0],(N,T))
    # bias flips: block sign flips, magnitude grows with c
    block=max(5,int(60-12*c)) if c>0 else T
    signs=np.where((np.arange(T)//block)%2==0,1.0,-1.0)
    b=(0.15*c)*signs[None,:]*np.ones((N,1))
    d=d+0.05*c*signs[None,:]
    return d,b,rng.normal(0,1,(N,T)),rng.uniform(-1,1,N)
def run_cell(strength,cost,c,data,single_memory=False):
    d,b,noise,x0=data; x=x0.copy(); reserve=np.full(N,8.5+(5.0-cost)); alive=np.ones(N,bool)
    fast=np.zeros(N); slow=np.zeros(N); bias_hat=np.zeros(N); err_ema=np.full(N,0.1)
    act={k:np.ones(N) for k in CAPS}; upkeep=np.zeros(N); regret=np.zeros(N); steps=np.zeros(N)
    queue=[np.zeros(N),np.zeros(N)]; delay=c>=1.5
    income=max(0.02,0.11-0.02*c)
    for t in range(T):
        dt,bt=d[:,t],b[:,t]
        demand=(np.abs(dt)>0.3)|(np.abs(x)>0.5)|(np.abs(bt)>0.1); up=np.zeros(N)
        for k in CAPS:
            if strength[k]<=0: act[k]=np.zeros(N); continue
            new=act[k]+0.3*(demand.astype(float)-act[k])
            up+=0.025*new+0.005*np.abs(new-act[k]); act[k]=new
        upkeep+=alive*up; eff={k:strength[k]*(0.25+0.75*act[k]) for k in CAPS}
        obs=x+(bt-eff["watcher"]*bias_hat)+(0.4/(1+3*eff["spotlight"]))*noise[:,t]
        pred=fast if single_memory else 0.6*fast+0.4*slow
        trust=1.0/(1.0+err_ema/0.45**2)
        control=(1.25-0.7*eff["brake"])*obs+eff["memory"]*trust*0.7/(1+0.8*eff["skin"])*pred
        if delay: applied=queue.pop(0); queue.append(control)
        else: applied=control
        x_new=0.92*x+dt/(1+0.8*eff["skin"])-applied
        err=dt-pred; err_ema=0.9*err_ema+0.1*err**2
        fast=0.6*fast+0.4*dt; slow=0.93*slow+0.07*dt; bias_hat=0.9*bias_hat+0.1*bt
        reserve=reserve+income-0.0125*x_new**2-up; x=np.where(alive,x_new,x)
        regret+=alive*x**2; steps+=alive; alive=alive&(np.abs(x)<=2.875)&(reserve>0)
    return {"survival":alive.astype(float),"regret":regret/np.maximum(steps,1),"upkeep":upkeep}
def slope_test(per_seed_by_c):
    # per_seed_by_c: list over c of arrays (paired). Slope per seed via OLS on c.
    Y=np.stack(per_seed_by_c,axis=1); cc=np.array(COMPLEX,float)
    w=(cc-cc.mean())/np.sum((cc-cc.mean())**2)
    slopes=Y@w; m=float(np.mean(slopes)); se=np.std(slopes,ddof=1)/math.sqrt(N)
    t,p=stats.ttest_1samp(slopes,0) if np.std(slopes)>0 else (0.0,1.0)
    return {"slope":m,"ci95":[m-1.96*se,m+1.96*se],"p":float(p)}
def paired(a,b):
    d=a-b; se=np.std(d,ddof=1)/math.sqrt(len(d)); m=float(np.mean(d))
    t,p=stats.ttest_rel(a,b) if np.std(d)>0 else (0.0,1.0)
    return {"diff":m,"ci95":[m-1.96*se,m+1.96*se],"p":float(p)}
def bh(pvals,q=0.05):
    p=np.asarray(pvals); order=np.argsort(p); ranked=p[order]
    thresh=q*(np.arange(1,len(p)+1))/len(p); passed=np.zeros(len(p),bool)
    below=ranked<=thresh
    if below.any():
        k=np.max(np.where(below)[0]); passed[order[:k+1]]=True
    return passed.tolist()
def main():
    master=np.random.default_rng(SEED)
    archs={
      "full":({k:1.0 for k in CAPS},5.0),
      "sparse":({"skin":1,"memory":0,"spotlight":1,"brake":1,"watcher":0},3.0),
      "merged":({"skin":1,"memory":0.8,"spotlight":1,"brake":1,"watcher":0.8},5.0),
      "generalist":({k:0.55 for k in CAPS},5.0),
      "resource_only":({k:0.0 for k in CAPS},0.0),
    }
    for k in CAPS:
        s={j:(0.0 if j==k else 1.0) for j in CAPS}; archs[f"no_{k}"]=(s,4.0)
    res={}
    for c in COMPLEX:
        data=streams(c,np.random.default_rng(master.integers(1<<31)))
        for name,(s,cost) in archs.items(): res[(name,c)]=run_cell(s,cost,c,data)
    out={"seed":SEED,"n":N,"horizon":T,"complexity":COMPLEX,"cells":{},"primary":{},"secondary":{}}
    for name in archs:
        out["cells"][name]={str(c):{k:float(np.mean(v)) for k,v in res[(name,c)].items()} for c in COMPLEX}
    S=lambda name,c:res[(name,c)]["survival"]
    prim={
      "P1_full_survival_declines":slope_test([-S("full",c) for c in COMPLEX]),
      "P2_full_minus_sparse_slope":slope_test([S("full",c)-S("sparse",c) for c in COMPLEX]),
      "P3_full_minus_merged_slope":slope_test([S("full",c)-S("merged",c) for c in COMPLEX]),
      "P4_brake_loo_slope":slope_test([S("full",c)-S("no_brake",c) for c in COMPLEX]),
    }
    # rename slope key for P1 interpretation in report (negated survival)
    p5=paired(S("full",3.0),S("sparse",3.0)); p5={"slope":p5["diff"],"ci95":p5["ci95"],"p":p5["p"]}
    prim["P5_full_gt_sparse_c3"]=p5
    for k,v in prim.items():
        v["p_bonferroni"]=min(1.0,v["p"]*5); v["confirmed"]=bool(v["slope"]>0 and v["p_bonferroni"]<0.05)
    out["primary"]=prim
    sec={}
    for k in CAPS:
        if k!="brake": sec[f"{k}_loo_slope"]=slope_test([S("full",c)-S(f"no_{k}",c) for c in COMPLEX])
    for c in COMPLEX:
        for name in archs:
            if name!="full": sec[f"full_vs_{name}:c{c}"]=paired(S("full",c),S(name,c))
    keys=list(sec); passed=bh([sec[k]["p"] for k in keys])
    for k,ps in zip(keys,passed): sec[k]["bh_pass"]=bool(ps)
    out["secondary"]=sec; out["secondary_pass"]=int(sum(passed)); out["secondary_total"]=len(keys)
    with open("results12.json","w") as f: json.dump(out,f,indent=1)
    print(json.dumps({"cells":{n:{c:round(out["cells"][n][c]["survival"],3) for c in out["cells"][n]} for n in archs},
                      "primary":prim},indent=1))
    print("secondary BH pass",out["secondary_pass"],"/",out["secondary_total"])
if __name__=="__main__": main()
