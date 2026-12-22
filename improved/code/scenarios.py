"""What each choice does to the individual column of Table A2. The first line is the default."""
import pandas as pd
from common import AI, HH, OUT, PRINTED_HH_TEAM_SE, PRINTED_HH_TEAMS, ols, people, read

d = people()
rows = []


def add(name, y, x, kind="HC1", note=""):
    b, se, p, n = ols(y, x, kind)
    rows.append(dict(scenario=name, people=n, human_human_mean=b[0], se_mean=se[0], difference=b[1], se_difference=se[1],
                     percent_more=100 * b[1] / b[0], note=note))


add("default: blank is zero, posted count, HC1", d.ads, d.ai)
k = d[d.submission_count.notna()]
add("people with a blank count left out", k.submission_count, k.ai)
listed = read("submissions.csv").groupby("participant_id").size()
rated = read("ad_ratings.csv").groupby("participant_id").submission_id.nunique()
ids = d.participant_id
is_ai = d.treatment == AI
if not (rated.reindex(ids[is_ai]).fillna(0).to_numpy() == d.ads[is_ai].to_numpy()).all():
    raise SystemExit("the posted human-AI count is no longer the number of rated ads")
full = d.ads.where(~is_ai, ids.map(listed).fillna(0))
add("unrated human-AI ads added", full, d.ai, note="human-human ads are not listed, so theirs cannot be added")
for kind in ("HC0", "HC2", "HC3", "equal"):
    add(f"errors: {kind}", d.ads, d.ai, kind)

# Two lines that lean on printed numbers. The files hold no team number, so these are arithmetic, not a regression.
b, se, _, n = ols(d.ads, d.ai)
se_hh = PRINTED_HH_TEAM_SE * PRINTED_HH_TEAMS / (~is_ai).sum()
rows.append(dict(scenario="errors: two partners not independent, approximate", people=n, human_human_mean=b[0], se_mean=se_hh,
                 difference=b[1], se_difference=(se_hh**2 + se[1] ** 2 - se[0] ** 2) ** 0.5, percent_more=100 * b[1] / b[0],
                 note="human-human part: the printed team error 0.277 divided by people per team"))
hh986 = d.ads[~is_ai].sum() / (2 * PRINTED_HH_TEAMS)
rows.append(dict(scenario="two people in each of the 493 human-human teams", people=is_ai.sum() + 2 * PRINTED_HH_TEAMS,
                 human_human_mean=hh986, difference=b[0] + b[1] - hh986, percent_more=100 * ((b[0] + b[1]) / hh986 - 1),
                 note="986 people instead of the 976 in the paper and the files; the ten are given no ads"))
t = pd.DataFrame(rows)
t.to_csv(OUT / "scenarios.csv", index=False)
print(t.drop(columns="note").round(4).to_string())
hh = d.loc[d.treatment == HH, "ads"].sum()
print("team mean with 493 teams %.4f, with 488 teams %.4f" % (hh / PRINTED_HH_TEAMS, hh / 488))
