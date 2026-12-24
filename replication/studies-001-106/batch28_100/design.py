import json, hashlib, os
THEMES=[
 ("audit_fraud","fraud_scale",[0.5,1,1.5,2,3,0.25,4],"no_audit","full audit beats no audit"),
 ("capture_contest","capture",[0.02,0.04,0.06,0.09,0.12,0.03,0.15],"capture_uncontested","contested capture beats uncontested"),
 ("ownership_debt","debt_pay",[0.5,0.55,0.6,0.65,0.7,0.45,0.75],"debt","ownership beats debt"),
 ("nested_flat_global","alpha",[0,0.1,0.2,0.35,0.5,0.7,0.9],"flat","nested beats flat"),
 ("memory_dwell","block",[2,5,10,20,40,60,120],"no_memory","decaying memory beats no memory"),
 ("switchable_upkeep","demand_threshold",[1.2,1.0,0.8,0.6,0.4,1.4,0.2],"fixed_upkeep","switchable upkeep beats fixed"),
 ("skin_shock","shock_scale",[0.7,0.9,1.1,1.3,1.5,0.5,1.8],"no_skin","skin beats no skin"),
 ("brake_volatility","mismatch_coeff",[0.01,0.02,0.04,0.07,0.1,0.005,0.15],"no_brake","brake beats no brake"),
 ("spotlight_noise","noise_sd",[0.1,0.3,0.5,0.8,1.1,0.05,1.5],"no_spotlight","spotlight beats no spotlight"),
 ("upstream_temptation","tempt_prob",[0.02,0.05,0.08,0.12,0.18,0.01,0.25],"willpower","upstream redesign beats willpower"),
 ("reflexive_price","price_feedback",[0,0.05,0.1,0.2,0.35,0.5,-0.1],"no_reflexive","reflexive price feedback beats none"),
 ("sparse_five","extra_upkeep",[0.005,0.01,0.025,0.04,0.06,0.002,0.09],"five_separate","sparse beats five separate"),
]
def studies():
    out=[]
    for i in range(28,101):
        k=i-28; theme,param,vals,comp,pred=THEMES[k%12]; level=k//12
        out.append(dict(study=i,theme=theme,param=param,value=vals[level],level=level,
            comparator=comp,prediction=pred,seed=20272000+i,R=240,H=120,A=64,
            arms=["full",comp,"shuffled"],primary="full minus comparator > 0",
            multiplicity="Bonferroni across 3 contrasts per study; BH FDR across batch secondaries",
            outcome="mean clipped buffer dead=0 steps 30-120 net costs"))
    return out
if __name__=="__main__":
    s=studies(); txt=json.dumps(s,indent=2)
    open(os.path.join(os.path.dirname(__file__),"PREREGISTRATION_28_100.json"),"w").write(txt)
    h=hashlib.sha256(txt.encode()).hexdigest()
    open(os.path.join(os.path.dirname(__file__),"PREREGISTRATION_28_100.sha256"),"w").write(h+"\n")
    print(len(s),h)
