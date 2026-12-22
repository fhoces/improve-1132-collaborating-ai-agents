"""How far could age and gender move the Table A2 coefficient? An approximation, not the paper's regression.

In least squares, the coefficient with controls equals the raw difference minus (slopes) x (difference in the arm means
of the controls). The arm means come from randomization_balance.csv as averages. The slopes would need age and gender
beside the ad count in both arms. They are public for human-AI people only, so human-AI slopes are used for everyone.
No person is linked to the balance file.
"""
import pandas as pd
from common import AI, HH, OUT, ols, people, read

BANDS = {"18-24": 21, "25-34": 29.5, "35-44": 39.5, "45-54": 49.5, "55-64": 59.5}
d = people()
raw, _, _, _ = ols(d.ads, d.ai)
m = read("randomization_balance.csv").groupby("treatment")[["sex_male", "age"]].mean()
p = read("participants.csv")[["participant_id", "sex", "age_band"]].merge(
    d[["participant_id", "ads"]], on="participant_id", validate="1:1")
rows = []
for top in (70, 75):
    X = pd.DataFrame({"male": (p.sex == "Male").astype(float), "age": p.age_band.map({**BANDS, "65+": top})})
    if X.isna().any().any():
        raise SystemExit("unknown age band")
    b, se, _, n = ols(p.ads, X)
    gap = m.loc[AI] - m.loc[HH]
    rows.append(dict(age_for_65_plus=top, people=n, slope_male=b[1], slope_age=b[2],
                     human_ai_with_controls=raw[1] - b[1] * gap.sex_male - b[2] * gap.age, printed_human_ai="1.954",
                     intercept_with_controls=raw[0] - b[1] * m.sex_male[HH] - b[2] * m.age[HH], printed_intercept="4.601"))
t = pd.DataFrame(rows)
t.to_csv(OUT / "demographics_approx.csv", index=False)
print(t.round(4).to_string())
