#!/usr/bin/env python3
"""Study 22 long-range coordination / global constraint / division of
labour, in radCAD. See PREREGISTRATION_22.md (hashed before run)."""
import itertools, json
import numpy as np
from scipy import stats
from radcad import Model, Simulation
import radcad

R,A,H=600,64,400
rng=np.random.default_rng(20271201)
colony_of=np.arange(A)//8; body_of=np.arange(A)//32
offset=np.where(np.arange(8)%2==0,0.3,-0.3)          # per colony
cell_offset=offset[colony_of]
blocks=H//20
Gblock=rng.normal(0,1,(R,blocks))
G=np.repeat(Gblock,20,axis=1)                          # (R,H)
target=G[:,:,None]+cell_offset[None,None,:]
sensor=np.zeros(A,bool); sensor[::8]=True
noise=rng.normal(0,0.3,(R,H,A))
active_block=rng.random((R,blocks,8))>=0.25            # sensor dropout
active=np.repeat(active_block,20,axis=1)               # (R,H,8)
perm=rng.permutation(A); fresh=rng.normal(0,0.5,(R,A))
col_shuf=np.empty(A,int); col_shuf[perm]=np.arange(A)//8
# shuffled feedback: cell receives layer state of permuted colony and
# that colony's offset; body from permuted colony
body_shuf=col_shuf//4

def run_arm(flat_w,weights,shuffled=False,turnover=False):
    wc,wb,wm=weights
    col=col_shuf if shuffled else colony_of
    bod=body_shuf if shuffled else body_of
    fb_offset=offset[col]
    def policy(params,substep,history,prev):
        t=prev['t']; e=prev['e'].copy()
        if turnover and t==220: e=fresh.copy()
        act=active[:,t]                                # (R,8)
        obs=target[:,t]+noise[:,t]
        # active sensors update toward observation
        smask=np.zeros((R,A),bool)
        smask[:,sensor]=act
        e=np.where(smask,e+0.5*(obs-e),e)
        if flat_w:
            e=e+flat_w*(0.5*(np.roll(e,1,1)+np.roll(e,-1,1))-e)
        if wc: e=e+wc*(prev['Cs'][:,col]+fb_offset[None,:]-e)
        if wb: e=e+wb*(prev['Bs'][:,bod]+fb_offset[None,:]-e)
        if wm: e=e+wm*(prev['Ms'][:,None]+fb_offset[None,:]-e)
        # layer reporting: colony from sensor report (G estimate)
        report=obs[:,sensor]-offset[None,:]
        Cs=np.where(act,prev['Cs']+0.80*(report-prev['Cs']),prev['Cs'])
        Bs=prev['Bs']+0.80*(np.stack([Cs[:,:4].mean(1),Cs[:,4:].mean(1)],1)-prev['Bs'])
        Ms=prev['Ms']+0.80*(Bs.mean(1)-prev['Ms'])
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
 "stack":run_arm(0,(0.18,0.08,0.04)),
 "hybrid":run_arm(0.15,(0.15,0,0)),
 "flat_strong":run_arm(0.30,(0,0,0)),
 "shuffled":run_arm(0,(0.18,0.08,0.04),shuffled=True),
 "no_colony":run_arm(0,(0,0.08,0.04)),
 "no_body":run_arm(0,(0.18,0,0.04)),
 "no_market":run_arm(0,(0.18,0.08,0)),
 "colony_only_strong":run_arm(0,(0.30,0,0)),
 "hybrid_full":run_arm(0.15,(0.09,0.04,0.02)),
 "isolated":run_arm(0,(0,0,0)),
 "stack_turn":run_arm(0,(0.18,0.08,0.04),turnover=True),
 "flat_strong_turn":run_arm(0.30,(0,0,0),turnover=True),
 "shuffled_turn":run_arm(0,(0.18,0.08,0.04),shuffled=True,turnover=True)}

def paired(a,b):
    d=np.asarray(a,float)-np.asarray(b,float)
    p=float(stats.ttest_1samp(d,0,alternative="greater").pvalue) if np.std(d)>0 else (0.0 if d.mean()>0 else 1.0)
    se=np.std(d,ddof=1)/np.sqrt(len(d))
    return {"mean_diff":float(d.mean()),"ci95":[float(d.mean()-1.96*se),float(d.mean()+1.96*se)],"p":p}
def comp(legs): return {**legs,"mean_diff":min(v["mean_diff"] for v in legs.values()),"p":max(v["p"] for v in legs.values())}
E={k:v["error"] for k,v in arms.items()}
prim={
 "P1_stack_vs_flat_isolated":comp({x:paired(E[x],E["stack"]) for x in ("flat_strong","isolated")}),
 "P2_hybrid_vs_flat":paired(E["flat_strong"],E["hybrid"]),
 "P3_locality":paired(E["shuffled"],E["stack"]),
 "P4_ablation":comp({x:paired(E[x],E["stack"]) for x in ("no_colony","no_body","no_market")}),
 "P5_stack_vs_colony_only":paired(E["colony_only_strong"],E["stack"])}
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
    names.append(f"stack_turn vs {o} recovery")
    ps.append(paired(arms[o]["recovery_error"],arms["stack_turn"]["recovery_error"])["p"])
passed=bh(ps)
summary={k:{m:float(np.mean(v[m])) for m in v} for k,v in arms.items()}
out={"n":R,"horizon":H,"radcad_version":radcad.__version__,"summary":summary,"primary":prim,
 "secondary":{"n":len(names),"bh_pass":int(sum(passed)),"passed":[n for n,p in zip(names,passed) if p]}}
json.dump(out,open("results22.json","w"),indent=1)
print(json.dumps(summary,indent=1)); print(json.dumps(prim,indent=1))
print("secondary BH",out["secondary"]["bh_pass"],"/",out["secondary"]["n"])
