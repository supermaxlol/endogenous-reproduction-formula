#!/usr/bin/env python3
"""Study 23 crossover sweep local-to-global, in radCAD.
See PREREGISTRATION_23.md (hashed before run)."""
import gc, json
import numpy as np
from scipy import stats
from radcad import Model, Simulation
import radcad

R,A,H=600,64,400
ALPHAS=[round(0.1*i,1) for i in range(11)]
rng=np.random.default_rng(20271223)
colony_of=np.arange(A)//8; body_of=np.arange(A)//32
offset=np.where(np.arange(8)%2==0,0.3,-0.3)
cell_offset=offset[colony_of]
blocks=H//20
G=np.repeat(rng.normal(0,1,(R,blocks)),20,axis=1)                 # (R,H)
L=np.repeat(rng.normal(0,1,(R,blocks,A)),20,axis=1)               # (R,H,A)
sensor=np.zeros(A,bool); sensor[::8]=True
noise=rng.normal(0,0.3,(R,H,A))
active=np.repeat(rng.random((R,blocks,8))>=0.25,20,axis=1)        # (R,H,8)
perm=rng.permutation(A)
col_shuf=np.empty(A,int); col_shuf[perm]=np.arange(A)//8
body_shuf=col_shuf//4

def run_arm(alpha,flat_w,weights,shuffled=False):
    sa,sb=np.sqrt(1-alpha),np.sqrt(alpha)
    wc,wb,wm=weights
    col=col_shuf if shuffled else colony_of
    bod=body_shuf if shuffled else body_of
    fb_offset=offset[col]
    def policy(params,substep,history,prev):
        t=prev['t']; e=prev['e'].copy()
        act=active[:,t]
        tgt=sa*L[:,t]+sb*G[:,t,None]+cell_offset[None,:]
        obs=tgt+noise[:,t]
        smask=np.zeros((R,A),bool); smask[:,sensor]=act
        e=np.where(smask,e+0.5*(obs-e),e)
        if flat_w:
            e=e+flat_w*(0.5*(np.roll(e,1,1)+np.roll(e,-1,1))-e)
        if wc: e=e+wc*(prev['Cs'][:,col]+fb_offset[None,:]-e)
        if wb: e=e+wb*(prev['Bs'][:,bod]+fb_offset[None,:]-e)
        if wm: e=e+wm*(prev['Ms'][:,None]+fb_offset[None,:]-e)
        report=obs[:,sensor]-offset[None,:]
        Cs=np.where(act,prev['Cs']+0.80*(report-prev['Cs']),prev['Cs'])
        Bs=prev['Bs']+0.80*(np.stack([Cs[:,:4].mean(1),Cs[:,4:].mean(1)],1)-prev['Bs'])
        Ms=prev['Ms']+0.80*(Bs.mean(1)-prev['Ms'])
        ae=np.abs(e-tgt).mean(1)
        return {'e':e,'Cs':Cs,'Bs':Bs,'Ms':Ms,
                'err':prev['err']+(ae if t>=50 else 0.0),'t':t+1}
    def setter(key):
        return lambda params,substep,history,prev,inp: (key,inp[key])
    keys=['e','Cs','Bs','Ms','err','t']
    model=Model(
        initial_state={'e':np.zeros((R,A)),'Cs':np.zeros((R,8)),
                       'Bs':np.zeros((R,2)),'Ms':np.zeros(R),
                       'err':np.zeros(R),'t':0},
        state_update_blocks=[{'policies':{'step':policy},
                              'variables':{k:setter(k) for k in keys}}],
        params={})
    out=Simulation(model=model,timesteps=H,runs=1).run()
    assert out[-1]['t']==H
    err=out[-1]['err']/350.0
    del out,model; gc.collect()
    return err

ARMDEF={
 "flat":(0.30,(0,0,0),False),
 "stack":(0,(0.18,0.08,0.04),False),
 "shuffled":(0,(0.18,0.08,0.04),True),
 "no_colony":(0,(0,0.08,0.04),False),
 "no_body":(0,(0.18,0,0.04),False),
 "no_market":(0,(0.18,0.08,0),False),
 "isolated":(0,(0,0,0),False)}
E={}   # E[arm][alpha] = per-replicate error
for arm,(fw,w,sh) in ARMDEF.items():
    E[arm]={a:run_arm(a,fw,w,sh) for a in ALPHAS}
    print(arm,{a:round(float(E[arm][a].mean()),4) for a in ALPHAS},flush=True)

def paired(a,b,alt="greater"):
    d=np.asarray(a,float)-np.asarray(b,float)
    p=float(stats.ttest_1samp(d,0,alternative=alt).pvalue) if np.std(d)>0 else (0.0 if (d.mean()>0)==(alt=="greater") else 1.0)
    se=np.std(d,ddof=1)/np.sqrt(len(d))
    return {"mean_diff":float(d.mean()),
            "ci95":[float(d.mean()-1.96*se),float(d.mean()+1.96*se)],"p":p}
def comp(legs):
    return {**legs,"mean_diff":min(v["mean_diff"] for v in legs.values()),
            "p":max(v["p"] for v in legs.values())}
D={a:E["flat"][a]-E["stack"][a] for a in ALPHAS}
Dmean={a:float(D[a].mean()) for a in ALPHAS}
# crossover by linear interpolation of mean D
cross=None
for a0,a1 in zip(ALPHAS,ALPHAS[1:]):
    if Dmean[a0]==0: cross={"a_star":a0,"bracket":[a0,a0]}; break
    if Dmean[a0]*Dmean[a1]<0:
        cross={"a_star":float(a0+(a1-a0)*(-Dmean[a0])/(Dmean[a1]-Dmean[a0])),
               "bracket":[a0,a1]}; break
# per-replicate slope of D on a
av=np.array(ALPHAS); Dmat=np.stack([D[a] for a in ALPHAS],1)      # (R,11)
slopes=((Dmat-Dmat.mean(1,keepdims=True))*(av-av.mean())).sum(1)/((av-av.mean())**2).sum()
prim={
 "P1_endpoint_reversal":comp({
    "D0_negative":paired(-D[0.0],np.zeros(R)),
    "D1_positive":paired(D[1.0],np.zeros(R))}),
 "P2_monotone_slope":paired(slopes,np.zeros(R)),
 "P3_crossover_in_[0.1,0.5]":comp({
    "D01_negative":paired(-D[0.1],np.zeros(R)),
    "D05_positive":paired(D[0.5],np.zeros(R))}),
 "P4_locality_global":comp({f"a{a}":paired(E["shuffled"][a],E["stack"][a])
                            for a in (1.0,0.8)}),
 "P5_ablation_global":comp({x:paired(E[x][1.0],E["stack"][1.0])
                            for x in ("no_colony","no_body","no_market")})}
for v in prim.values():
    v["p_bonferroni"]=min(1.0,v["p"]*5)
    v["confirmed"]=bool(v["p_bonferroni"]<0.05 and v["mean_diff"]>0)
def bh(pv,q=0.05):
    p=np.asarray(pv); o=np.argsort(p); th=q*np.arange(1,len(p)+1)/len(p)
    below=p[o]<=th; passed=np.zeros(len(p),bool)
    if below.any(): passed[o[:np.max(np.where(below)[0])+1]]=True
    return passed.tolist()
names=[]; ps=[]
for a0,a1 in zip(ALPHAS,ALPHAS[1:]):
    names.append(f"D increment {a0}->{a1}"); ps.append(paired(D[a1],D[a0])["p"])
for a in ALPHAS:
    names.append(f"shuffled vs stack a={a}"); ps.append(paired(E["shuffled"][a],E["stack"][a])["p"])
for a in (1.0,0.5):
    for x in ("no_colony","no_body","no_market"):
        names.append(f"{x} vs stack a={a}"); ps.append(paired(E[x][a],E["stack"][a])["p"])
for a in ALPHAS:
    names.append(f"flat vs isolated a={a}"); ps.append(paired(E["isolated"][a],E["flat"][a])["p"])
passed=bh(ps)
summary={arm:{str(a):float(E[arm][a].mean()) for a in ALPHAS} for arm in ARMDEF}
out={"n":R,"horizon":H,"radcad_version":radcad.__version__,
 "alphas":ALPHAS,"summary":summary,
 "D_mean":{str(a):Dmean[a] for a in ALPHAS},
 "crossover":cross,"slope_mean":float(slopes.mean()),
 "primary":prim,
 "secondary":{"n":len(names),"bh_pass":int(sum(passed)),
              "passed":[n for n,p in zip(names,passed) if p]}}
json.dump(out,open("results23.json","w"),indent=1)
print(json.dumps({"D_mean":out["D_mean"],"crossover":cross,
                  "slope_mean":out["slope_mean"]},indent=1))
print(json.dumps(prim,indent=1))
print("secondary BH",out["secondary"]["bh_pass"],"/",out["secondary"]["n"])
