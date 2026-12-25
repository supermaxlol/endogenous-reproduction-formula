"""Unplanned check, written after the result was seen: lender and county
standard errors from a formula (AUC influence values summed by group),
with no resampling. Usage: crosscheck_unplanned.py REPO DATA_DIR 104|F8
"""
import importlib.util, sys, json, numpy as np
from scipy.stats import rankdata, t as T
R,DATA,key=sys.argv[1:4]
sp=importlib.util.spec_from_file_location('g',R+'/replication/mortgage-grouped-check/hmda_grouped_check.py'); g=importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
d=g.original_fit(R,key,[f"{DATA}/{f}" for f in g.TESTS[key]['files']])
y=np.asarray(d['y'],float)
def infl(ix,p):
    p=p[ix]; yy=y[ix]; out=np.zeros(len(y)); r=rankdata(p); pos=yy==1; P,N=pos.sum(),(~pos).sum()
    rp=rankdata(p[pos]); rn=rankdata(p[~pos]); a=(r[pos].sum()-P*(P+1)/2)/(P*N)
    v=np.empty(len(ix)); v[pos]=((r[pos]-rp)/N-a)/P; v[~pos]=((1-(r[~pos]-rn)/P)-a)/N
    out[ix]=v; return out,a
G=np.flatnonzero(d['stratum']=='global'); L=np.flatnonzero(d['stratum']=='local')
gn,a1=infl(G,d['nested']); gf,a2=infl(G,d['flat']); ln,a3=infl(L,d['nested']); lf,a4=infl(L,d['flat'])
terms={'crossover':(gn-gf)-(ln-lf),'global_auc':gn-gf,'local_auc':lf-ln}
for t,v in terms.items():
    o=[]
    for c in (None,'lender','county'):
        s=v if c is None else np.bincount(np.unique(d[c],return_inverse=True)[1].ravel(),v)
        o.append(round(float(np.sqrt((s**2).sum())),4))
    print(key,t,'row/lender/county',o)
print(key,'crossover',round((a1-a2)-(a3-a4),6))
