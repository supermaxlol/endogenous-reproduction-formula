#!/usr/bin/env python3
"""Study 16 representation detachment. See PREREGISTRATION_16.md."""
import itertools, json
import numpy as np
from scipy import stats
N=800; HORIZON=250
ARMS=["no_audit","periodic_audit","continuous_audit","slack_only","audit_plus_slack","excessive_audit"]
def run_env(env,seed):
    rng=np.random.default_rng(seed)
    f={"low":0.02,"high":0.15,"shock":0.15}[env]
    u_fraud=rng.random((N,HORIZON))
    res={}
    for arm in ARMS:
        X=np.full(N,20.0); L=np.full(N,20.0); alive=np.ones(N,bool)
        gap_sum=np.zeros(N); stockouts=np.zeros(N); audit_cost=np.zeros(N)
        for step in range(HORIZON):
            if env=="shock" and step==125:
                X=np.where(alive,np.maximum(X-4.0,0.0),X)
            fraud=(u_fraud[:,step]<f)&alive
            L=L+np.where(fraud,0.6,0.0)+np.where(alive,0.01,0.0)
            # audits before planning
            if arm in ("periodic_audit","audit_plus_slack") and step>0 and step%25==0:
                audit_cost=audit_cost+np.where(alive,0.4,0.0); X=X-np.where(alive,0.4,0.0)
                L=np.where(alive,X,L)
            elif arm=="excessive_audit" and step>0 and step%5==0:
                audit_cost=audit_cost+np.where(alive,0.4,0.0); X=X-np.where(alive,0.4,0.0)
                L=np.where(alive,X,L)
            elif arm=="continuous_audit":
                audit_cost=audit_cost+np.where(alive,0.05,0.0); X=X-np.where(alive,0.05,0.0)
                L=np.where(alive,L+0.5*(X-L),L)
            slack=0.7 if arm in ("slack_only","audit_plus_slack") else 1.0
            planned=np.where(alive,slack*0.30*(L/20.0),0.0)
            planned=np.minimum(planned,2.0)
            stockout=alive&(planned>X+0.5)
            stockouts=stockouts+stockout
            actual=np.minimum(planned,np.maximum(X,0.0))
            X=X+np.where(alive,0.35,0.0)-actual-np.where(stockout,1.5,0.0)
            L=np.maximum(L-actual+np.where(alive,0.35,0.0),0.0)
            gap_sum=gap_sum+np.where(alive,np.abs(L-X),0.0)
            alive=alive&(X>2.0)
        res[arm]={"survival":alive.astype(float),"mean_gap":gap_sum/HORIZON,
                  "stockouts":stockouts,"audit_cost":audit_cost,
                  "final_X":np.maximum(X,0.0),"net_X":np.maximum(X,0.0)-audit_cost}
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
    envs={e:run_env(e,20270601+i) for i,e in enumerate(["low","high","shock"])}
    summary={e:{a:{k:float(np.mean(v)) for k,v in envs[e][a].items()} for a in ARMS} for e in envs}
    prim={}
    prim["P1_gap_no_audit_gt_periodic"]=paired(envs["high"]["no_audit"]["mean_gap"],envs["high"]["periodic_audit"]["mean_gap"])
    prim["P2_periodic_survival_gt_no_audit"]=paired(envs["high"]["periodic_audit"]["survival"],envs["high"]["no_audit"]["survival"],True)
    p3a=paired(envs["high"]["slack_only"]["survival"],envs["high"]["no_audit"]["survival"],True)
    p3b=paired(envs["high"]["slack_only"]["mean_gap"],envs["high"]["periodic_audit"]["mean_gap"])
    prim["P3_slack_delays_not_reconciles"]={"survival_leg":p3a,"gap_leg":p3b,
        "mean_diff":p3a["mean_diff"],"p":max(p3a["p"],p3b["p"])}
    p4a=paired(envs["shock"]["audit_plus_slack"]["survival"],envs["shock"]["no_audit"]["survival"],True)
    ge_periodic=float(np.mean(envs["shock"]["audit_plus_slack"]["survival"]-envs["shock"]["periodic_audit"]["survival"]))
    ge_slack=float(np.mean(envs["shock"]["audit_plus_slack"]["survival"]-envs["shock"]["slack_only"]["survival"]))
    prim["P4_audit_plus_slack_shock"]={"vs_no_audit":p4a,"diff_vs_periodic":ge_periodic,
        "diff_vs_slack":ge_slack,"mean_diff":p4a["mean_diff"],
        "p":p4a["p"] if (ge_periodic>=-1e-12 and ge_slack>=-1e-12) else 1.0}
    prim["P5_excessive_audit_net_worse_low"]=paired(envs["low"]["periodic_audit"]["net_X"],envs["low"]["excessive_audit"]["net_X"])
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
    json.dump(out,open("results16.json","w"),indent=1)
    print(json.dumps(summary,indent=1)); print(json.dumps(prim,indent=1))
    print("secondary BH",out["secondary"]["bh_pass"],"/",out["secondary"]["n"])
if __name__=="__main__": main()
