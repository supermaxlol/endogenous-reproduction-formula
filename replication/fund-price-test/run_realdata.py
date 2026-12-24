import hashlib, io, json, math, os, urllib.request
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
SYMBOLS = ["SPY","QQQ","IWM","EFA","GLD","TLT"]
START, END = "2006-01-03", "2024-12-31"
COST = 0.0005

def fetch(sym):
    # Yahoo Finance chart API, public, no credentials (Amendment 1)
    import datetime as dt
    p1=int(dt.datetime(2006,1,1,tzinfo=dt.timezone.utc).timestamp())
    p2=int(dt.datetime(2025,1,2,tzinfo=dt.timezone.utc).timestamp())
    url=(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}"
         f"?period1={p1}&period2={p2}&interval=1d&events=div,split")
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req,timeout=60) as resp:
        raw=resp.read()
    os.makedirs(os.path.join(BASE,"data"),exist_ok=True)
    with open(os.path.join(BASE,"data",sym+".json"),"wb") as f: f.write(raw)
    doc=json.loads(raw)
    res=doc["chart"]["result"][0]
    ts=res["timestamp"]
    adj=res["indicators"]["adjclose"][0]["adjclose"]
    dates=pd.to_datetime(ts,unit="s",utc=True).tz_convert("America/New_York").normalize().tz_localize(None)
    df=pd.DataFrame({"Date":dates,"Close":adj})
    return raw, df

def main():
    meta = {}
    closes = {}
    for sym in SYMBOLS:
        raw, df = fetch(sym)
        meta[sym] = {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
                     "rows_raw": int(len(df)), "columns": list(df.columns)}
        df["Date"] = pd.to_datetime(df["Date"])
        df = df[(df["Date"]>=START)&(df["Date"]<=END)].set_index("Date").sort_index()
        closes[sym] = df["Close"].astype(float)
        meta[sym]["rows_in_sample"] = int(len(df))
    px = pd.DataFrame(closes).dropna()
    px = px[(px>0).all(axis=1)]
    rets = np.log(px/px.shift(1)).dropna()
    dates = list(rets.index)
    R = rets.values  # T x A, R[t] earned on dates[t]
    T, A = R.shape

    # regime sign / run length at decision day t (uses returns up to t)
    run = np.full((T,A), np.nan)
    for a in range(A):
        csum = np.convolve(R[:,a], np.ones(60), mode="valid")  # ends at t=59..
        signs = np.sign(csum)
        cur, prev = 0, None
        for i,s in enumerate(signs):
            cur = cur+1 if s==prev and s!=0 else 1
            prev = s
            run[59+i,a] = cur
    med_run = np.nanmedian(run, axis=1)

    def halflife(variant, t, a, run_override=None):
        if variant=="fast": return 5.0
        if variant=="slow": return 60.0
        r = run[t,a] if run_override is None else run_override[t,a]
        if np.isnan(r): return 15.0
        return 3.0 if r<20 else (15.0 if r<60 else 90.0)

    def run_variant(variant, run_override=None):
        # forecast f[t,a] after seeing R[t]; position earns R[t+1]
        f = np.zeros((T,A)); pos = np.zeros((T,A))
        for a in range(A):
            cur = R[0,a]; f[0,a]=cur
            for t in range(1,T):
                h = halflife(variant,t,a,run_override)
                alpha = 1-math.exp(-math.log(2)/h)
                cur = (1-alpha)*cur + alpha*R[t,a]
                f[t,a]=cur
        pos[:-1] = np.sign(f[:-1])  # pos[t] earns R[t+1]; last unused
        gross = np.full(T, np.nan); net = np.full(T, np.nan); turn = np.full(T, np.nan)
        prev = np.zeros(A)
        for t in range(T-1):
            p = pos[t]
            g = float(np.mean(p*R[t+1]))
            to = float(np.mean(np.abs(p-prev)))
            gross[t+1]=g; turn[t+1]=to; net[t+1]=g-COST*to
            prev=p
        return net, gross, turn

    variants = {v: run_variant(v) for v in ["fast","slow","adaptive"]}
    earn_idx = np.arange(1,T)  # earning day indices
    split = int(math.floor(0.60*len(earn_idx)))
    train_idx, hold_idx = earn_idx[:split], earn_idx[split:]
    # dwell class by decision day t = earning day - 1
    def dwell_class(earn):
        m = med_run[earn-1]
        return np.where(np.isnan(m),"none",np.where(m>=60,"long",np.where(m<20,"short","middle")))
    hold_class = dwell_class(hold_idx)

    train_means = {v: float(np.nanmean(variants[v][0][train_idx])) for v in ["fast","slow"]}
    baseline = max(train_means, key=train_means.get)

    def block_boot(diff, seed):
        diff = np.asarray(diff, float); n=len(diff); B=10000; L=20
        rng = np.random.default_rng(seed)
        starts = rng.integers(0,n,size=(B, math.ceil(n/L)))
        idx = (starts[:,:,None]+np.arange(L))%n
        means = diff[idx.reshape(B,-1)[:,:n]].mean(axis=1)
        return means

    def test(diff, direction, seed):
        diff=np.asarray(diff,float); obs=float(diff.mean())
        means=block_boot(diff,seed)
        if direction=="gt": cnt=int((means<=0).sum())
        else: cnt=int((means>=0).sum())
        p=(cnt+1)/(len(means)+1)
        return {"n":int(len(diff)),"mean_bp_per_day":obs*1e4,
                "ci95_bp":[float(np.percentile(means,2.5))*1e4,float(np.percentile(means,97.5))*1e4],
                "p_one_sided":p,"p_bonferroni":min(1.0,2*p)}

    long_idx = hold_idx[hold_class=="long"]; short_idx = hold_idx[hold_class=="short"]
    p1 = test(variants["adaptive"][0][long_idx]-variants[baseline][0][long_idx],"gt",20261215)
    p2 = test(variants["slow"][0][short_idx]-variants["fast"][0][short_idx],"lt",20261217)

    # negative control: permute run lengths on decision days earning in holdout
    rng = np.random.default_rng(20261216)
    run_shuf = run.copy()
    dec_days = hold_idx-1
    perm = rng.permutation(len(dec_days))
    run_shuf[dec_days] = run[dec_days[perm]]
    shuf_net, shuf_gross, shuf_turn = run_variant("adaptive", run_override=run_shuf)
    shuf_adv_long = float(np.mean(shuf_net[long_idx]-variants[baseline][0][long_idx]))*1e4
    true_adv_long = p1["mean_bp_per_day"]

    def summ(idx):
        out={}
        for v in ["fast","slow","adaptive"]:
            net,gross,turn = variants[v]
            out[v]={"net_bp":float(np.nanmean(net[idx]))*1e4,
                    "gross_bp":float(np.nanmean(gross[idx]))*1e4,
                    "turnover":float(np.nanmean(turn[idx])),
                    "net_sd_bp":float(np.nanstd(net[idx]))*1e4}
        return out

    results = {
      "preregistration_sha256": open(os.path.join(BASE,"PREREGISTRATION_REALDATA.sha256")).read().split()[0],
      "data_meta": meta,
      "common_dates": {"n_prices": int(len(px)), "first": str(px.index[0].date()), "last": str(px.index[-1].date()),
                       "n_return_days": int(T)},
      "split": {"train_n": int(len(train_idx)), "holdout_n": int(len(hold_idx)),
                "train_last": str(dates[train_idx[-1]].date()), "holdout_first": str(dates[hold_idx[0]].date()),
                "holdout_last": str(dates[hold_idx[-1]].date())},
      "train_means_net_bp": {k:v*1e4 for k,v in train_means.items()},
      "baseline": baseline,
      "holdout_class_counts": {c:int((hold_class==c).sum()) for c in ["long","short","middle","none"]},
      "holdout_overall": summ(hold_idx),
      "holdout_long": summ(long_idx),
      "holdout_short": summ(short_idx),
      "holdout_middle": summ(hold_idx[hold_class=="middle"]),
      "P1_adaptive_minus_baseline_long": p1,
      "P2_slow_minus_fast_short": p2,
      "negative_control": {"shuffled_advantage_long_bp": shuf_adv_long,
                           "true_advantage_long_bp": true_adv_long,
                           "shuffled_net_long_bp": float(np.mean(shuf_net[long_idx]))*1e4},
      "adaptive_short_minus_baseline_bp": float(np.mean(variants["adaptive"][0][short_idx]-variants[baseline][0][short_idx]))*1e4,
      "adaptive_long_gross_minus_baseline_gross_bp": float(np.mean(variants["adaptive"][1][long_idx]-variants[baseline][1][long_idx]))*1e4,
    }
    with open(os.path.join(BASE,"results_realdata.json"),"w") as f: json.dump(results,f,indent=2)
    print(json.dumps(results,indent=2))

if __name__=="__main__":
    main()
