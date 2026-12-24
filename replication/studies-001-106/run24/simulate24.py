#!/usr/bin/env python3
"""Study 24 economic nested layers ownership vs debt crossover, radCAD.
See PREREGISTRATION_24.md (hashed before run)."""
import gc, json
import numpy as np
from scipy import stats
from radcad import Model, Simulation
import radcad

R,A,H=400,64,200
ALPHAS=[round(0.1*i,1) for i in range(11)]
rng=np.random.default_rng(20271224)
sector_of=np.arange(A)//8; region_of=np.arange(A)//32
offset=np.where(np.arange(8)%2==0,0.3,-0.3)
cell_offset=offset[sector_of]
blocks=H//10
G=np.repeat(rng.normal(0,1,(R,blocks)),10,axis=1)
L=np.repeat(rng.normal(0,1,(R,blocks,A)),10,axis=1)
sensor=np.zeros(A,bool); sensor[::8]=True
noise=rng.normal(0,0.3,(R,H,A))
active=np.repeat(rng.random((R,blocks,8))>=0.25,10,axis=1)
perm=rng.permutation(A)
sec_shuf=np.empty(A,int); sec_shuf[perm]=np.arange(A)//8
reg_shuf=sec_shuf//4

def pool_means(x,alive,idx,n):
    # x,alive (R,A); returns (R,n) mean over alive in group, 0 if none
    out=np.zeros((R,n)); cnt=np.zeros((R,n))
    for g in range(n):
        m=(idx==g)[None,:]&alive
        cnt[:,g]=m.sum(1)
        out[:,g]=np.where(m,x,0.0).sum(1)
    return np.divide(out,cnt,out=np.zeros_like(out),where=cnt>0)

def run_arm(alpha,regime,arch):
    sa,sb=np.sqrt(1-alpha),np.sqrt(alpha)
    shuffled=(arch=="shuffled")
    sec=sec_shuf if shuffled else sector_of
    reg=reg_shuf if shuffled else region_of
    fb_offset=offset[sec]
    # estimate feedback weights sector/region/market; flat ring separate
    ew={"stack":(0.18,0.08,0.04),"shuffled":(0.18,0.08,0.04),
        "no_sector":(0,0.08,0.04),"no_region":(0.18,0,0.04),
        "no_market":(0.18,0.08,0)}.get(arch,(0,0,0))
    tw=tuple(w/2 for w in ew)  # transfer weights total 0.15
    flat_e=0.30 if arch=="flat" else 0.0
    flat_t=0.15 if arch=="flat" else 0.0
    def policy(params,substep,history,prev):
        t=prev['t']; e=prev['e'].copy(); x=prev['x'].copy(); alive=prev['alive'].copy()
        act=active[:,t]
        tgt=sa*L[:,t]+sb*G[:,t,None]+cell_offset[None,:]
        obs=tgt+noise[:,t]
        smask=np.zeros((R,A),bool); smask[:,sensor]=act
        e=np.where(smask,e+0.5*(obs-e),e)
        if flat_e:
            e=e+flat_e*(0.5*(np.roll(e,1,1)+np.roll(e,-1,1))-e)
        if ew[0]: e=e+ew[0]*(prev['Cs'][:,sec]+fb_offset[None,:]-e)
        if ew[1]: e=e+ew[1]*(prev['Bs'][:,reg]+fb_offset[None,:]-e)
        if ew[2]: e=e+ew[2]*(prev['Ms'][:,None]+fb_offset[None,:]-e)
        report=obs[:,sensor]-offset[None,:]
        Cs=np.where(act,prev['Cs']+0.80*(report-prev['Cs']),prev['Cs'])
        Bs=prev['Bs']+0.80*(np.stack([Cs[:,:4].mean(1),Cs[:,4:].mean(1)],1)-prev['Bs'])
        Ms=prev['Ms']+0.80*(Bs.mean(1)-prev['Ms'])
        # economic dynamics
        y=1.0+0.5*tgt
        pay=0.80 if regime=="debt" else 0.85*np.maximum(y,0.0)
        mismatch=0.03*(e-tgt)**2
        transfer=np.zeros_like(x)
        if flat_t:
            xl=np.roll(x,1,1); xr=np.roll(x,-1,1)
            al=np.roll(alive,1,1); ar=np.roll(alive,-1,1)
            cnt=al.astype(float)+ar.astype(float)
            neigh=np.divide(np.where(al,xl,0.0)+np.where(ar,xr,0.0),cnt,
                            out=x.copy(),where=cnt>0)
            transfer=transfer+flat_t*(neigh-x)
        if tw[0]:
            pm=pool_means(x,alive,sec,8); transfer=transfer+tw[0]*(pm[:,sec]-x)
        if tw[1]:
            pm=pool_means(x,alive,reg,2); transfer=transfer+tw[1]*(pm[:,reg]-x)
        if tw[2]:
            pm=pool_means(x,alive,np.zeros(A,int),1); transfer=transfer+tw[2]*(pm[:,0:1]-x)
        xnew=x+(y-pay-0.10-mismatch+transfer)
        xnew=np.minimum(xnew,2.5)
        died=alive&(xnew<0)
        alive=alive&~died
        x=np.where(alive,xnew,0.0)
        score=np.where(alive,x,0.0).mean(1)
        return {'e':e,'Cs':Cs,'Bs':Bs,'Ms':Ms,'x':x,'alive':alive,
                'score':prev['score']+(score if t>=50 else 0.0),'t':t+1}
    def setter(key):
        return lambda params,substep,history,prev,inp: (key,inp[key])
    keys=['e','Cs','Bs','Ms','x','alive','score','t']
    model=Model(
        initial_state={'e':np.zeros((R,A)),'Cs':np.zeros((R,8)),
                       'Bs':np.zeros((R,2)),'Ms':np.zeros(R),
                       'x':np.full((R,A),1.2),'alive':np.ones((R,A),bool),
                       'score':np.zeros(R),'t':0},
        state_update_blocks=[{'policies':{'step':policy},
                              'variables':{k:setter(k) for k in keys}}],
        params={})
    out=Simulation(model=model,timesteps=H,runs=1).run()
    assert out[-1]['t']==H
    score=out[-1]['score']/150.0
    surv=out[-1]['alive'].mean(1)
    del out,model; gc.collect()
    return score,surv

ARMS=[("ownership","stack"),("ownership","flat"),("ownership","shuffled"),
      ("ownership","no_sector"),("ownership","no_region"),("ownership","no_market"),
      ("ownership","isolated"),("debt","stack"),("debt","flat"),("debt","isolated")]
E={}; S={}
for regime,arch in ARMS:
    key=f"{regime}_{arch}"; E[key]={}; S[key]={}
    for a in ALPHAS:
        E[key][a],S[key][a]=run_arm(a,regime,arch)
    print(key,{a:round(float(E[key][a].mean()),4) for a in ALPHAS},
          "surv1",round(float(S[key][1.0].mean()),4),flush=True)

def paired(a,b,alt="greater"):
    d=np.asarray(a,float)-np.asarray(b,float)
    p=float(stats.ttest_1samp(d,0,alternative=alt).pvalue) if np.std(d)>0 else (0.0 if (d.mean()>0)==(alt=="greater") else 1.0)
    se=np.std(d,ddof=1)/np.sqrt(len(d))
    return {"mean_diff":float(d.mean()),
            "ci95":[float(d.mean()-1.96*se),float(d.mean()+1.96*se)],"p":p}
def comp(legs):
    return {**legs,"mean_diff":min(v["mean_diff"] for v in legs.values()),
            "p":max(v["p"] for v in legs.values())}
D={a:E["ownership_stack"][a]-E["debt_stack"][a] for a in ALPHAS}
Dmean={a:float(D[a].mean()) for a in ALPHAS}
cross=None
for a0,a1 in zip(ALPHAS,ALPHAS[1:]):
    if Dmean[a0]==0: cross={"a_star":a0,"bracket":[a0,a0]}; break
    if Dmean[a0]*Dmean[a1]<0:
        cross={"a_star":float(a0+(a1-a0)*(-Dmean[a0])/(Dmean[a1]-Dmean[a0])),
               "bracket":[a0,a1]}; break
av=np.array(ALPHAS); Dmat=np.stack([D[a] for a in ALPHAS],1)
slopes=((Dmat-Dmat.mean(1,keepdims=True))*(av-av.mean())).sum(1)/((av-av.mean())**2).sum()
prim={
 "P1_endpoint_reversal":comp({
    "D0_negative":paired(-D[0.0],np.zeros(R)),
    "D1_positive":paired(D[1.0],np.zeros(R))}),
 "P2_monotone_slope":paired(slopes,np.zeros(R)),
 "P3_crossover_in_[0.1,0.7]":comp({
    "D01_negative":paired(-D[0.1],np.zeros(R)),
    "D07_positive":paired(D[0.7],np.zeros(R))}),
 "P4_architecture_global_ownership":comp({
    "stack_vs_flat":paired(E["ownership_stack"][1.0],E["ownership_flat"][1.0]),
    "stack_vs_shuffled":paired(E["ownership_stack"][1.0],E["ownership_shuffled"][1.0])}),
 "P5_ablation_global_ownership":comp({
    x:paired(E["ownership_stack"][1.0],E[f"ownership_{x}"][1.0])
    for x in ("no_sector","no_region","no_market")})}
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
    names.append(f"own-vs-debt flat a={a}"); ps.append(paired(E["ownership_flat"][a],E["debt_flat"][a])["p"])
for a in ALPHAS:
    names.append(f"stack-vs-flat ownership a={a}"); ps.append(paired(E["ownership_stack"][a],E["ownership_flat"][a])["p"])
for a in ALPHAS:
    names.append(f"stack-vs-flat debt a={a}"); ps.append(paired(E["debt_stack"][a],E["debt_flat"][a])["p"])
for a in ALPHAS:
    names.append(f"stack-vs-shuffled ownership a={a}"); ps.append(paired(E["ownership_stack"][a],E["ownership_shuffled"][a])["p"])
for x in ("no_sector","no_region","no_market"):
    names.append(f"stack-vs-{x} ownership a=0.5"); ps.append(paired(E["ownership_stack"][0.5],E[f"ownership_{x}"][0.5])["p"])
for a in (0.0,1.0):
    names.append(f"survival own-vs-debt stack a={a}"); ps.append(paired(S["ownership_stack"][a],S["debt_stack"][a])["p"])
passed=bh(ps)
summary={k:{str(a):float(E[k][a].mean()) for a in ALPHAS} for k in E}
surv={k:{str(a):float(S[k][a].mean()) for a in ALPHAS} for k in S}
out={"n":R,"horizon":H,"radcad_version":radcad.__version__,
 "alphas":ALPHAS,"summary_score":summary,"summary_survival":surv,
 "D_mean":{str(a):Dmean[a] for a in ALPHAS},
 "crossover":cross,"slope_mean":float(slopes.mean()),
 "primary":prim,
 "secondary":{"n":len(names),"bh_pass":int(sum(passed)),
              "passed":[n for n,p in zip(names,passed) if p]}}
json.dump(out,open("results24.json","w"),indent=1)
print(json.dumps({"D_mean":out["D_mean"],"crossover":cross,
                  "slope_mean":out["slope_mean"]},indent=1))
print(json.dumps(prim,indent=1))
print("secondary BH",out["secondary"]["bh_pass"],"/",out["secondary"]["n"])
