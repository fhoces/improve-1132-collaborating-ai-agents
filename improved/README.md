# Collaborating with AI Agents: code for Table A2

Harang Ju and Sinan Aral, "Collaborating with AI Agents: Field Experiments on Teamwork, Productivity, and Performance",
arXiv 2503.18238, version 4 (October 2026).

The headline of the paper is that people paired with an AI agent submitted 50 percent more ads than people paired with
another person. The paper says its code and data are available upon request. The authors have since posted data of the
same experiment for a companion paper, "Personality Pairing Improves Human-AI Collaboration" (https://osf.io/qr5ae,
https://github.com/harangju/personality-pairing). This repository holds code written from the paper that computes
Table A2 from those data. It is not the authors' code. The paper does not name these deposits.

The data leave the ad count blank for 189 of the 2,234 people. The 50 percent counts them as zero ads. Without them it is
30 percent. Section 6 of the report says why zero is the reading that fits the paper.

The full account, with what was not possible, is in [IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

## Run it

    pip install -r requirements.txt      # Python 3.12
    sh code/fetch_data.sh                # downloads the authors' file from OSF (1 MB) and checks its sha256
    sh run_all.sh                        # a few seconds
    sh test/run_tests.sh

`DATA_DIR` names another folder with the data, `PYTHON` another Python.

## Files

- `code/table_a2.py`: Table A2 and the headline. Writes `out/table_a2.csv`.
- `code/other_numbers.py`: other printed numbers on the same people. Writes `out/other_numbers.csv`.
- `code/scenarios.py`: what each choice does to the result. Writes `out/scenarios.csv`.
- `code/blank_counts.py`: the people with a blank ad count, group means only. Writes `out/blank_counts.csv`.
- `code/demographics_approx.py`: how far age and gender could move the coefficient. An approximation. Writes
  `out/demographics_approx.csv`.
- `code/make_checks.py`: every printed number against ours. Writes `out/checks.txt`.
- `code/common.py`: paths, inputs and least squares with robust errors. `code/fetch_data.sh`: the download.
- `out/choices.tsv`: the choices the paper does not settle.
- `test/`: a second computation, a run on made-up data, and a scan for person-level data.
- `inputs/SOURCES.tsv`: addresses and checksums. The data are not in this repository.
