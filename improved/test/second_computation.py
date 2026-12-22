"""The individual column of Table A2 a second way: statsmodels, and the two-sample formula with no regression."""
import sys
from pathlib import Path
import numpy as np
import statsmodels.api as sm
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "code"))
from common import AI, HH, ols, people

d = people()
b, se, p, n = ols(d.ads, d.ai)
m = sm.OLS(d.ads, sm.add_constant(d.ai)).fit(cov_type="HC1")
assert np.allclose(b, m.params) and np.allclose(se, m.bse)
for kind in ("HC0", "HC2", "HC3"):
    assert np.allclose(ols(d.ads, d.ai, kind)[1], sm.OLS(d.ads, sm.add_constant(d.ai)).fit(cov_type=kind).bse)
assert np.allclose(ols(d.ads, d.ai, "equal")[1], sm.OLS(d.ads, sm.add_constant(d.ai)).fit().bse)
a, h = d.ads[d.treatment == AI], d.ads[d.treatment == HH]
f = n / (n - 2)
se_h = np.sqrt(f * h.var(ddof=0) / len(h))
se_d = np.sqrt(f * (h.var(ddof=0) / len(h) + a.var(ddof=0) / len(a)))
assert np.allclose([h.mean(), a.mean() - h.mean(), se_h, se_d], [b[0], b[1], se[0], se[1]])
print("PASS second computation: statsmodels and the two-sample formula give the same coefficients and errors")
