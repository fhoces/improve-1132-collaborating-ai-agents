# Improvement of "Collaborating with AI Agents: Field Experiments on Teamwork, Productivity, and Performance" (Ju and Aral)

arXiv 2503.18238, version 4, October 2026.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the
paper by the census project, that computes the paper's Table A2 (people with an AI partner submit 50 percent more ads) from the authors'
posted data. Everything is in `improved/`. It holds none of the authors' materials and no input data, and no row about a person.

The authors posted the data under a companion paper of theirs, "Personality Pairing Improves Human-AI Collaboration". The study itself does not
name these deposits. The authors' own script for Table A2 is not public. The code here is not theirs.

The 50 percent counts 189 people whose ad count is blank as zero ads. Without them the figure is 30 percent. The report explains the choice.

## Where to get the original materials

- **The paper**: https://arxiv.org/abs/2503.18238 (version 4). It says that the code and data are available upon request.
- **The authors' data** (public, no sign-in, no licence stated), posted for the companion paper: https://osf.io/qr5ae (one file of 1 MB),
  checksum in `improved/inputs/SOURCES.tsv`. `improved/code/fetch_data.sh` downloads it.
- **The authors' code** (public, for the companion paper only, not for Table A2): https://github.com/harangju/personality-pairing.
- **Code for Table A2**: not public.

## Running

Python 3.12 with the packages in `improved/requirements.txt`. From `improved/`:

    pip install -r requirements.txt
    sh code/fetch_data.sh        # downloads the data from OSF and checks its sha256
    sh run_all.sh                # a few seconds
    sh test/run_tests.sh         # second computation, made-up data, scan for person-level data
