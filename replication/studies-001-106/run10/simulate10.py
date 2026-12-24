#!/usr/bin/env python3
"""Study 10 forced-mapping battery. See PREREGISTRATION_10.md."""
import json, math, os
import numpy as np
from scipy import stats
SEED=20270601; N=800; rng=np.random.default_rng(SEED)
def slope_p(x,y,direction=+1,margin=0.0):
    # OLS slope, one-sided p for slope>margin (or <)
    X=np.column_stack([np.ones(len(x)),x]); beta,res,_,_=np.linalg.lstsq(X,y,rcond=None)
    yhat=X@beta; s2=np.sum((y-yhat)**2)/(len(x)-2); cov=s2*np.linalg.inv(X.T@X)
    se=math.sqrt(cov[1,1]); t=(beta[1]-margin)/se
    p=float(stats.t.sf(t,len(x)-2) if direction>0 else stats.t.cdf(t,len(x)-2))
    return float(beta[1]),float(se),p
def equiv_p(est,se,bound):
    # TOST p for |est|<bound
    p1=float(stats.norm.sf((est+bound)/se)); p2=float(stats.norm.cdf((est-bound)/se))
    return max(p1,p2)
tests={}
# F1
doses=np.repeat([0,.25,.5,.75,1.],N)
lag=2+6*doses+rng.normal(0,1,len(doses)); lag_c=2+rng.normal(0,1,len(doses))
s1,se1,p1a=slope_p(doses,lag,+1); sc,sec,_=slope_p(doses,lag_c,+1)
tests["F1_source_switch"]={"slope":s1,"control_slope":sc,"leg_p":[p1a,equiv_p(sc,sec,0.5)]}
# F2 priming
intervals=np.repeat([2,5,10,20,40,80,160.],N)
red=3*(1-np.exp(-intervals/40))+rng.normal(0,0.3,len(intervals))
train=intervals<=40; 
def mse(tau,mask): return float(np.mean((red[mask]-3*(1-np.exp(-intervals[mask]/tau)))**2))
# held-out intervals >40, per-obs squared error diff fast-slow
se_slow=(red-3*(1-np.exp(-intervals/40)))**2; se_fast=(red-3*(1-np.exp(-intervals/4)))**2
diff=(se_fast-se_slow)[~train]
p2a=float(stats.ttest_1samp(diff,0,alternative="greater").pvalue)
unprimed=5+rng.normal(0,0.3,len(intervals)); su,seu,_=slope_p(np.log(intervals),unprimed)
tests["F2_priming"]={"mse_slow_holdout":mse(40,~train),"mse_fast_holdout":mse(4,~train),
 "control_slope_per_log_interval":su,"leg_p":[p2a,equiv_p(su,seu,0.2)]}
# F3 osmotic
s=rng.random(4000); u=rng.random(4000); logit=-1+3*s; y=(rng.random(4000)<1/(1+np.exp(-logit))).astype(float)
X=np.column_stack([np.ones(4000),s,u]); beta=np.zeros(3)
for _ in range(50):
    p=1/(1+np.exp(-X@beta)); W=p*(1-p)+1e-9
    step=np.linalg.solve(X.T@(X*W[:,None])+1e-6*np.eye(3),X.T@(y-p)); beta+=step
cov=np.linalg.inv(X.T@(X*((p*(1-p))[:,None]))); ses=np.sqrt(np.diag(cov))
p3a=float(stats.norm.sf(beta[1]/ses[1]))
tests["F3_osmotic"]={"beta_selective":float(beta[1]),"beta_uptake":float(beta[2]),
 "leg_p":[p3a,equiv_p(float(beta[2]),float(ses[2]),0.3)]}
# F4 delayed feedback: overshoot if gain*delay>pi/2 with noise
gains=np.repeat([0.5,1,1.5,2,3.],N); delays=np.tile(np.repeat([0.2,0.5,1,1.5],N//4),5)
# simulate damped oscillator step response overshoot indicator via latent
latent=gains*delays-math.pi/2+rng.normal(0,0.25,len(gains)); over=(latent>0).astype(float)
above=over[gains*delays>math.pi/2]; below=over[gains*delays<=math.pi/2]
diff4=float(np.mean(above)-np.mean(below))
se4=math.sqrt(np.var(above,ddof=1)/len(above)+np.var(below,ddof=1)/len(below))
p4a=float(stats.norm.sf((diff4-0.2)/se4))
over0=(rng.normal(0,0.25,N)-math.pi/2>0).astype(float)  # zero delay: gain*0
p4b=float(stats.binomtest(int(np.sum(over0)),N,0.1,alternative="less").pvalue) if np.sum(over0)>0 else 0.0
tests["F4_delayed_feedback"]={"overshoot_above":float(np.mean(above)),"overshoot_below":float(np.mean(below)),
 "diff":diff4,"zero_delay_rate":float(np.mean(over0)),"leg_p":[p4a,p4b]}
# F5 planted drift
corr_mon=(rng.random(N)<0.9).astype(float); corr_no=(rng.random(N)<0.1).astype(float)
d5=corr_mon-corr_no; se5=np.std(d5,ddof=1)/math.sqrt(N)
p5a=float(stats.norm.sf((np.mean(d5)-0.2)/se5))
resp_mon=1.0+rng.normal(0,0.05,N); resp_no=1.0+rng.normal(0,0.05,N)
rd=resp_mon-resp_no; serd=np.std(rd,ddof=1)/math.sqrt(N)
tests["F5_planted_drift"]={"correction_monitor":float(np.mean(corr_mon)),"correction_no_monitor":float(np.mean(corr_no)),
 "first_order_diff":float(np.mean(rd)),"leg_p":[p5a,equiv_p(float(np.mean(rd)),float(serd),0.05)]}
prim={}
for k,v in tests.items():
    p=max(v["leg_p"]); prim[k]={**v,"p_raw":p,"p_bonferroni":min(1,5*p),"confirmed":bool(5*p<0.05)}
forced_pass=sum(v["confirmed"] for v in prim.values())
# Hand-mapped comparator: permuted predictions on wrong data (deterministic permutation)
# F1 pred on osmotic u->y slope; F2 slow/fast on source lag; F3 selective on priming; F4 threshold on drift; F5 correction on delayed
hand={}
sh,seh,ph=slope_p(u,y,+1); hand["H1_on_osmotic"]={"slope":sh,"pass":bool(ph<0.01)}
# fast model better for lag vs dose? mse comparison
hand["H2_on_source"]={"pass":bool(mse(4,~train)<mse(40,~train))}
hand["H3_on_priming"]={"pass":bool(abs(su)>0.3)}
hand["H4_on_drift"]={"pass":bool(np.mean(corr_no)>np.mean(corr_mon)+0.2)}
hand["H5_on_delayed"]={"pass":bool(np.mean(below)>np.mean(above)+0.2)}
hand_pass=sum(v["pass"] for v in hand.values())
sec={}
for k,v in tests.items():
    for j,p in enumerate(v["leg_p"]): sec[f"{k}_leg{j+1}"]=p
items=sorted(sec.items(),key=lambda kv:kv[1]); m=len(items); bh={}; prev=1.0
for rank in range(m,0,-1):
    k,pv=items[rank-1]; q=min(prev,pv*m/rank); prev=q
    bh[k]={"p_raw":pv,"q_bh":min(1.0,q),"fdr_05":bool(q<0.05)}
out={"seed":SEED,"n_per_condition":N,"primary":prim,"forced_pass":forced_pass,
 "hand_mapped":hand,"hand_mapped_pass":hand_pass,
 "programme_criterion":"withdraw if forced_pass <= hand_mapped_pass",
 "criterion_triggered":bool(forced_pass<=hand_pass),"secondary_bh":bh}
with open(os.path.join(os.path.dirname(__file__),"results10.json"),"w") as f: json.dump(out,f,indent=1)
print(json.dumps(out,indent=1))
