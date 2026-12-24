#!/usr/bin/env python3
"""Study 13 regime kernel comparison. See PREREGISTRATION_13.md."""
import itertools, json
import numpy as np
from scipy import stats
KG=np.linspace(2,20,41); BG=np.linspace(0,10,41)
def retained(regime,A,K,alpha,c,depr,wage_mult):
    Y=A*2.2*np.sqrt(K)
    if regime=="ownership":
        dist=alpha*np.maximum(Y-c,0.0); return (Y-c)-dist,1.0
    if regime=="debt":
        Y0=2.2*np.sqrt(10.0); D=alpha*max(Y0-c,0.0); return Y-c-D,1.0
    # wage: w calibrated so baseline retained equals ownership baseline
    Y0=2.2*np.sqrt(10.0); base=(Y0-c)-alpha*max(Y0-c,0.0)
    w=base+c
    return w*A*wage_mult-c,0.5
def kernel(regime,scenario,alpha,c,depr):
    if scenario=="stable": As=[0.92,1.08]; wm=1.0; dep=depr
    elif scenario=="volatile": As=[0.45,1.55]; wm=1.0; dep=depr
    elif scenario=="automation": As=[0.45,1.55]; wm=0.55; dep=depr
    else: As=[0.45,1.55]; wm=1.0; dep=0.14  # high_maintenance
    V=np.ones((len(KG),len(BG)),bool)
    # investment choices as fractions of available retained+buffer headroom
    fracs=np.array([0,0.25,0.5,0.75,1.0])
    for _ in range(60):
        newV=np.zeros_like(V)
        for i,K in enumerate(KG):
            # retained per A (scalar in K)
            rets=[retained(regime,A,K,alpha,c,dep,wm) for A in As]
            for j,B in enumerate(BG):
                ok=False
                # available to invest cannot exceed B+min retained (worst A)
                avail=B+min(r for r,_ in rets)
                if avail<0: continue
                for f in fracs:
                    inv=f*max(avail,0.0)
                    good=True
                    for r,eff in rets:
                        Kp=(1-dep)*K+eff*inv
                        Bp=min(B+r-inv,10.0)
                        if Bp<-1e-9 or Kp<2-1e-9: good=False; break
                        ki=int(np.argmin(np.abs(KG-Kp))); bi=int(np.argmin(np.abs(BG-max(Bp,0.0))))
                        if not V[ki,bi]: good=False; break
                    if good: ok=True; break
                newV[i,j]=ok
        if np.array_equal(newV,V): V=newV; break
        V=newV
    return V
def min_buffer(V,Ktarget=10.0):
    i=int(np.argmin(np.abs(KG-Ktarget))); idx=np.where(V[i])[0]
    return float(BG[idx[0]]) if len(idx) else None
def sign_test(diffs):
    d=np.array([x for x in diffs if abs(x)>1e-12],float)
    if len(d)==0: return {"n_nonzero":0,"positive":0,"p":1.0,"median":0.0}
    k=int(np.sum(d>0)); p=float(stats.binomtest(k,len(d),0.5,alternative="greater").pvalue)
    return {"n_nonzero":int(len(d)),"positive":k,"p":p,"median":float(np.median(diffs))}
def bh(pvals,q=0.05):
    p=np.asarray(pvals); order=np.argsort(p); ranked=p[order]
    thresh=q*(np.arange(1,len(p)+1))/len(p); passed=np.zeros(len(p),bool)
    below=ranked<=thresh
    if below.any():
        kk=np.max(np.where(below)[0]); passed[order[:kk+1]]=True
    return passed.tolist()
def main():
    regimes=["ownership","debt","wage"]
    scenarios=["stable","volatile","automation","high_maintenance"]
    cells=list(itertools.product([0.3,0.45,0.6],[1.0,1.2,1.4],[0.06,0.08,0.10]))
    sizes={}; buffers={}
    for sc in scenarios:
        for rg in regimes:
            sizes[(sc,rg)]=[]; buffers[(sc,rg)]=[]
            for alpha,c,depr in cells:
                V=kernel(rg,sc,alpha,c,depr)
                sizes[(sc,rg)].append(float(np.mean(V)))
                buffers[(sc,rg)].append(min_buffer(V))
    out={"grid":[len(KG),len(BG)],"sensitivity_cells":len(cells),"kernel_size_median":{},"kernel_size_by_cell":{},"min_buffer_K10_median":{},"primary":{},"secondary":{}}
    for sc in scenarios:
        for rg in regimes:
            out["kernel_size_median"][f"{sc}:{rg}"]=float(np.median(sizes[(sc,rg)]))
            out["kernel_size_by_cell"][f"{sc}:{rg}"]=sizes[(sc,rg)]
            bb=[b for b in buffers[(sc,rg)] if b is not None]
            out["min_buffer_K10_median"][f"{sc}:{rg}"]=float(np.median(bb)) if bb else None
    def diff(sc,a,b): return [x-y for x,y in zip(sizes[(sc,a)],sizes[(sc,b)])]
    prim={}
    prim["P1_volatile_ownership_gt_debt"]=sign_test(diff("volatile","ownership","debt"))
    prim["P2_automation_ownership_gt_wage"]=sign_test(diff("automation","ownership","wage"))
    prim["P3_stable_debt_ge_ownership"]=sign_test(diff("stable","debt","ownership"))
    # P4 buffer lower ownership: paired diff debt-ownership where both exist
    bd=[(d-o) for d,o in zip(buffers[("volatile","debt")],buffers[("volatile","ownership")])
        if d is not None and o is not None]
    prim["P4_volatile_buffer_ownership_lower"]=sign_test(bd)
    prim["P4_volatile_buffer_ownership_lower"]["cells_both_exist"]=len(bd)
    p5=all(np.median(sizes[("high_maintenance",rg)])<np.median(sizes[("volatile",rg)]) for rg in regimes)
    prim["P5_high_maintenance_shrinks_all"]={"exact":bool(p5),"p":0.0 if p5 else 1.0,
        "median":float(np.median([np.median(sizes[("volatile",rg)])-np.median(sizes[("high_maintenance",rg)]) for rg in regimes]))}
    for k,v in prim.items():
        v["p_bonferroni"]=min(1.0,v["p"]*5)
        v["confirmed"]=bool(v["p_bonferroni"]<0.05 and v.get("median",0)>0) if k!="P3_stable_debt_ge_ownership" else bool(v["median"]>=0 and v["p_bonferroni"]<0.05)
    # P3 registered as >= : tie-heavy outcome with median>=0 but sign test weak is reported honestly via confirmed flag above
    out["primary"]=prim
    sec={}
    for sc in scenarios:
        for a,b in itertools.permutations(regimes,2):
            sec[f"{sc}:{a}_gt_{b}"]=sign_test(diff(sc,a,b))
    keys=list(sec); passed=bh([sec[k]["p"] for k in keys])
    for k,ps in zip(keys,passed): sec[k]["bh_pass"]=bool(ps)
    out["secondary"]=sec; out["secondary_pass"]=int(sum(passed)); out["secondary_total"]=len(keys)
    with open("results13.json","w") as f: json.dump(out,f,indent=1)
    print(json.dumps({k:out[k] for k in ("kernel_size_median","min_buffer_K10_median","primary")},indent=1))
    print("secondary BH pass",out["secondary_pass"],"/",out["secondary_total"])
if __name__=="__main__": main()
