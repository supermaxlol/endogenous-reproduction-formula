#!/usr/bin/env python3
"""Study 14 capture/contestability kernel. See PREREGISTRATION_14.md."""
import itertools, json
import numpy as np
from scipy import stats
KG=np.linspace(4,20,41); BG=np.linspace(0,8,41)
K2,B2=np.meshgrid(KG,BG,indexing='ij')
def kernel(scenario,tau,q,alpha,c,depr):
    As=[0.92,1.08] if scenario=="stable" else [0.55,1.45]
    rets=[]
    for A in As:
        Y=A*0.95*np.sqrt(KG); surplus=np.maximum(Y-c,0.0)
        retained=(Y-c)-alpha*surplus
        retained=retained*(1-tau*(1-0.8*q))-0.04*q
        rets.append(retained[:,None]*np.ones((1,len(BG))))
    avail=B2+np.minimum(rets[0],rets[1])
    V=np.ones_like(K2,dtype=bool)
    for _ in range(60):
        newV=np.zeros_like(V)
        for f in [0,0.25,0.5,0.75,1.0]:
            inv=f*np.maximum(avail,0.0)
            ok=(avail>=0)
            for r in rets:
                Kp=(1-depr)*K2+inv; Bp=np.minimum(B2+r-inv,8.0)
                ki=np.clip(np.round((Kp-4)/16*40).astype(int),0,40)
                bi=np.clip(np.round(np.maximum(Bp,0)/8*40).astype(int),0,40)
                ok &= (Bp>=-1e-9)&(Kp>=4-1e-9)&V[ki,bi]
            newV|=ok
        if np.array_equal(newV,V): V=newV; break
        V=newV
    return V
def min_buffer(V):
    i=int(np.argmin(np.abs(KG-10))); idx=np.where(V[i])[0]
    return float(BG[idx[0]]) if len(idx) else None
def sign_test(diffs):
    d=np.array([x for x in diffs if abs(x)>1e-12],float)
    if len(d)==0: return {"n_nonzero":0,"positive":0,"p":1.0,"median":float(np.median(diffs))}
    k=int(np.sum(d>0))
    return {"n_nonzero":int(len(d)),"positive":k,
      "p":float(stats.binomtest(k,len(d),0.5,alternative="greater").pvalue),
      "median":float(np.median(diffs)),"mean":float(np.mean(diffs))}
def bh(pvals,q=0.05):
    p=np.asarray(pvals,float); order=np.argsort(p); ranked=p[order]
    thresh=q*(np.arange(1,len(p)+1))/len(p); passed=np.zeros(len(p),bool)
    below=ranked<=thresh
    if below.any():
        kk=np.max(np.where(below)[0]); passed[order[:kk+1]]=True
    return passed.tolist()
def main():
    cells=list(itertools.product([0.3,0.45,0.6],[1.0,1.2,1.4],[0.06,0.08,0.10]))
    sizes={}; buffers={}
    for sc in ["stable","volatile"]:
        for tau in [0,0.15,0.30,0.45]:
            for q in [0,0.5,1]:
                key=f"{sc}:tau{tau}:q{q}"; sizes[key]=[]; buffers[key]=[]
                for alpha,c,depr in cells:
                    V=kernel(sc,tau,q,alpha,c,depr)
                    sizes[key].append(float(np.mean(V))); buffers[key].append(min_buffer(V))
    def diff(a,b): return [x-y for x,y in zip(sizes[a],sizes[b])]
    prim={}
    prim["P1_capture_shrinks_volatile"]=sign_test(diff("volatile:tau0:q0","volatile:tau0.3:q0"))
    prim["P2_contestability_restores"]=sign_test(diff("volatile:tau0.3:q1","volatile:tau0.3:q0"))
    prim["P3_partial_restoration_only"]=sign_test(diff("volatile:tau0:q0","volatile:tau0.3:q1"))
    shrink_v=np.array(diff("volatile:tau0:q0","volatile:tau0.3:q0"))
    shrink_s=np.array(diff("stable:tau0:q0","stable:tau0.3:q0"))
    prim["P4_shrinkage_larger_volatile"]=sign_test(list(shrink_v-shrink_s))
    bd=[(b-a) for a,b in zip(buffers["volatile:tau0:q0"],buffers["volatile:tau0.3:q0"])
        if a is not None and b is not None]
    prim["P5_min_buffer_rises"]=sign_test(bd); prim["P5_min_buffer_rises"]["cells_both_exist"]=len(bd)
    for v in prim.values():
        v["p_bonferroni"]=min(1.0,v["p"]*5)
        v["confirmed"]=bool(v["p_bonferroni"]<0.05 and v["median"]>0)
    sec_names=[]; sec_p=[]
    keys=list(sizes)
    for a,b in itertools.combinations(keys,2):
        sec_names.append(f"{a} vs {b}"); sec_p.append(sign_test(diff(a,b))["p"])
    passed=bh(sec_p)
    out={"cells":len(cells),
      "kernel_median":{k:float(np.median(v)) for k,v in sizes.items()},
      "kernel_by_cell":sizes,
      "min_buffer_median":{k:(float(np.median([x for x in v if x is not None])) if any(x is not None for x in v) else None) for k,v in buffers.items()},
      "primary":prim,
      "secondary":{"n":len(sec_names),"bh_pass":int(sum(passed)),
        "passed":[n for n,p in zip(sec_names,passed) if p]}}
    json.dump(out,open("results14.json","w"),indent=1)
    print(json.dumps({k:out[k] for k in ["kernel_median","min_buffer_median","primary"]},indent=1))
    print("secondary BH pass",out["secondary"]["bh_pass"],"/",out["secondary"]["n"])
if __name__=="__main__": main()
