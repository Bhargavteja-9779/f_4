#!/usr/bin/env python3
"""Compute D.3 timeline statistics for every CSV in journal_selection/timeline_samples/."""
import glob, json, os
import numpy as np, pandas as pd
res = {}
for f in sorted(glob.glob("journal_selection/timeline_samples/*.csv")):
    df = pd.read_csv(f); x = df["days_sub_to_acc"].astype(float).values
    res[os.path.basename(f)[:-4]] = dict(n=int(len(x)), median=float(np.median(x)), q1=float(np.percentile(x,25)), q3=float(np.percentile(x,75)),
        p10=float(np.percentile(x,10)), p90=float(np.percentile(x,90)), share_le50=float((x<=50).mean()), share_le70=float((x<=70).mean()),
        median_acc_to_pub=float(pd.to_numeric(df["days_acc_to_pub"],errors="coerce").median()),
        pub_range=[str(df["published"].min()), str(df["published"].max())])
json.dump(res, open("journal_selection/timeline_stats.json","w"), indent=1)
for k,v in res.items(): print(f"{k:28s} n={v['n']:3d} med={v['median']:.0f} IQR=[{v['q1']:.0f},{v['q3']:.0f}] p10-90=[{v['p10']:.0f},{v['p90']:.0f}] <=50:{v['share_le50']:.2f} <=70:{v['share_le70']:.2f}")
