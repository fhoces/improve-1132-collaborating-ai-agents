# Improvement report: Collaborating with AI Agents

| | |
|---|---|
| Study | Collaborating with AI Agents: Field Experiments on Teamwork, Productivity, and Performance |
| Authors | Harang Ju and Sinan Aral, 2025 |
| Version used | arXiv 2503.18238, version 4, October 2026, https://arxiv.org/abs/2503.18238 |
| Census score before | 4 of 7: data private, scored on a secondary output (Table 4). The headline alone was at level 3 |
| Census score after | 6 of 7: our code runs on the data as the authors posted them and the main number matches; mark "our code" |
| Date | 22 December 2026 |
| Done by | Claude Opus 5.5 (first searches) and Claude Opus 5.6 (check of the authors' files, plan, code, checks and report; a second agent on the same model for the second check), under the census project's improvement protocol |
| Cost | 4.24 dollars at API list prices: 3.14 for the check of the public data, the plan, the code and its checks, and 1.10 for the second check, all of 22 December |

**A second agent ran everything again and corrected this report on 22 December 2026.** No number of the main table moved.

## 1. Summary
The paper has no public code for its headline, and it does not say that its data are public. We found the data of the
same experiment under a later paper by the same authors, and wrote code from the paper for its main table, Table A2
(PDF page 52). The code gives 1.925 more ads per person with an AI partner, on a base of 3.850, as printed. This moves the study from 4 to 6 of 7.

**The 50 percent depends on 189 people whose ad count is blank in the data.** They are counted as zero ads. Without them
the headline is 30 percent. Section 6 says why zero is the reading that fits the paper.

## 2. What the authors published
- **The paper says: "The code and data are available upon request"** (PDF page 43).
- **The data are public under another paper**, "Personality Pairing Improves Human-AI Collaboration": https://osf.io/qr5ae
  (ten data files) and https://github.com/harangju/personality-pairing (one Python script, commit 5031eea6dd, 10 August
  2026). Neither states a licence.
- **The paper studied here does not name these two deposits.** We know they hold the same experiment because the totals
  agree: 2,234 people, 11,024 ads, 1,889,559 text edits, 62,119 image edits and 10,074 AI-generated images (PDF page 16).
- **The authors' own script for Table A2 is not public.** Their public script is for the companion paper. It ran
  unchanged on 22 December 2026 and passed its own 52 checks. It makes Table 1 and Table A1 of this paper, not Table A2.
- Also searched, on 12, 18 and 22 December 2026: the first author's GitHub account, both authors' websites, the
  registrations of the experiment on OSF, Zenodo, Harvard Dataverse and Hugging Face. No script for Table A2 was found.
- Not seen: the journal page of the companion paper refused the script.

## 3. What was improved
All code is in `code/`, in Python.

- `table_a2.py` computes Table A2: the average number of ads per person with a human partner, and the difference with an
  AI partner, by least squares with robust standard errors.
- `other_numbers.py` computes other numbers the paper prints about the same people.
- `scenarios.py` shows what each of our choices does to the result.
- `blank_counts.py` describes the people with a blank ad count, by group.
- `demographics_approx.py` gives a rough idea of how much age and gender could change the result.
- `make_checks.py` compares every number with the paper.

## 4. How it was checked
The checks were run by the agent that wrote the code. A second agent then ran them again in a separate copy, with the data
downloaded again, and got the same files. It also computed the main table by hand formula, outside this code.

**Main table: every number that can be computed equals the printed one.**

| Table A2, PDF page 52 | Printed | Ours |
|---|---|---|
| Per person: average with a human partner | 3.850 (0.129) | 3.8504 (0.1293) |
| Per person: difference with an AI partner | 1.925 (0.197) | 1.9254 (0.1971) |
| Per person: people | 2,234 | 2,234 |
| Headline: percent more ads per person | 50 | 50.0 |
| Per team: average with a human partner | 7.623 (0.277) | 7.6227, error not computable |
| Per team: difference with an AI partner | -1.847 (0.315) | -1.8469, error not computable |
| Per person, with age and gender: base | 4.601 (0.346) | not computable |
| Per person, with age and gender: difference | 1.954 (0.197) | not computable |

Standard errors are in parentheses. The two team numbers use the paper's count of 493 human-human teams.

- **All printed numbers compared: 20 equal at the printed digits, 1 within 4 percent, none missed.** The one is the total
  number of messages, 182,606 against 182,607.
- **Seven cells of Table A2 could not be computed.** Section 5 says why. The stars of the team column and of the column
  with age and gender were not checked either.
- **A partial check of the team errors.** The printed 0.277 and our error for the human-AI teams give 0.314 for the
  difference. The paper prints 0.315. The gap is within the rounding of 0.277.
- **A second computation agrees**, with a standard statistics library and with a formula that needs no regression.
- **A made-up data set** with a known answer gives that answer, and the comparison with the paper then reports a miss.
- **The whole work ran in an empty folder**, with a new Python environment and the data downloaded again. Every result
  file was identical (`test/RESULT.txt`).

## 5. What it does not do
- **It is not a run of the authors' code for this table.** That code is not public.
- **It does not compute the column with age and gender**, nor the Productivity column of Table 2 (PDF page 23), which
  repeats it. The file with the ads has no age or gender for people with a human partner. Another file has them for
  everyone, without any key. The authors left the key out to protect the participants, and we did not try to get around
  that.
- **It does not compute the standard errors per team.** The files do not say which two people worked together.
- **It does not start from the raw records.** The authors posted counts per person. The platform's records, the 83
  dropped sessions and the script that made the counts are not public. This is why level 7 is out of reach.
- **It does not settle who was left out.** The paper drops 83 human-human sessions in which a partner left, 14 percent of
  those teams (PDF page 16). It reports no such rule for people with an AI partner. We cannot test what that does to the
  headline.
- **It does not explain two counts in the paper.** The 493 human-human teams would hold 986 people, and the paper and the
  data have 976. With 986 the headline would be 51.5 percent. And 2,310 people completed the task against 2,234 in the
  sample, 76 fewer, for 83 dropped sessions.
- It does not compute the productivity results of Table 6 (PDF page 50). Their message labels and their measure of
  delegation are not in the files.
- It says nothing on ad quality or on the field test on X. For those outcomes the files list ads from human-AI teams only.

## 6. Choices the paper does not state
All nine are in `out/choices.tsv`. Four matter most.

- **A blank count is read as zero ads.** The count is blank for 189 people, 36 with an AI partner and 153 with a human
  partner. That is 3 percent of the first group and 16 percent of the second. **With those people left out, the headline
  would be 30 percent more ads (1.380 on a base of 4.566), not 50.**
  - Why zero fits. Only zero gives the printed averages on the printed 2,234 people. The paper counts everyone whose session
    was completed (PDF page 16). It also says that 2,034 of the 2,234 submitted an ad with text (PDF page 22), so 200 did
    not. No count in the data is zero: the smallest is 1. The 36 people with an AI partner have no ad in the list of ads.
  - What stays open. The deposit does not explain the blanks, and we knew the result when we chose zero.
  - Why 30 percent is not a better figure. Each ad of a human-human team is credited to one person. Someone with a blank may
    have worked on ads credited to the partner. These 153 people sent 25 messages on average, against 22 for the others.
    Leaving them out may remove workers and keep their teams' ads. We cannot count how often, as the data do not name the
    teams.
- **Some ads of human-AI teams are not counted.** The deposit lists 7,537 ads from these teams, and the posted count holds
  7,266, exactly those that raters scored. The paper does not mention the other 271 ads. We keep the posted count, which
  gives the printed numbers. With the 271 ads the headline would be 56 percent. The ads of human-human teams are not
  listed, so any left out there could not be added.
- **The type of robust error.** The paper says only "robust". We use the usual small-sample version (HC1), as the authors
  do in the companion script. The three other common versions give the same printed digits.
- **Who gets a team's ad.** The paper does not say. In the data every count is a whole number and the counts add up to the
  printed total, so each ad belongs to one person. The average per person does not depend on this. The standard error does,
  because the paper's error treats two partners as independent. From the printed team error we estimate about 0.204 for the
  difference if they are not, against 0.197. The conclusion is the same.

**Age and gender, a rough estimate.** With slopes taken from the human-AI people only, the difference would be 1.97,
against the printed 1.954. The base would be 4.97, against 4.601. This is not the paper's calculation and is not
counted as a check. It suggests that age and gender change the headline difference very little.

## 7. How to get the data
The data are public and need no sign-in: https://osf.io/qr5ae, one file of 1 MB. `sh code/fetch_data.sh` downloads it and
checks that it has not changed. The checksums are in `inputs/SOURCES.tsv`. The files hold one row per participant, with
numbers in place of names. This repository holds no data and no row about a person.

## 8. How to run it
Python 3.12 with numpy, pandas, scipy and statsmodels (versions in `requirements.txt`).

From the folder `improved/`:

```
pip install -r requirements.txt
sh code/fetch_data.sh
sh run_all.sh
sh test/run_tests.sh
```

It takes a few seconds.

## 9. Files
- Top of the repository: `README.md`, this report, `.gitignore`.
- improved/ (the files of this work): `README.md`; `.gitignore`; `run_all.sh`; `requirements.txt`; `code/`, the scripts; `out/`, the
  results, the choices and the checks; `test/`, the tests; `inputs/SOURCES.tsv`, the list of files to download.
