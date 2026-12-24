#!/usr/bin/env python3
"""Study 11 emergence multi-level. See PREREGISTRATION_11.md."""
import json, math
import numpy as np
from scipy import stats
SEED=20270701; N,M,T=600,64,200
def streams(env,rng):
    speed=0.02 if env=="benign" else 0.07
    shockp=0.002 if env=="benign" else 0.02
    level=np.cumsum(rng.normal(0,speed,(N,T)),axis=1)
    shocks=(rng.random((N,T))<shockp)*rng.choice([-1.5,1.5],(N,T))
    level=level+np.cumsum(shocks,axis=1)
    phase=rng.uniform(0,2*np.pi,N)
    spatial=np.sin(2*np.pi*np.arange(M)/M)[None,None,:]  # shared by neighbours
    amp=0.8
    theta=level[:,:,None]+amp*spatial*np.cos(phase)[:,None,None]
    noise=rng.normal(0,1,(N,T,M))
    x0=rng.normal(0,0.5,(N,M))
    perm=rng.permutation(M)
    return theta,noise,x0,perm
def run(arch,env,data):
    theta,noise,x0,perm=data
    x=x0.copy(); reserve=np.full(N,30.0); alive=np.ones(N,bool)
    capture=np.zeros(N); err_acc=np.zeros(N); steps=np.zeros(N)
    if arch=="isolated": coupling,upkeep=0.0,0.0
    elif arch in ("colony","shuffled"): coupling,upkeep=0.25,0.0015*M
    else: coupling,upkeep=0.35,0.0035*M
    sigma=np.full(M,0.5); gain=np.full(M,0.30)
    if arch=="body":
        sigma[:M//2]=0.15; gain[:M//2]=0.15
        sigma[M//2:]=0.70; gain[M//2:]=0.45
    for t in range(T):
        obs=theta[:,t,:]+sigma[None,:]*noise[:,t,:]
        if arch=="shuffled":
            neigh=0.5*(x[:,perm]+np.roll(x[:,perm],1,axis=1))
            # map shuffled neighbour mean back to unit order positions
            neigh_mean=np.empty_like(x); neigh_mean[:,perm]=neigh
        else:
            neigh_mean=0.5*(np.roll(x,1,axis=1)+np.roll(x,-1,axis=1))
        u=gain[None,:]*(obs-x)+coupling*(neigh_mean-x)
        if arch=="body":
            mean_abs=np.mean(np.abs(u),axis=1,keepdims=True)
            scale=np.minimum(1.0,0.35/np.maximum(mean_abs,1e-9))
            u=u*scale
        x_new=x+u
        err=np.mean(np.abs(x_new-theta[:,t,:]),axis=1)
        reward=np.maximum(0.0,1.0-err)*0.55
        cost=0.10*np.mean(np.abs(u),axis=1)+upkeep
        reserve=np.where(alive,reserve+reward-cost,reserve)
        capture+=alive*reward; err_acc+=alive*err; steps+=alive
        x=np.where(alive[:,None],x_new,x)
        alive=alive&(reserve>0)
    final_err=np.mean(np.abs(x-theta[:,-1,:]),axis=1)
    survival=(alive&(final_err<=2.5)).astype(float)
    return {"survival":survival,"error":err_acc/np.maximum(steps,1),
            "capture":capture,"reserve":reserve}
def paired(a,b):
    d=a-b; se=np.std(d,ddof=1)/math.sqrt(len(d)); m=float(np.mean(d))
    t,p=stats.ttest_rel(a,b) if np.std(d)>0 else (0.0,1.0)
    return {"diff":m,"ci95":[m-1.96*se,m+1.96*se],"p":float(p)}
def bh(pvals,q=0.05):
    p=np.asarray(pvals); order=np.argsort(p); ranked=p[order]
    thresh=q*(np.arange(1,len(p)+1))/len(p)
    passed=np.zeros(len(p),bool); below=ranked<=thresh
    if below.any():
        k=np.max(np.where(below)[0]); passed[order[:k+1]]=True
    return passed.tolist()
def main():
    master=np.random.default_rng(SEED)
    archs=["isolated","colony","body","shuffled"]; envs=["benign","hostile"]
    res={}
    for env in envs:
        data=streams(env,np.random.default_rng(master.integers(1<<31)))
        for a in archs: res[(a,env)]=run(a,env,data)
    out={"seed":SEED,"n":N,"units":M,"horizon":T,"cells":{},"primary":{},"secondary":{}}
    for a in archs:
        for env in envs:
            out["cells"][f"{a}:{env}"]={k:float(np.mean(v)) for k,v in res[(a,env)].items()}
    S=lambda a,e:res[(a,e)]["survival"]; E=lambda a,e:res[(a,e)]["error"]
    prim={
      "P1_colony_gt_isolated_hostile":paired(S("colony","hostile"),S("isolated","hostile")),
      "P2_body_gt_colony_hostile":paired(S("body","hostile"),S("colony","hostile")),
      "P3_colony_gt_shuffled_hostile":paired(S("colony","hostile"),S("shuffled","hostile")),
      "P4_body_advantage_smaller_benign":paired(S("body","hostile")-S("colony","hostile"),
                                                S("body","benign")-S("colony","benign")),
      "P5_colony_error_lt_isolated_hostile":paired(E("isolated","hostile"),E("colony","hostile")),
    }
    for k,v in prim.items():
        v["p_bonferroni"]=min(1.0,v["p"]*5); v["confirmed"]=bool(v["diff"]>0 and v["p_bonferroni"]<0.05)
    out["primary"]=prim
    sec={}
    for env in envs:
        for i,a in enumerate(archs):
            for b in archs[i+1:]:
                sec[f"{a}_vs_{b}:{env}:survival"]=paired(S(a,env),S(b,env))
                sec[f"{a}_vs_{b}:{env}:error"]=paired(E(a,env),E(b,env))
    keys=list(sec); passed=bh([sec[k]["p"] for k in keys])
    for k,ps in zip(keys,passed): sec[k]["bh_pass"]=bool(ps)
    out["secondary"]=sec; out["secondary_pass"]=int(sum(passed)); out["secondary_total"]=len(keys)
    with open("results11.json","w") as f: json.dump(out,f,indent=1)
    print(json.dumps({k:out[k] for k in ("cells","primary")},indent=1))
    print("secondary BH pass",out["secondary_pass"],"/",out["secondary_total"])
if __name__=="__main__": main()
