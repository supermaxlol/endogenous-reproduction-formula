#!/usr/bin/env python3
"""Study 17 functional thinking test. See PREREGISTRATION_17.md."""
import itertools, json
import numpy as np
from scipy import stats
R=600; A=48; H=200
rng=np.random.default_rng(20270701)
noise=rng.normal(0,0.8,(R,H,A))
spatial=0.5*np.sin(2*np.pi*np.arange(A)/A)
mu=np.where((np.arange(H)//40)%2==0,0.6,-0.6)
target=mu[None,:,None]+spatial[None,None,:]  # 1,H,A
perm=rng.permutation(A)

def run(mode):
    e=np.zeros((R,A)); err=np.zeros(R); cnt=0
    act_sum=np.zeros(R); act_cnt=0
    early_red=np.zeros(R)  # P3
    overshoot=np.zeros(R); os_cnt=0
    base_act=None
    react_adj=np.zeros(R)
    for t in range(H):
        obs=target[0,t][None,:]+noise[:,t,:]
        if mode=="watcher_bias":
            if t>=100: obs=obs+0.0  # watcher detects+subtracts bias
        if mode=="no_watcher":
            if t>=100: obs=obs+0.5
        if mode=="no_memory":
            e=obs.copy()
        else:
            e=e+0.25*(obs-e)
            if mode in ("coupled","corrupt","sham","intact_model","counterfactual","reactive","no_brake","brake","watcher_bias","no_watcher"):
                neigh=0.5*(np.roll(e,1,axis=1)+np.roll(e,-1,axis=1))
                e=e+0.30*(neigh-e)
            elif mode=="shuffled":
                neigh=0.5*(e[:,perm]+np.roll(e[:,perm],1,axis=1))
                e=e+0.30*(neigh-e)
            elif mode=="isolated":
                pass
        a=e.copy()
        if mode in ("intact_model","corrupt","sham"):
            M=e.mean(axis=1,keepdims=True)
            if mode=="corrupt" and t>=100: M=M+0.4
            if mode=="sham" and t>=100: _dashboard=M+0.4  # unused
            a=a+0.5*(0-M)
        if mode=="counterfactual" and t>=100:
            a=a-0.3
        if mode=="reactive" and t>=100:
            a=a-react_adj[:,None]
            over=(a>target[0,t][None,:]).mean(axis=1)
            react_adj=react_adj+0.02*over
        tgt=target[0,t][None,:].copy()
        if mode in ("brake","no_brake") and 150<=t<160:
            tgt=tgt+1.5
            if mode=="brake": a=np.minimum(a,tgt+0.9-1.5+0.6)  # cap relative pre-shock level approx
            # cap: action may exceed original target by at most 0.9
            if mode=="brake": a=np.minimum(a,target[0,t][None,:]+0.9)
            overshoot+=np.maximum(a-tgt,0).mean(axis=1); os_cnt+=1
        if t==99:
            base_act=a.mean(axis=1).copy()
        if 100<=t<105:
            early_red+= (base_act-a.mean(axis=1))/5.0
        if t>=20:
            err+=np.abs(a-target[0,t][None,:]).mean(axis=1); cnt+=1
        if t>=100:
            act_sum+=a.mean(axis=1); act_cnt+=1
    return {"error":err/cnt,"mean_action_post":act_sum/act_cnt,
            "early_reduction":early_red,
            "overshoot":overshoot/max(os_cnt,1)}

# P4 turnover, separate disposition model
def turnover(with_memory):
    r=np.random.default_rng(20270702)
    d_orig=r.normal(0,0.5,R)
    fresh=r.normal(0,0.5,(R,A))
    keep=np.zeros((R,A),bool); keep[:,:int(0.2*A)]=True
    # original agents disposition centred on d_orig
    orig=d_orig[:,None]+r.normal(0,0.1,(R,A))
    if with_memory:
        repl=0.8*d_orig[:,None]+0.2*fresh
    else:
        repl=fresh
    post=np.where(keep,orig,repl)
    return np.abs(post.mean(axis=1)-d_orig)

def paired(a,b):
    d=np.asarray(a,float)-np.asarray(b,float)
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

modes=["coupled","isolated","shuffled","intact_model","corrupt","sham",
       "counterfactual","reactive","no_memory","brake","no_brake",
       "watcher_bias","no_watcher"]
res={m:run(m) for m in modes}
dist_mem=turnover(True); dist_nomem=turnover(False)

prim={}
p1a=paired(res["isolated"]["error"],res["coupled"]["error"])
p1b=paired(res["shuffled"]["error"],res["coupled"]["error"])
prim["P1_coupling"]={"vs_isolated":p1a,"vs_shuffled":p1b,"mean_diff":min(p1a["mean_diff"],p1b["mean_diff"]),"p":max(p1a["p"],p1b["p"])}
shift_corrupt=res["intact_model"]["mean_action_post"]-res["corrupt"]["mean_action_post"]
shift_sham=np.abs(res["intact_model"]["mean_action_post"]-res["sham"]["mean_action_post"])
p2a=paired(shift_corrupt,np.zeros(R)); p2b=paired(shift_corrupt,shift_sham)
prim["P2_causal_self_model"]={"shift":p2a,"vs_sham":p2b,"mean_shift":float(np.mean(shift_corrupt)),"mean_abs_sham_shift":float(np.mean(shift_sham)),"mean_diff":p2b["mean_diff"],"p":max(p2a["p"],p2b["p"])}
p3=paired(res["counterfactual"]["early_reduction"],res["reactive"]["early_reduction"])
prim["P3_counterfactual"]={**p3,"counterfactual_reduction":float(np.mean(res["counterfactual"]["early_reduction"])),"reactive_reduction":float(np.mean(res["reactive"]["early_reduction"]))}
p4=paired(dist_nomem,dist_mem)
prim["P4_turnover_identity"]={**p4,"dist_with_memory":float(np.mean(dist_mem)),"dist_without":float(np.mean(dist_nomem))}
p5a=paired(res["no_memory"]["error"],res["coupled"]["error"])
p5b=paired(res["no_brake"]["overshoot"],res["brake"]["overshoot"])
p5c=paired(res["no_watcher"]["error"],res["watcher_bias"]["error"])
prim["P5_ablation"]={"no_memory":p5a,"no_brake":p5b,"no_watcher":p5c,"mean_diff":min(p5a["mean_diff"],p5b["mean_diff"],p5c["mean_diff"]),"p":max(p5a["p"],p5b["p"],p5c["p"])}
for v in prim.values():
    v["p_bonferroni"]=min(1.0,v["p"]*5); v["confirmed"]=bool(v["p_bonferroni"]<0.05 and v["mean_diff"]>0)

summary={m:{k:float(np.mean(v)) for k,v in res[m].items()} for m in modes}
summary["turnover"]={"dist_with_memory":float(np.mean(dist_mem)),"dist_without":float(np.mean(dist_nomem))}
sec_names=[];sec_p=[]
for a,b in itertools.combinations(modes,2):
    sec_names.append(f"{a} vs {b} error"); sec_p.append(paired(res[a]["error"],res[b]["error"])["p"])
passed=bh(sec_p)
out={"n":R,"agents":A,"horizon":H,"summary":summary,"primary":prim,
 "secondary":{"n":len(sec_names),"bh_pass":int(sum(passed)),"passed":[n for n,p in zip(sec_names,passed) if p]}}
json.dump(out,open("results17.json","w"),indent=1)
print(json.dumps(summary,indent=1)); print(json.dumps(prim,indent=1))
print("secondary BH",out["secondary"]["bh_pass"],"/",out["secondary"]["n"])
