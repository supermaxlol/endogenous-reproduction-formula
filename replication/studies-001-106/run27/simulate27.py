#!/usr/bin/env python3
"""Study 27 integrated nested model, radCAD. See PREREGISTRATION_27.md."""
import json, gc
import numpy as np
from scipy import stats
from radcad import Model, Simulation
import radcad

R,A,H=400,64,200
rng=np.random.default_rng(20271227)
sector_of=np.arange(A)//8; region_of=np.arange(A)//32
offset=np.where(np.arange(8)%2==0,0.3,-0.3); cell_offset=offset[sector_of]
blocks=H//10
G=np.repeat(rng.normal(0,1,(R,blocks)),10,axis=1)
L=np.repeat(rng.normal(0,1,(R,blocks,A)),10,axis=1)
fraud=np.abs(rng.normal(0,0.02,(R,H,A)))
tempt=rng.random((R,H,A))<0.08
noise=rng.normal(0,0.3,(R,H,A))
active=np.repeat(rng.random((R,blocks,8))>=0.25,10,axis=1)
perm=rng.permutation(A); sec_shuf=np.empty(A,int); sec_shuf[perm]=np.arange(A)//8
reg_shuf=sec_shuf//4
sensor=np.zeros(A,bool); sensor[::8]=True
ALPHA=0.7; sa,sb=np.sqrt(1-ALPHA),np.sqrt(ALPHA)

def pool(x,alive,idx,n):
    out=np.zeros((R,n)); cnt=np.zeros((R,n))
    for g in range(n):
        m=(idx==g)[None,:]&alive; cnt[:,g]=m.sum(1); out[:,g]=np.where(m,x,0.).sum(1)
    return np.divide(out,cnt,out=np.zeros_like(out),where=cnt>0)

def run_arm(arm):
    cfg=dict(skin=1,memory='decay',spot=1,brake=1,watcher=1,audit=1,
             upkeep='switch',capture=0.0,contest=0.0,regime='own',
             upstream=1,arch='stack',extra=0.0)
    if arm=='flat': cfg['arch']='flat'
    if arm=='shuffled': cfg['arch']='shuffled'
    if arm=='isolated': cfg['arch']='isolated'
    if arm=='no_skin': cfg['skin']=0
    if arm=='no_memory': cfg['memory']='none'
    if arm=='permanent_memory': cfg['memory']='perm'
    if arm=='no_spotlight': cfg['spot']=0
    if arm=='no_brake': cfg['brake']=0
    if arm=='no_watcher': cfg['watcher']=0; cfg['audit']=0
    if arm=='no_audit': cfg['audit']=0
    if arm=='fixed_upkeep': cfg['upkeep']='fixed'
    if arm=='capture_uncontested': cfg['capture']=0.06
    if arm=='capture_contested': cfg['capture']=0.06; cfg['contest']=0.75
    if arm=='debt': cfg['regime']='debt'
    if arm=='willpower': cfg['upstream']=0
    if arm=='five_separate': cfg['extra']=0.025
    sec=sec_shuf if cfg['arch']=='shuffled' else sector_of
    reg=reg_shuf if cfg['arch']=='shuffled' else region_of
    fb=offset[sec]
    ew=(0.18,0.08,0.04) if cfg['arch'] in('stack','shuffled') else (0,0,0)
    tw=tuple(w/2 for w in ew)
    def policy(params,substep,history,prev):
        t=prev['t']; x=prev['x'].copy(); e=prev['e'].copy(); m=prev['m'].copy()
        alive=prev['alive'].copy(); gap=prev['gap'].copy(); price=prev['price'].copy()
        act=active[:,t]
        tgt=sa*L[:,t]+sb*G[:,t,None]+cell_offset[None,:]
        # reflexive price: broadcast mean demand, feeds back into output
        price=price+0.2*((1.0+0.3*G[:,t])-price)
        obs=tgt+noise[:,t]*(0.6 if cfg['spot'] else 1.4)
        smask=np.zeros((R,A),bool); smask[:,sensor]=act
        gain=0.5 if cfg['spot'] else 0.25
        e=np.where(smask,e+gain*(obs-e),e)
        if cfg['arch']=='flat':
            e=e+0.30*(0.5*(np.roll(e,1,1)+np.roll(e,-1,1))-e)
        if ew[0]: e=e+ew[0]*(prev['Cs'][:,sec]+fb[None,:]-e)
        if ew[1]: e=e+ew[1]*(prev['Bs'][:,reg]+fb[None,:]-e)
        if ew[2]: e=e+ew[2]*(prev['Ms'][:,None]+fb[None,:]-e)
        report=obs[:,sensor]-offset[None,:]
        Cs=np.where(act,prev['Cs']+0.80*(report-prev['Cs']),prev['Cs'])
        Bs=prev['Bs']+0.80*(np.stack([Cs[:,:4].mean(1),Cs[:,4:].mean(1)],1)-prev['Bs'])
        Ms=prev['Ms']+0.80*(Bs.mean(1)-prev['Ms'])
        # memory with forgetting / permanent / none
        if cfg['memory']=='decay': m=0.93*m+0.07*e
        elif cfg['memory']=='perm': m=np.where(t==0,e,m) if t>0 else e.copy()
        else: m=np.zeros_like(m)
        action=e+0.15*m
        if cfg['brake']: action=np.clip(action,-1.5,1.5)
        shock=tgt*(0.75 if cfg['skin'] else 1.15)
        y=1.0+0.5*shock+0.10*(price[:,None]-1.0)
        mismatch=0.04*(action-tgt)**2
        if cfg['brake']: mismatch=np.minimum(mismatch,0.25)
        pay=0.65 if cfg['regime']=='debt' else 0.80*np.maximum(y,0.0)
        # ledger detachment and audit remedy
        gap=gap+fraud[:,t]
        audit_cost=np.zeros_like(x)
        if cfg['audit'] and t%10==9:
            gap=gap*0.1; audit_cost=np.full_like(x,0.01)
        gap_loss=0.15*gap
        # upkeep switchable vs fixed; five-separate standing extra
        demand=np.abs(tgt)>0.8
        if cfg['upkeep']=='switch': upkeep=np.where(demand,0.03,0.002)
        else: upkeep=np.full_like(x,0.03)
        upkeep=upkeep+cfg['extra']
        # capture extraction, contestability restores most
        extract=cfg['capture']*(1-cfg['contest'])*np.where(sector_of[None,:]>=4,1.0,0.2)
        # upstream redesign vs willpower per temptation event
        if cfg['upstream']:
            tempt_loss=np.where(tempt[:,t],0.01,0.0)
        else:
            tempt_loss=np.where(tempt[:,t],0.12,0.0)
        transfer=np.zeros_like(x)
        if cfg['arch']=='flat':
            xl,xr=np.roll(x,1,1),np.roll(x,-1,1)
            al,ar=np.roll(alive,1,1),np.roll(alive,-1,1)
            cnt=al.astype(float)+ar.astype(float)
            neigh=np.divide(np.where(al,xl,0.)+np.where(ar,xr,0.),cnt,out=x.copy(),where=cnt>0)
            transfer=transfer+0.15*(neigh-x)
        if tw[0]: transfer=transfer+tw[0]*(pool(x,alive,sec,8)[:,sec]-x)
        if tw[1]: transfer=transfer+tw[1]*(pool(x,alive,reg,2)[:,reg]-x)
        if tw[2]: transfer=transfer+tw[2]*(pool(x,alive,np.zeros(A,int),1)-x)
        dx=(y-pay-mismatch-gap_loss-upkeep-extract-tempt_loss-audit_cost+transfer)
        x=np.where(alive,np.clip(x+dx,-1.0,3.5),x)
        alive=alive&(x>-0.95)
        score=np.where(alive,np.clip(x,0,3.5),0.0).mean(1) if t>=50 else prev['score']
        # accumulate running mean over steps 50..199
        if t>=50:
            n=t-49; score=prev['score']+(np.where(alive,np.clip(x,0,3.5),0.0).mean(1)-prev['score'])/n
        return {'t':t+1,'x':x,'e':e,'m':m,'alive':alive,'gap':gap,'price':price,
                'Cs':Cs,'Bs':Bs,'Ms':Ms,'score':score}
    init={'t':0,'x':np.full((R,A),1.0),'e':np.zeros((R,A)),'m':np.zeros((R,A)),
          'alive':np.ones((R,A),bool),'gap':np.zeros((R,A)),'price':np.ones(R),
          'Cs':np.zeros((R,8)),'Bs':np.zeros((R,2)),'Ms':np.zeros(R),'score':np.zeros(R)}
    def setter(key):
        return lambda params,substep,history,prev,inp: (key,inp[key])
    keys=list(init.keys())
    model=Model(initial_state=init,state_update_blocks=[{'policies':{'step':policy},'variables':{k:setter(k) for k in keys}}],params={})
    out=Simulation(model=model,timesteps=H,runs=1).run()
    assert out[-1]['t']==H
    score=np.asarray(out[-1]['score']); alive=np.asarray(out[-1]['alive'])
    del out,model; gc.collect()
    return score, alive.mean(1)

ARMS=['full','flat','shuffled','no_skin','no_memory','permanent_memory','no_spotlight',
'no_brake','no_watcher','fixed_upkeep','no_audit','capture_uncontested','capture_contested',
'debt','willpower','five_separate','isolated']
scores={}; surv={}
for arm in ARMS:
    s,v=run_arm(arm); scores[arm]=s; surv[arm]=float(v.mean()); gc.collect()
    print(arm,round(float(s.mean()),4),round(surv[arm],4),flush=True)

def contrast(a,b):
    d=scores[a]-scores[b]; n=len(d)
    if np.allclose(d,0): return float(d.mean()),[float(d.mean())]*2,1.0
    tt=stats.ttest_rel(scores[a],scores[b]); p=float(tt.pvalue)
    se=d.std(ddof=1)/np.sqrt(n); ci=[float(d.mean()-1.96*se),float(d.mean()+1.96*se)]
    return float(d.mean()),ci,p

primary=[('P1','full','flat'),('P2','full','no_audit'),('P3','full','fixed_upkeep'),
('P4','capture_contested','capture_uncontested'),('P5','full','debt'),('P6','full','five_separate')]
out={'radcad_version':radcad.__version__,'scores':{k:float(v.mean()) for k,v in scores.items()},
'survival':surv,'primary':{},'secondary':{}}
for name,a,b in primary:
    d,ci,p=contrast(a,b); adj=min(1.0,p*len(primary))
    out['primary'][name]={'a':a,'b':b,'diff':d,'ci95':ci,'p':p,'p_adj':adj,'confirmed':bool(d>0 and adj<0.05)}
sec=[]
for arm in ARMS:
    if arm=='full': continue
    d,ci,p=contrast('full',arm); sec.append((arm,d,ci,p))
sec_sorted=sorted(sec,key=lambda z:z[3]); m=len(sec_sorted); passed=0
for i,(arm,d,ci,p) in enumerate(sec_sorted,1):
    bh=p*m/i; ok=bh<0.05; passed+=ok
    out['secondary'][arm]={'diff_full_minus':d,'ci95':ci,'p':p,'bh_q':float(min(1,bh)),'fdr_pass':bool(ok)}
out['secondary_fdr_pass']=passed; out['secondary_total']=m
json.dump(out,open('results27.json','w'),indent=2)
print(json.dumps(out,indent=2))
