"""Fixed-effects models of cirrhosis deaths vs temperature anomaly (state x year x month panel)."""
import pandas as pd, numpy as np
from math import erf

def fe_ols(sub, xcol):
    """log(deaths+1) ~ exposure + state FE + year FE + month FE, cluster-robust (state) SEs via within transform."""
    y = np.log(sub.deaths.values + 1); x = sub[xcol].values.astype(float)
    groups = [sub.state_fips.values, sub.year.values, sub.month.values]
    def demean(v):
        v = v.copy().astype(float)
        for _ in range(40):
            for grp in groups:
                v = v - pd.Series(v).groupby(grp).transform('mean').values
        return v
    yd = demean(y); xd = demean(x)
    b = (xd @ yd) / (xd @ xd); resid = yd - b * xd
    st = sub.state_fips.values; meat = 0.0
    for s in np.unique(st):
        mm = st == s; meat += (xd[mm] @ resid[mm]) ** 2
    se = np.sqrt(meat / (xd @ xd) ** 2)
    z = b / se
    return dict(beta=round(float(b),5), pct_per_unit=round(float((np.exp(b)-1)*100),2),
                se=round(float(se),5), p=round(float(2*(1-0.5*(1+erf(abs(z)/np.sqrt(2))))),6), n=int(len(sub)))

def run_all(g):
    g = g.dropna(subset=['anom']).copy()
    out = {}
    for name, sub in [('all-months', g), ('JJA', g[g.month.isin([6,7,8])]), ('JJAS', g[g.month.isin([6,7,8,9])])]:
        out[name] = fe_ols(sub, 'anom')
    jul = g[g.month==7].groupby('state_fips').tempF.mean()
    hot = jul.index[jul >= jul.quantile(2/3)]
    g['hot_state'] = g.state_fips.isin(hot)
    for th in [2.5, 3.0, 4.0]:
        g[f'ext{th}'] = (g.anom >= th).astype(float)
        for nm, sub in [('all', g), ('hot', g[g.hot_state]), ('hot-JJAS', g[g.hot_state & g.month.isin([6,7,8,9])])]:
            out[f'ext>={th}F-{nm}'] = fe_ols(sub, f'ext{th}')
    return out
