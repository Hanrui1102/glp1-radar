# Comparing four incretin trial designs

How do enrollment, geographic coverage and the timing of primary outcomes vary across four obesity trials? This descriptive case study pairs STEP 1 and STEP 2 (semaglutide) with SURMOUNT-1 and SURMOUNT-2 (tirzepatide). It uses a fixed, purposefully selected cohort. Estimates of comparative drug efficacy would require additional evidence.

SURMOUNT-1 enrolled the most participants (2,539), while STEP 1 listed the most countries or territories (17). All four records specify percentage change in body weight and a threshold of at least 5% reduction. The two STEP records place these endpoints at week 68 and the two SURMOUNT records at week 72. These time frames describe primary outcomes. Overall trial duration can include extensions.

[View all SQL outputs](results.md) · [Read the queries](analysis.sql)

## Methods

Python extracts one row per trial, one row per registered primary outcome, and one row per distinct registry country label within each trial. The SQL counts site countries before any outcome join to avoid multiplying rows. Geographic comparisons follow ClinicalTrials.gov labels, including territories. Site coverage describes where research was conducted; enrollment by country and participant representativeness require additional data.

Run from this directory with Python 3.10 or newer:

    python3 build.py

This uses the bundled snapshot and Python's SQLite library to rebuild trials.sqlite and results.md. To request the selected fields again from the registry, run python3 refresh.py (requires curl), then python3 build.py. The snapshot includes the source request URL and each record's last posted update.

## Registry records

- [STEP 1](https://clinicaltrials.gov/study/NCT03548935)
- [STEP 2](https://clinicaltrials.gov/study/NCT03552757)
- [SURMOUNT-1](https://clinicaltrials.gov/study/NCT04184622)
- [SURMOUNT-2](https://clinicaltrials.gov/study/NCT04657003)
