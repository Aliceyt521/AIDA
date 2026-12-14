import numpy as np
import pandas as pd

def rank(x):
    x = x.replace([np.inf, -np.inf], np.nan)
    if x.count() < 30:
        return x * np.nan
    return x.clip(x.quantile(.01), x.quantile(.99)).rank(pct=True)

def AIDA(g):
    g = g.copy()

    g["M"] = rank(g.mom2_rebuilt)
    g["X"] = rank(g.max5_rebuilt)
    g["C"] = rank(g.continuity21_rebuilt)
    g["A"] = rank(g.abturn_rebuilt)

    z = g[["C", "X"]].dropna()
    if len(z) < 30:
        return g.iloc[:0]

    X = np.c_[np.ones(len(z)), z.X]
    e = z.C - X @ np.linalg.lstsq(X, z.C, rcond=None)[0]
    g["C_res"] = e.rank(pct=True)

    s = g[
        (g.C_res >= .5) & (g.A < .5)
        & g.M.notna() & (g.ME > 0)
        & g.eligible_independent.fillna(False)
        & (g.latest_daily_date_used <= g.date)
    ]

    if len(s) < 30:
        return g.iloc[:0]

    s = s.sort_values(["M", "permno"]).head(int(len(s)*.1)).copy()
    s["signed_weight"] = -s.ME / s.ME.sum()
    s["holding_month"] = s["month"] + 1
    return s

H = pd.concat([AIDA(g) for _, g in P.groupby("month")])
R_AIDA = 2 * R_SP500 - R_short_basket
