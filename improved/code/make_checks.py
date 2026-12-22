"""Compares every printed number with ours. Rule: equal at the printed digits, or within 4 percent.
A side check is not a printed cell, or leans on a printed number: it is shown and never counted."""
from decimal import Decimal
import pandas as pd
from common import OUT

lines, tally = [], dict(equal=0, near=0, miss=0, none=0)


def check(label, printed, ours, note=""):
    printed = str(printed)
    if "*" in printed:
        verdict = "equal" if printed == str(ours) else "miss"
        shown = str(ours)
    elif pd.isna(ours):
        tally["none"] += 1
        lines.append(f"NOT COMPUTED  {label}: printed {printed}; {note}")
        return
    else:
        ours, places = float(ours), -Decimal(printed).as_tuple().exponent
        verdict = ("equal" if f"{ours:.{places}f}" == printed else
                   "near" if abs(ours / float(printed) - 1) <= 0.04 else "miss")
        shown = f"{ours:.{places + 2}f}"
    side = "side check" in label
    if not side:
        tally[verdict] += 1
    word = {"equal": "EQUAL        ", "near": "WITHIN 4 PCT ", "miss": "MISS         "}[verdict]
    lines.append(f"{'(' + word.strip() + ')' if side else word} {label}: printed {printed}, ours {shown}" + (f" ({note})" if note else ""))


a = pd.read_csv(OUT / "table_a2.csv", dtype=str, keep_default_na=False).replace({"ours": {"": None}})
lines.append("TABLE A2 AND THE HEADLINE")
for r in a.itertuples():
    check(f"{r.column} / {r.row}", r.printed, r.ours, r.note)
o = pd.read_csv(OUT / "other_numbers.csv", dtype=str)
lines.append("\nOTHER PRINTED NUMBERS ON THE SAME PEOPLE")
for r in o.itertuples():
    check(f"{r.number} [{r.place}]", r.printed, r.ours)

v = a[a["column"] == "Individual, no demographics"].set_index("row").ours
hh, diff = float(v["Intercept"]), float(v["Human-AI"])
ok = abs(hh / 3.850 - 1) <= .04 and abs((hh + diff) / 5.775 - 1) <= .04 and diff > 0 and abs(diff / 1.925 - 1) <= .04
lines.append(f"\nMAIN OUTPUT: human-human mean {hh:.4f} (3.850), human-AI mean {hh + diff:.4f} (5.775), difference {diff:.4f} "
             f"(1.925): {'MATCH' if ok else 'MISS'}")
lines.append(f"TALLY: {tally['equal']} equal at the printed digits, {tally['near']} within 4 percent, {tally['miss']} missed, "
             f"{tally['none']} not computable from the public files")
(OUT / "checks.txt").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
