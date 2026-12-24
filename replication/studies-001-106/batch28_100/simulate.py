#!/usr/bin/env python3
import json,sys,gc,os
import numpy as np
from scipy import stats
from radcad import Model,Simulation
import radcad
from design import studies
BASE=dict(fraud_scale=1.0,capture=0.06,debt_pay=0.65,alpha=0.7,block=10,
 demand_threshold=0.8,shock_scale=1.0,mismatch_coeff=0.04,noise_sd=0.3,
 tempt_prob=0.08,price_feedback=0.1,extra_upkeep=0.025)
def run_study(cfg):
    R,H,A=cfg['R'],cfg['H'],cfg['A']; p=dict(BASE); p[cfg['param']]=cfg['value']
    block=int(p['block']); rng=np.random.default_rng(cfg['seed'])
    sector=np.arange(A)//8; region=np.arange(A)//32
    offset=np.where(np.arange(8)%2==0,0.3,-0.3); celloff=offset[sector]
    nb=int(np.ceil(H/block))
    G=np.repeat(rng.normal(0,1,(R,nb)),block,axis=1)[:,:H]
    L=np.repeat(rng.normal(0,1,(R,nb,A)),block,axis=1)[:,:H]
    fraud=np.abs(rng.normal(0,0.02*p['fraud_scale'],(R,H,A)))
    tempt=rng.random((R,H,A))<p['tempt_prob']
    noise=rng.normal(0,p['noise_sd'],(R,H,A))
    active=np.repeat(rng.random((R,nb,8))>=0.25,block,axis=1)[:,:H]
    perm=rng.permutation(A); sec_sh=np.empty(A,int); sec_sh[perm]=np.arange(A)//8; reg_sh=sec_sh//4
    sensor=np.zeros(A,bool); sensor[::8]=True
    sa,sb=np.sqrt(1-p['alpha']),np.sqrt(p['alpha'])
    def pool(x,alive,idx,n):
        out=np.zeros((R,n));cnt=np.zeros((R,n))
        for g in range(n):
            m=(idx==g)[None,:]&alive;cnt[:,g]=m.sum(1);out[:,g]=np.where(m,x,0.).sum(1)
        return np.divide(out,cnt,out=np.zeros_like(out),where=cnt>0)
    def run_arm(arm):
        c=dict(skin=1,memory=1,spot=1,brake=1,audit=1,upkeep='switch',capture=p['capture'],contest=0.75,regime='own',upstream=1,arch='stack',extra=0.0,reflex=1)
        if arm=='no_audit':c['audit']=0
        if arm=='capture_uncontested':c['contest']=0
        if arm=='debt':c['regime']='debt'
        if arm=='flat':c['arch']='flat'
        if arm=='no_memory':c['memory']=0
        if arm=='fixed_upkeep':c['upkeep']='fixed'
        if arm=='no_skin':c['skin']=0
        if arm=='no_brake':c['brake']=0
        if arm=='no_spotlight':c['spot']=0
        if arm=='willpower':c['upstream']=0
        if arm=='no_reflexive':c['reflex']=0
        if arm=='five_separate':c['extra']=p['extra_upkeep']
        if arm=='shuffled':c['arch']='shuffled'
        sec=sec_sh if c['arch']=='shuffled' else sector; reg=reg_sh if c['arch']=='shuffled' else region
        fb=offset[sec]; ew=(0.18,0.08,0.04) if c['arch'] in('stack','shuffled') else (0,0,0); tw=tuple(w/2 for w in ew)
        def policy(params,substep,history,prev):
            t=prev['t'];x=prev['x'].copy();e=prev['e'].copy();m=prev['m'].copy();alive=prev['alive'].copy();gap=prev['gap'].copy();price=prev['price'].copy()
            tgt=sa*L[:,t]+sb*G[:,t,None]+celloff[None,:]
            price=price+0.2*((1+0.3*G[:,t])-price)
            obs=tgt+noise[:,t]*(0.6 if c['spot'] else 1.4)
            sm=np.zeros((R,A),bool);sm[:,sensor]=active[:,t]
            e=np.where(sm,e+(0.5 if c['spot'] else 0.25)*(obs-e),e)
            if c['arch']=='flat':e=e+0.30*(0.5*(np.roll(e,1,1)+np.roll(e,-1,1))-e)
            if ew[0]:e=e+ew[0]*(prev['Cs'][:,sec]+fb[None,:]-e)
            if ew[1]:e=e+ew[1]*(prev['Bs'][:,reg]+fb[None,:]-e)
            if ew[2]:e=e+ew[2]*(prev['Ms'][:,None]+fb[None,:]-e)
            rep=obs[:,sensor]-offset[None,:]
            Cs=np.where(active[:,t],prev['Cs']+0.8*(rep-prev['Cs']),prev['Cs'])
            Bs=prev['Bs']+0.8*(np.stack([Cs[:,:4].mean(1),Cs[:,4:].mean(1)],1)-prev['Bs'])
            Ms=prev['Ms']+0.8*(Bs.mean(1)-prev['Ms'])
            m=0.93*m+0.07*e if c['memory'] else np.zeros_like(m)
            action=e+0.15*m
            if c['brake']:action=np.clip(action,-1.5,1.5)
            shock=tgt*p['shock_scale']*(0.75 if c['skin'] else 1.15)
            y=1+0.5*shock+(p['price_feedback']*(price[:,None]-1) if c['reflex'] else 0)
            mismatch=p['mismatch_coeff']*(action-tgt)**2
            if c['brake']:mismatch=np.minimum(mismatch,0.25)
            pay=p['debt_pay'] if c['regime']=='debt' else 0.8*np.maximum(y,0)
            gap=gap+fraud[:,t]; ac=np.zeros_like(x)
            if c['audit'] and t%10==9:gap*=0.1;ac=np.full_like(x,0.01)
            upkeep=np.where(np.abs(tgt)>p['demand_threshold'],0.03,0.002) if c['upkeep']=='switch' else np.full_like(x,0.03)
            upkeep=upkeep+c['extra']
            extract=c['capture']*(1-c['contest'])*np.where(sector[None,:]>=4,1.,0.2)
            tl=np.where(tempt[:,t],0.01 if c['upstream'] else 0.12,0)
            tr=np.zeros_like(x)
            if c['arch']=='flat':
                xl,xr=np.roll(x,1,1),np.roll(x,-1,1);al,ar=np.roll(alive,1,1),np.roll(alive,-1,1);cnt=al.astype(float)+ar.astype(float)
                neigh=np.divide(np.where(al,xl,0.)+np.where(ar,xr,0.),cnt,out=x.copy(),where=cnt>0);tr+=0.15*(neigh-x)
            if tw[0]:tr+=tw[0]*(pool(x,alive,sec,8)[:,sec]-x)
            if tw[1]:tr+=tw[1]*(pool(x,alive,reg,2)[:,reg]-x)
            if tw[2]:tr+=tw[2]*(pool(x,alive,np.zeros(A,int),1)-x)
            dx=y-pay-mismatch-0.15*gap-upkeep-extract-tl-ac+tr
            x=np.where(alive,np.clip(x+dx,-1,3.5),x);alive=alive&(x>-0.95)
            score=prev['score']
            if t>=30:
                cur=np.where(alive,np.clip(x,0,3.5),0).mean(1);score=score+(cur-score)/(t-29)
            return {'t':t+1,'x':x,'e':e,'m':m,'alive':alive,'gap':gap,'price':price,'Cs':Cs,'Bs':Bs,'Ms':Ms,'score':score}
        init={'t':0,'x':np.full((R,A),1.),'e':np.zeros((R,A)),'m':np.zeros((R,A)),'alive':np.ones((R,A),bool),'gap':np.zeros((R,A)),'price':np.ones(R),'Cs':np.zeros((R,8)),'Bs':np.zeros((R,2)),'Ms':np.zeros(R),'score':np.zeros(R)}
        setter=lambda k:(lambda params,substep,history,prev,inp:(k,inp[k]))
        model=Model(initial_state=init,state_update_blocks=[{'policies':{'step':policy},'variables':{k:setter(k) for k in init}}],params={})
        out=Simulation(model=model,timesteps=H,runs=1).run();s=np.asarray(out[-1]['score']);v=np.asarray(out[-1]['alive']).mean(1);del out,model;gc.collect();return s,v
    scores={};surv={}
    for arm in cfg['arms']:
        s,v=run_arm(arm);scores[arm]=s;surv[arm]=float(v.mean())
    def contrast(a,b):
        d=scores[a]-scores[b]
        if np.allclose(d,0):return 0.0,[0.,0.],1.0
        p=float(stats.ttest_rel(scores[a],scores[b]).pvalue);se=d.std(ddof=1)/np.sqrt(len(d))
        return float(d.mean()),[float(d.mean()-1.96*se),float(d.mean()+1.96*se)],p
    d,ci,p=contrast('full',cfg['comparator']);adj=min(1,p*3)
    d2,ci2,p2=contrast('full','shuffled');adj2=min(1,p2*3)
    return dict(cfg,radcad_version=radcad.__version__,scores={k:float(v.mean()) for k,v in scores.items()},survival=surv,
      primary_diff=d,primary_ci95=ci,primary_p=p,primary_p_adj=adj,confirmed=bool(d>0 and adj<0.05),
      shuffled_diff=d2,shuffled_ci95=ci2,shuffled_p=p2,shuffled_p_adj=adj2)
if __name__=="__main__":
    lo,hi=int(sys.argv[1]),int(sys.argv[2]);allcfg={s['study']:s for s in studies()};res=[]
    for i in range(lo,hi+1):
        r=run_study(allcfg[i]);res.append(r);print(i,r['theme'],r['param'],r['value'],'diff',round(r['primary_diff'],4),'adjp',r['primary_p_adj'],'conf',r['confirmed'],flush=True)
        json.dump(res,open(f'results_{lo}_{hi}.json','w'),indent=2)
