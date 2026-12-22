"""Table A2 of the paper (PDF page 52): ads submitted, on a human-AI indicator."""
import pandas as pd
from common import AI, HH, OUT, PRINTED_HH_TEAMS, ols, people, stars

d = people()
rows = []


def add(column, row, printed, ours, note=""):
    rows.append(dict(column=column, row=row, printed=printed, ours=ours, note=note))


# Individual column, no demographics
b, se, p, n = ols(d.ads, d.ai, "HC1")
c = "Individual, no demographics"
add(c, "Intercept", "3.850", b[0])
add(c, "Intercept, standard error", "0.129", se[0])
add(c, "Intercept, stars", "***", stars(p[0]))
add(c, "Human-AI", "1.925", b[1])
add(c, "Human-AI, standard error", "0.197", se[1])
add(c, "Human-AI, stars", "***", stars(p[1]))
add(c, "Observations", "2234", n)
add("Headline, side check", "Human-AI mean", "5.775", b[0] + b[1], "printed value is the sum of the two printed cells")
add("Headline", "Percent more ads per worker", "50", 100 * b[1] / b[0], "printed in the abstract, no table cell")

# Team column: a human-AI team has one person, so its ads are that person's ads.
hh_total = d.loc[d.treatment == HH, "ads"].sum()
ai = d.loc[d.treatment == AI, "ads"]
hh_mean = hh_total / PRINTED_HH_TEAMS
c = "Team"
team = "the 493 human-human teams are taken from the paper"
add(c, "Intercept", "7.623", hh_mean, team)
add(c, "Human-AI", "-1.847", ai.mean() - hh_mean, team)
add("Team, side check", "Observations", "1751", len(ai) + PRINTED_HH_TEAMS, team)
no = "not computable: the public files do not say which two people formed a team"
add(c, "Intercept, standard error", "0.277", None, no)
add(c, "Human-AI, standard error", "0.315", None, no)

# Consistency of the two errors: var(difference) = var(human-human mean) + var(human-AI mean).
N = len(ai) + PRINTED_HH_TEAMS
var_ai = ((ai - ai.mean()) ** 2).sum() / len(ai) ** 2 * N / (N - 2)
add("Team, side check", "Human-AI, standard error", "0.315", (0.277**2 + var_ai) ** 0.5,
    "the human-human part is the printed 0.277, the human-AI part is computed")

no = "not computable: age and gender are public for human-AI people only; the other file has no person key, on purpose"
for r, v in [("Intercept", "4.601"), ("Intercept, standard error", "0.346"), ("Human-AI", "1.954"),
             ("Human-AI, standard error", "0.197"), ("Observations", "2234")]:
    add("Individual, with demographics", r, v, None, no)

pd.DataFrame(rows).to_csv(OUT / "table_a2.csv", index=False)
print(pd.DataFrame(rows).drop(columns="note").to_string())
