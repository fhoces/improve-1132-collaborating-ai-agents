"""Paths, inputs and the least-squares routine. Written for the census project from the paper, not from the authors' code."""
import os
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(os.environ.get("DATA_DIR", ROOT / "inputs" / "data"))
OUT = Path(os.environ.get("OUT_DIR", ROOT / "out"))
AI, HH = "human-ai", "human-human"
PRINTED_HH_TEAMS = 493          # Table 1 of the paper; the files hold no team number for human-human people
PRINTED_HH_TEAM_SE = 0.277      # Table A2, Team column, error of the intercept


def read(name):
    path = DATA / name
    if not path.exists():
        raise SystemExit(f"Missing {path}. Run: sh code/fetch_data.sh")
    return pd.read_csv(path)


def people():
    """One row per person: arm and ads, with a blank count read as zero ads (out/choices.tsv, choice 1)."""
    d = read("hh_benchmark.csv")
    if d.participant_id.duplicated().any() or set(d.treatment) != {AI, HH}:
        raise SystemExit("hh_benchmark.csv does not have one row per person and two arms")
    d["ai"] = (d.treatment == AI).astype(float)
    d["ads"] = d.submission_count.fillna(0.0)
    return d


def ols(y, X, kind="HC1"):
    """Least squares with a constant first. kind: HC0, HC1, HC2, HC3 or equal (equal variances)."""
    y = np.asarray(y, float)
    X = np.column_stack([np.ones(len(y)), np.asarray(X, float)])
    n, k = X.shape
    inv = np.linalg.inv(X.T @ X)
    b = inv @ X.T @ y
    e = y - X @ b
    if kind == "equal":
        V = inv * (e @ e) / (n - k)
    else:
        h = np.einsum("ij,jk,ik->i", X, inv, X)
        w = {"HC0": e**2, "HC1": e**2 * n / (n - k), "HC2": e**2 / (1 - h), "HC3": e**2 / (1 - h) ** 2}[kind]
        V = inv @ (X.T * w) @ X @ inv
    se = np.sqrt(np.diag(V))
    p = 2 * stats.t.sf(np.abs(b / se), n - k)
    return b, se, p, n


def stars(p):
    return "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else ""
