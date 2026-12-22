"""Checks that no file meant for the repository holds person-level data."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
bad = []
files = [f for d in ("code", "test", "out") for f in (ROOT / d).rglob("*") if f.is_file() and "__pycache__" not in f.parts]
files += [f for f in ROOT.iterdir() if f.is_file()] + [ROOT / "inputs" / "SOURCES.tsv"]
for f in files:
    lines = f.read_text().splitlines()
    if f.suffix in (".csv", ".tsv") and (len(lines) > 60 or re.search(r"(participant|session|submission|rater)_id", lines[0])):
        bad.append(f.name)
    if len(lines) > 400:
        bad.append(f.name)
assert not bad, bad
print(f"PASS no person-level data in {len(files)} files")
