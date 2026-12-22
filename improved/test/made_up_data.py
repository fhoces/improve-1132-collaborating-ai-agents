"""Runs the whole chain on a small made-up data set with a known answer, and checks that it reports a miss against the paper.
Nothing here is a result. The made-up files live in a temporary folder and are deleted."""
import os, subprocess, sys, tempfile
from pathlib import Path
import pandas as pd

CODE = Path(__file__).resolve().parent.parent / "code"
with tempfile.TemporaryDirectory() as t:
    data, out = Path(t, "data"), Path(t, "out")
    data.mkdir(); out.mkdir()
    # human-human: 2, 4, blank, 6 (mean 3 when blank is zero). human-AI: 5, 7, 3, 9 (mean 6)
    counts = [2, 4, None, 6, 5, 7, 3, 9]
    pd.DataFrame(dict(participant_id=range(1, 9), treatment=["human-human"] * 4 + ["human-ai"] * 4, submission_count=counts,
                      message_count=1, copy_edits=1, image_edits=1, generated_images=1)).to_csv(data / "hh_benchmark.csv", index=False)
    ads = [(i, k) for i, c in zip(range(5, 9), counts[4:]) for k in range(c)]
    s = pd.DataFrame(ads, columns=["participant_id", "k"]); s["submission_id"] = range(len(s))
    s[["submission_id", "participant_id"]].to_csv(data / "submissions.csv", index=False)
    s[["submission_id", "participant_id"]].to_csv(data / "ad_ratings.csv", index=False)
    pd.DataFrame(dict(session_id=[1], participant_id=[5])).to_csv(data / "chat_labels.csv", index=False)
    pd.DataFrame(dict(participant_id=range(5, 9), sex=["Male", "Female", "Female", "Male"],
                      age_band=["18-24", "25-34", "65+", "35-44"])).to_csv(data / "participants.csv", index=False)
    pd.DataFrame(dict(treatment=["human-human"] * 4 + ["human-ai"] * 4, sex_male=[0, 1] * 4, age=range(30, 38))
                 ).to_csv(data / "randomization_balance.csv", index=False)
    env = {**os.environ, "DATA_DIR": str(data), "OUT_DIR": str(out)}
    for s_ in ("table_a2", "other_numbers", "scenarios", "blank_counts", "demographics_approx", "make_checks"):
        subprocess.run([sys.executable, str(CODE / f"{s_}.py")], env=env, check=True, stdout=subprocess.DEVNULL)
    a = pd.read_csv(out / "table_a2.csv").query("column == 'Individual, no demographics'").set_index("row").ours
    assert abs(float(a["Intercept"]) - 3) < 1e-9 and abs(float(a["Human-AI"]) - 3) < 1e-9
    # HC1 by hand: squared deviations 20 and 20, four people per arm, 8/(8-2)
    assert abs(float(a["Human-AI, standard error"]) - (8 / 6 * (20 / 16 + 20 / 16)) ** 0.5) < 1e-9
    sc = pd.read_csv(out / "scenarios.csv").set_index("scenario")
    assert abs(sc.human_human_mean["people with a blank count left out"] - 4) < 1e-9
    bc = pd.read_csv(out / "blank_counts.csv").set_index(["treatment", "ad_count"]).people
    assert bc["human-human", "blank"] == 1 and bc["human-ai", "1 or more"] == 4 and len(bc) == 3
    assert "MAIN OUTPUT" in (c := (out / "checks.txt").read_text()) and c.split("MAIN OUTPUT")[1].split("\n")[0].endswith("MISS")
print("PASS made-up data: the known answer comes back, and the comparison with the paper reports a miss")
