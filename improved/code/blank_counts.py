"""Who are the people with a blank ad count? Group means only, no row about a person."""
from common import AI, HH, OUT, people

d = people()
d["ad_count"] = d.submission_count.isna().map({True: "blank", False: "1 or more"})
if (d.submission_count == 0).any():
    raise SystemExit("the file now holds a count of zero: a blank may no longer mean zero ads")
t = d.groupby(["treatment", "ad_count"]).agg(people=("ads", "size"), smallest_count=("submission_count", "min"),
                                             mean_messages=("message_count", "mean"), mean_text_edits=("copy_edits", "mean"))
t.insert(1, "percent_of_arm", 100 * t.people / t.groupby("treatment").people.transform("sum"))
t.to_csv(OUT / "blank_counts.csv")
print(t.round(2).to_string())
