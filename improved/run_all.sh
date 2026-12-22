#!/bin/sh
# Rebuilds every file of out/ except choices.tsv. Needs the data: sh code/fetch_data.sh
set -e
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
rm -f out/table_a2.csv out/other_numbers.csv out/scenarios.csv out/blank_counts.csv out/demographics_approx.csv out/checks.txt
for s in table_a2 other_numbers scenarios blank_counts demographics_approx make_checks; do echo "== $s"; "$PY" code/$s.py; done
