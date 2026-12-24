#!/usr/bin/env python3
"""Study 21 flat-plus-colony hybrid stronger fast feedback, in radCAD.
See PREREGISTRATION_21.md (hashed before run)."""
import itertools, json
import numpy as np
from scipy import stats
from radcad import Model, Simulation
import radcad

R,A,H=600,64,400
rng=np.random.default_rng(20271101)
noise=rng.normal(0,0.8,(R,H,A)); perm=rng.permutation(A); fresh=rng.normal(0,0.5,(R,A))
def ar(rho,sd,n):
    x=np.zeros((R,H,n)); x[:,0]=rng.normal(0,sd,(R,n))
    inn=rng.normal(0,sd*np.sqrt(1-rho**2),(R,H,n))
    for t in range(1,H): x[:,t]=rho*x[:,t-1]+inn[:,t]
    return x
G=ar(0.99,0.6,1); B=ar(0.96,0.4,2); C=ar(0.90,0.35,8)
colony_of=np.arange(A)//8; body_of=np.arange(A)//32
target=G+B[:,:,body_of]+C[:,:,colony_of]+(0.10*np.cos(2*np.pi*np.arange(A)/8))[None,None,:]
col_shuf=np.empty(A,int); col_shuf[perm]=np.arange(A)//8; body_shuf=col_shuf//4
def inc(groups,n):
    M=np.zeros((A,n)); M[np.arange(A),groups]=1; return M/M.sum(0,keepdims=True)

def run_arm(flat_w,weights,shuffled=False,turnover=False):
    wc,wb,wm=weights; rc=rb=rm=0.80
    col=col_shuf if shuffled else colony_of; bod=body_shuf if shuffled else body_of
    Mc,Mb=inc(col,8),inc(bod,2)
    def policy(params,substep,history,prev):
        t=prev['t']; e=prev['e']
        if turnover and t==220: e=fresh.copy()
        e=e+0.25*(target[:,t]+noise[:,t]-e)
        if flat_w:
            e=e+flat_w*(0.5*(np.roll(e,1,1)+np.roll(e,-1,1))-e)
        if wc: e=e+wc*(prev['Cs'][:,col]-e)
        if wb: e=e+wb*(prev['Bs'][:,bod]-e)
        if wm: e=e+wm*(prev['Ms'][:,None]-e)
        Cs=prev['Cs']+rc*(e@Mc-prev['Cs'])
        Bs=prev['Bs']+rb*(e@Mb-prev['Bs'])
        Ms=prev['Ms']+rm*(e.mean(1)-prev['Ms'])
        ae=np.abs(e-target[:,t]).mean(1)
        return {'e':e,'Cs':Cs,'Bs':Bs,'Ms':Ms,
                'err':prev['err']+(ae if t>=50 else 0.0),
                'rec':prev['rec']+(ae if 220<=t<250 else 0.0),'t':t+1}
    def setter(key):
        return lambda params,substep,history,prev,inp: (key,inp[key])
    keys=['e','Cs','Bs','Ms','err','rec','t']
    model=Model(
        initial_state={'e':np.zeros((R,A)),'Cs':np.zeros((R,8)),
                       'Bs':np.zeros((R,2)),'Ms':np.zeros(R),
                       'err':np.zeros(R),'rec':np.zeros(R),'t':0},
        state_update_blocks=[{'policies':{'step':policy},
                              'variables':{k:setter(k) for k in keys}}],
        params={})
    out=Simulation(model=model,timesteps=H,runs=1).run()
    final=out[-1]
    assert final['t']==H, final['t']
    return {"error":final['err']/350.0,"recovery_error":final['rec']/30.0}

arms={
 "hybrid":run_arm(0.15,(0.15,0,0)),
 "flat_strong":run_arm(0.30,(0,0,0)),
 "stack_strong":run_arm(0,(0.18,0.08,0.04)),
 "hybrid_weak":run_arm(0.075,(0.075,0,0)),
 "flat_weak":run_arm(0.15,(0,0,0)),
 "shuffled":run_arm(0.15,(0.15,0,0),shuffled=True),
 "no_flat":run_arm(0,(0.15,0,0)),
 "colony_only_strong":run_arm(0,(0.30,0,0)),
 "hybrid_full":run_arm(0.15,(0.09,0.04,0.02)),
 "isolated":run_arm(0,(0,0,0)),
 "hybrid_turn":run_arm(0.15,(0.15,0,0),turnover=True),
 "flat_strong_turn":run_arm(0.30,(0,0,0),turnover=True),
 "shuffled_turn":run_arm(0.15,(0.15,0,0),shuffled=True,turnover=True)}
# no_colony ablation equals flat_weak by construction (preregistered)
arms["no_colony"]=arms["flat_weak"]

def paired(a,b):
    d=np.asarray(a,float)-np.asarray(b,float)
    p=float(stats.ttest_1samp(d,0,alternative="greater").pvalue) if np.std(d)>0 else (0.0 if d.mean()>0 else 1.0)
    se=np.std(d,ddof=1)/np.sqrt(len(d))
    return {"mean_diff":float(d.mean()),"ci95":[float(d.mean()-1.96*se),float(d.mean()+1.96*se)],"p":p}
def comp(legs): return {**legs,"mean_diff":min(v["mean_diff"] for v in legs.values()),"p":max(v["p"] for v in legs.values())}
E={k:v["error"] for k,v in arms.items()}
prim={
 "P1_hybrid_vs_flat_stack":comp({x:paired(E[x],E["hybrid"]) for x in ("flat_strong","stack_strong")}),
 "P2_stronger_pays":comp({x:paired(E[x],E["hybrid"]) for x in ("hybrid_weak","flat_weak")}),
 "P3_locality":paired(E["shuffled"],E["hybrid"]),
 "P4_ablation":comp({x:paired(E[x],E["hybrid"]) for x in ("no_flat","no_colony")}),
 "P5_hybrid_vs_hybrid_full":paired(E["hybrid_full"],E["hybrid"])}
for v in prim.values():
    v["p_bonferroni"]=min(1.0,v["p"]*5); v["confirmed"]=bool(v["p_bonferroni"]<0.05 and v["mean_diff"]>0)
def bh(pv,q=0.05):
    p=np.asarray(pv); o=np.argsort(p); th=q*np.arange(1,len(p)+1)/len(p)
    below=p[o]<=th; passed=np.zeros(len(p),bool)
    if below.any(): passed[o[:np.max(np.where(below)[0])+1]]=True
    return passed.tolist()
main=[k for k in arms if not k.endswith("_turn")]; names=[]; ps=[]
for a,b in itertools.combinations(main,2):
    names.append(f"{a} vs {b} error"); ps.append(paired(E[a],E[b])["p"])
for o in ("flat_strong_turn","shuffled_turn"):
    names.append(f"hybrid_turn vs {o} recovery")
    ps.append(paired(arms[o]["recovery_error"],arms["hybrid_turn"]["recovery_error"])["p"])
passed=bh(ps)
summary={k:{m:float(np.mean(v[m])) for m in v} for k,v in arms.items()}
out={"n":R,"horizon":H,"radcad_version":radcad.__version__,"summary":summary,"primary":prim,
 "secondary":{"n":len(names),"bh_pass":int(sum(passed)),"passed":[n for n,p in zip(names,passed) if p]}}
json.dump(out,open("results21.json","w"),indent=1)
print(json.dumps(summary,indent=1)); print(json.dumps(prim,indent=1))
print("secondary BH",out["secondary"]["bh_pass"],"/",out["secondary"]["n"])
