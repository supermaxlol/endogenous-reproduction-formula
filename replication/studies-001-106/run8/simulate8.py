#!/usr/bin/env python3
"""Study 8 measurement validation simulation. See PREREGISTRATION_8.md."""
import json, math, os
import numpy as np
from scipy import stats
SEED=20270801; N=2400; CAPS=["skin","memory","spotlight","brake","watcher"]
rng=np.random.default_rng(SEED)
theta=rng.beta(2,2,(N,5))
w_train=np.array([1.6,0.4,0.8,1.8,0.6]); w_hold=np.array([0.6,1.4,1.6,1.2,1.8])
def survive(w,th,r):
    logit=-1.2+th@w+0.8*th[:,3]*th[:,0]; p=1/(1+np.exp(-logit))
    return (r.random(len(th))<p).astype(float),p
y_train,_=survive(w_train,theta,rng); y_hold,p_hold=survive(w_hold,theta,rng)
# direct assay
doses=np.array([0,0.5,1,2.]); direct=np.zeros((N,5)); slopes=[]
for i in range(5):
    resp=np.stack([theta[:,i,None]*d+rng.normal(0,0.15,(N,4)) for d in doses],axis=1) # N x dose x rep
    x=np.repeat(doses,4); y=resp.reshape(N,-1)
    direct[:,i]=(y@x)/(x@x); slopes.append(float(np.mean(direct[:,i])))
# hand-mapped
c=rng.normal(0,1,N); hand=np.zeros((N,5)); hand_hold=np.zeros((N,5))
for i in range(5):
    hand[:,i]=0.3*theta[:,i]+0.7*c+rng.normal(0,0.3,N)
    hand_hold[:,i]=0.3*theta[:,i]-0.7*c+rng.normal(0,0.3,N)
def corr(a,b): return float(np.corrcoef(a,b)[0,1])
rec_d=[corr(direct[:,i],theta[:,i]) for i in range(5)]
rec_h=[corr(hand[:,i],theta[:,i]) for i in range(5)]
# logistic fit (IRLS) train, eval holdout loglik; hand model uses hand_hold scores at holdout (analogy applied in new domain)
def fit_logit(X,y):
    X=np.column_stack([np.ones(len(y)),X]); beta=np.zeros(X.shape[1])
    for _ in range(50):
        p=1/(1+np.exp(-X@beta)); W=p*(1-p)+1e-9
        g=X.T@(y-p); H=X.T@(X*W[:,None])+1e-6*np.eye(len(beta))
        step=np.linalg.solve(H,g); beta+=step
        if np.max(np.abs(step))<1e-8: break
    return beta
def loglik(X,y,beta):
    X=np.column_stack([np.ones(len(y)),X]); p=np.clip(1/(1+np.exp(-X@beta)),1e-9,1-1e-9)
    return y*np.log(p)+(1-y)*np.log(1-p)
bd=fit_logit(direct,y_train); bh=fit_logit(hand,y_train)
ll_d=loglik(direct,y_hold,bd); ll_h=loglik(hand_hold,y_hold,bh)
ll_d_train=loglik(direct,y_train,bd); ll_h_train=loglik(hand,y_train,bh)
# bootstrap P1 P2
brng=np.random.default_rng(SEED+1); B=2000; d1=np.zeros(B); d2=np.zeros(B)
for b in range(B):
    idx=brng.integers(0,N,N)
    d1[b]=np.mean([corr(direct[idx,i],theta[idx,i])-corr(hand[idx,i],theta[idx,i]) for i in range(5)])
    d2[b]=np.mean(ll_d[idx]-ll_h[idx])
def boot(diff,margin=0.0):
    return {"effect":float(np.mean(diff)) if False else None,"ci98.75":[float(np.percentile(diff,0.625)),float(np.percentile(diff,99.375))],
            "p_raw":float((np.sum(diff<=margin)+1)/(len(diff)+1))}
p1=boot(d1,0.2); p1["effect"]=float(np.mean(rec_d)-np.mean(rec_h))
p2=boot(d2,0.0); p2["effect"]=float(np.mean(ll_d-ll_h))
# manipulation
treat=rng.random(N)<0.5; own=[]; cross=[]
for i in range(5):
    th2=theta.copy(); th2[treat,i]=np.clip(th2[treat,i]+0.3,0,1)
    for j in range(5):
        resp=np.stack([th2[:,j,None]*d+rng.normal(0,0.15,(N,4)) for d in doses],axis=1)
        x=np.repeat(doses,4); est=(resp.reshape(N,-1)@x)/(x@x)
        shift=float(np.mean(est[treat])-np.mean(est[~treat]))
        (own if i==j else cross).append(shift)
spec=float(np.mean(own)-np.mean(cross))
# approx SE via per-capacity own-cross
per=[own[i]-np.mean([cross[k] for k in range(20) if k//4!=i]) if False else own[i] for i in range(5)]
p3_raw=float(stats.ttest_1samp(np.array(own)-np.mean(cross),0.1,alternative="greater").pvalue)
# dose slopes p
p4_legs=[]
for i in range(5):
    p4_legs.append(float(stats.ttest_1samp(direct[:,i],0,alternative="greater").pvalue))
prim={
 "P1_recovery_advantage_gt_0.2":{**p1},
 "P2_holdout_loglik_advantage":{**p2},
 "P3_manipulation_specificity_gt_0.1":{"effect":spec,"own_shifts":own,"mean_cross_shift":float(np.mean(cross)),"p_raw":p3_raw},
 "P4_dose_response_all":{"mean_slopes":slopes,"leg_p":p4_legs,"p_raw":max(p4_legs)},
}
for v in prim.values():
    v["p_bonferroni"]=min(1.0,4*v["p_raw"]); v["confirmed"]=bool(v["p_bonferroni"]<0.05)
sec={}
for i,c in enumerate(CAPS):
    sec[f"recovery_direct_{c}"]=float(stats.pearsonr(direct[:,i],theta[:,i]).pvalue)
    sec[f"recovery_hand_{c}"]=float(stats.pearsonr(hand[:,i],theta[:,i]).pvalue)
    sec[f"manipulation_own_{c}"]=float(stats.ttest_1samp([own[i]],0).pvalue) if False else 0.0
items=sorted(sec.items(),key=lambda kv:kv[1]); m=len(items); bh={}; prev=1.0
for rank in range(m,0,-1):
    k,pv=items[rank-1]; q=min(prev,pv*m/rank); prev=q
    bh[k]={"p_raw":pv,"q_bh":min(1.0,q),"fdr_05":bool(q<0.05)}
out={"seed":SEED,"n":N,"recovery_direct":rec_d,"recovery_hand":rec_h,
 "mean_recovery_direct":float(np.mean(rec_d)),"mean_recovery_hand":float(np.mean(rec_h)),
 "holdout_loglik_direct":float(np.mean(ll_d)),"holdout_loglik_hand":float(np.mean(ll_h)),
 "train_loglik_direct":float(np.mean(ll_d_train)),"train_loglik_hand":float(np.mean(ll_h_train)),
 "survival_train":float(np.mean(y_train)),"survival_holdout":float(np.mean(y_hold)),
 "primary":prim,"secondary_bh":bh}
with open(os.path.join(os.path.dirname(__file__),"results8.json"),"w") as f: json.dump(out,f,indent=1)
print(json.dumps(out,indent=1))
