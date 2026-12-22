#!/bin/sh
# Needs the data and a finished run_all.sh
set -e
cd "$(dirname "$0")/.."
PY=${PYTHON:-python3}
for t in second_computation made_up_data no_person_data; do "$PY" test/$t.py; done
