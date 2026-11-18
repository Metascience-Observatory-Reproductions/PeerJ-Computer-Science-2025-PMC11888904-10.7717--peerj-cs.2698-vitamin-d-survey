# Reproducing data in "Enhancing the prediction of vitamin D deficiency levels using an integrated approach of deep learning and evolutionary computing" with a random number generator

**Summary**
- The paper's supplementary dataset (1,200 rows, 15 columns) is presented as "the acquired dataset" from a "survey of 1,700 participants". **16,787 of its 16,800 generated cells** are reproduced exactly by one NumPy program: `np.random.seed(42)`, then one call per column in file order.
- Age is `randint(18, 90)`. The five measurements (vitamin D level, BMI, dietary calcium, dietary vitamin D, sun exposure) are `uniform` over round ranges (5-70, 18-40, 400-1500, 200-800, 0-30), printed to 2 decimals. The other eight columns are `np.random.choice` over short label lists.
- The other 13 cells, all in the last column, read "severly deficient'" where the program gives "Deficient". They are listed, not claimed.
- The paper never says the data are simulated. It reports "correlations (p < 0.05)" among the variables and vitamin D level, but none of the 13 comparisons in `checks.py` reaches p < 0.05.

## Paper

Alzahrani A., Asghar M. Z. "Enhancing the prediction of vitamin D deficiency levels using an
integrated approach of deep learning and evolutionary computing." *PeerJ Computer Science* 2025;
11: e2698. [doi:10.7717/peerj-cs.2698](https://doi.org/10.7717/peerj-cs.2698) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC11888904).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The file is Supplemental Information 2, "Raw data: VDD-dataset" (`peerj-cs-11-2698-s002.csv`;
`s002_vdd_dataset.csv` here is the same file without its empty 16th column). One row per patient
(P1-P1200): age, sex, race, vitamin D level (ng/mL), BMI, dietary calcium (mg), dietary vitamin D (IU),
sun exposure (hours/week), location, season, medication, health conditions, lifestyle factors, and
"VDD Deficiency Level".

What the paper says about it (section *Data acquisition*):
- "we acquired the dataset through a comprehensive survey of 1,700 participants to investigate vitamin D deficiency."
- "The data was collected through standardized questionnaires and clinical assessments".
- "written informed consent was obtained from all participants", under ethics approval FOC-GU-IRB/2024-01.
- "The acquired dataset is attached in Supplemental Material."
- *Data Availability*: "The raw measurements are available in the Supplemental File."
- The abstract instead calls it "a benchmark dataset".

No sentence describes the dataset as simulated, synthetic or randomly generated. The word "random"
appears only for the genetic algorithm's crossover and mutation, and in a list of ways to handle missing data.

## Finding

One program regenerates the dataset (the full version is `replay.py`):

```python
import numpy as np

np.random.seed(42)
age   = np.random.randint(18, 90, 1200)
sex   = np.random.choice(["Male", "Female"], 1200)
race  = np.random.choice(["Caucasian", "African American", "Asian", "Hispanic", "Other"], 1200)
vitd  = np.round(np.random.uniform(5, 70, 1200), 2)          # Vitamin D Level (ng/mL)
bmi   = np.round(np.random.uniform(18, 40, 1200), 2)
ca    = np.round(np.random.uniform(400, 1500, 1200), 2)       # Dietary Calcium (mg)
vitd_intake = np.round(np.random.uniform(200, 800, 1200), 2)  # Dietary Vitamin D (IU)
sun   = np.round(np.random.uniform(0, 30, 1200), 2)           # Sun Exposure (hours/week)
location  = np.random.choice(["Urban", "Rural", "Suburban"], 1200)
season    = np.random.choice(["Winter", "Spring", "Summer", "Fall"], 1200)
medication = np.random.choice(["None", "Steroids", "Anticonvulsants", "Diuretics"], 1200)
conditions = np.random.choice(["None", "Diabetes", "Hypertension", "Osteoporosis"], 1200)
lifestyle  = np.random.choice(["Sedentary", "Active", "Smoker", "Non-Smoker"], 1200)
level = np.random.choice(["Deficient", "Insufficient", "Sufficient"], 1200)   # VDD Deficiency Level
```

- **Order.** The draws follow the file's column order exactly, with no gap between consecutive
  calls. The screen found the five measurement columns; the other nine columns were reproduced by extending
  the same stream, and the order of each label list is the one that reproduces the column.
- **Ranges.** Each measurement is `low + (high - low) * u` with round bounds, and every published value is
  `round(draw, 2)`. The published minima and maxima (5.03-69.97, 18.00-39.95, ...) stay inside the bounds.
- **Derived columns.** None: every column is drawn directly. The "VDD Deficiency Level" label is drawn
  independently of the vitamin D level (observation 4, check 5).
- **Patient ID.** `P1`-`P1200` in order; it takes no draws.
- The paper does not say that any of these values were simulated.

Run `python replay.py` (NumPy only). It regenerates every cell, writes `compare.csv`, and exits
non-zero on any mismatch among the claimed cells. Its last line is:

    16787 of 16787 claimed cells reproduced (13 further cells listed, not claimed).

## Published vs generated values

First rows, the first edited row (P11) and last rows, 10 of the 14 reproduced columns. `compare.csv` has
all 1,200 rows and all 14 columns, with the exact (unrounded) generated values and the differences.

<table>
<tr><th rowspan="2">Patient ID</th><th colspan="2">Age</th><th colspan="2">Sex</th><th colspan="2">Race</th><th colspan="2">Vitamin D Level (ng/mL)</th><th colspan="2">BMI</th><th colspan="2">Dietary Calcium (mg)</th><th colspan="2">Dietary Vitamin D (IU)</th><th colspan="2">Sun Exposure (hours/week)</th><th colspan="2">Season</th><th colspan="2">VDD Deficiency Level</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>P1</td><td>69</td><td>69</td><td>Female</td><td>Female</td><td>African American</td><td>African American</td><td>41.72</td><td>41.72</td><td>34.39</td><td>34.39</td><td>1320.18</td><td>1320.18</td><td>539.45</td><td>539.45</td><td>5.79</td><td>5.79</td><td>Spring</td><td>Spring</td><td>Insufficient</td><td>Insufficient</td></tr>
<tr><td>P2</td><td>32</td><td>32</td><td>Male</td><td>Male</td><td>Asian</td><td>Asian</td><td>61.33</td><td>61.33</td><td>19.68</td><td>19.68</td><td>1174.77</td><td>1174.77</td><td>209.19</td><td>209.19</td><td>3.49</td><td>3.49</td><td>Fall</td><td>Fall</td><td>Sufficient</td><td>Sufficient</td></tr>
<tr><td>P3</td><td>89</td><td>89</td><td>Male</td><td>Male</td><td>Asian</td><td>Asian</td><td>42.17</td><td>42.17</td><td>37.71</td><td>37.71</td><td>1421.46</td><td>1421.46</td><td>668.34</td><td>668.34</td><td>18.49</td><td>18.49</td><td>Summer</td><td>Summer</td><td>Sufficient</td><td>Sufficient</td></tr>
<tr><td>P11</td><td>47</td><td>47</td><td>Male</td><td>Male</td><td>African American</td><td>African American</td><td>7.75</td><td>7.75</td><td>38.08</td><td>38.08</td><td>1303.81</td><td>1303.81</td><td>242.24</td><td>242.24</td><td>1.65</td><td>1.65</td><td>Spring</td><td>Spring</td><td>severly deficient'</td><td>Deficient</td></tr>
<tr><td>P1198</td><td>74</td><td>74</td><td>Male</td><td>Male</td><td>Caucasian</td><td>Caucasian</td><td>13.96</td><td>13.96</td><td>24.3</td><td>24.3</td><td>515.32</td><td>515.32</td><td>612.75</td><td>612.75</td><td>11.83</td><td>11.83</td><td>Winter</td><td>Winter</td><td>Insufficient</td><td>Insufficient</td></tr>
<tr><td>P1199</td><td>33</td><td>33</td><td>Female</td><td>Female</td><td>Asian</td><td>Asian</td><td>49.77</td><td>49.77</td><td>29.4</td><td>29.4</td><td>694.74</td><td>694.74</td><td>718.37</td><td>718.37</td><td>29.43</td><td>29.43</td><td>Fall</td><td>Fall</td><td>Sufficient</td><td>Sufficient</td></tr>
<tr><td>P1200</td><td>73</td><td>73</td><td>Female</td><td>Female</td><td>Asian</td><td>Asian</td><td>63.35</td><td>63.35</td><td>34.46</td><td>34.46</td><td>972.21</td><td>972.21</td><td>379.32</td><td>379.32</td><td>22.77</td><td>22.77</td><td>Winter</td><td>Winter</td><td>Deficient</td><td>Deficient</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Size and prevalence differ from the text** (check 2). The paper reports a survey of 1,700 participants; the
   file has 1,200 rows. Table 1 ("Distribution of vitamin D levels among participants") gives
   Adequate 43%, Insufficient 31%, Deficient 19%, Severely deficient 7%. The file has Sufficient 33.7%,
   Insufficient 32.6%, Deficient 32.7%, "severly deficient'" 1.1%. The text says "a quarter of the
   participants were deficient in vitamin D".
2. **Flat distributions** (check 3). Each measurement fills its round range evenly: equal-width decile counts have
   chi-square p between 0.25 and 0.89. Each categorical column has near-equal shares across its labels
   (equal-share p between 0.36 and 0.94, Sex 0.56).
3. **No correlations** (check 4). The paper says "Our statistical analysis revealed correlations" (p < 0.05) among
   the variables and vitamin D level. In the file, Pearson correlations of vitamin D level with age, BMI,
   calcium, dietary vitamin D and sun exposure are |r| <= 0.042 (p = 0.15-0.92). One-way ANOVAs by each of
   the eight categorical columns give p = 0.13-0.96. None of the 13 comparisons is below 0.05.
4. **Label unrelated to the level** (check 5). Mean vitamin D level is 38.4 (Sufficient), 39.3 (Insufficient) and
   38.5 ng/mL (Deficient); about 20-22% of each group is under 20 ng/mL (a common clinical cut-off, not
   taken from the paper). ANOVA p = 0.85.

## Not explained

- **13 cells of "VDD Deficiency Level" (P11, P24, P27, P34, P40, P46, P51, P60, P62, P73, P83, P93,
  P105)** read "severly deficient'", with a stray apostrophe. The program gives "Deficient" in each. All 13
  lie within the first 105 rows. Of the program's 39 "Deficient" cells in rows 1-105, 13 are published as
  "severly deficient'" and 26 as "Deficient"; all 366 "Deficient" cells after row 105 are as generated.
  The file has no other difference (`checks.py`, check 6). These cells were not produced by the
  program; what produced them, and when, is not known. Table 1 of the paper lists a "Severely
  deficient" class, which no other cell in the file carries.
- **The 16th column.** The original file has a header cell with no name and no values; `s002_vdd_dataset.csv`
  drops it.
- **Table 1 and the 1,700 participants.** The file has 1,200 rows and different class shares
  (observation 1). Only the supplementary file was examined.

## Open checks

- Whether an earlier version of the work (thesis, preprint, conference paper) exists with a different
  dataset. None was searched for.
- Whether the reported results (97% accuracy, 9,722 cases after oversampling) were computed on this file.
  The label column was drawn after, and independently of, every feature in it.
- Whether survey data from 1,700 participants exist elsewhere. Nothing in the paper or the supplement was checked beyond the files listed here.

## Technical notes

- NumPy's legacy `RandomState` (`np.random.seed(42)`) is the generator. `randint(18, 90, 1200)` and
  `choice(list, 1200)` use masked-rejection 32-bit words (`choice` is `randint(0, len)`), so the number of
  words consumed is not fixed; `uniform` takes two words per value.
- The `rngdetect` screen reports the measurement columns as `numpy_legacy:uniform:w1` starting at doubles
  2617, 3817, 5017, 6217 and 7417 (1,200 each), with one 32-bit word set aside. That is how the screen
  expresses the odd number of words (5,235) the first three calls consumed; `checks.py` (check 7) confirms
  vitamin D level = 5 + 65 * u on that alignment.
- A printed value is `round(draw, 2)`; the printed text drops trailing zeros (`24.3`).

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | , column 'Vitamin D Level (ng/mL)' | `np.random.seed(42)`, then `np.random.randint(0, 2**16)`, then `5 + 65 * np.random.random_sample(3817)` | — | 2617–3816 | 1200 of 1200 |
| F1B2 | , column 'BMI' | `np.random.seed(42)`, then `np.random.randint(0, 2**16)`, then `18 + 22 * np.random.random_sample(5017)` | — | 3817–5016 | 1200 of 1200 |
| F1B3 | , column 'Dietary Calcium (mg)' | `np.random.seed(42)`, then `np.random.randint(0, 2**16)`, then `400 + 1100 * np.random.random_sample(6217)` | — | 5017–6216 | 1200 of 1200 |
| F1B4 | , column 'Dietary Vitamin D (IU)' | `np.random.seed(42)`, then `np.random.randint(0, 2**16)`, then `200 + 600 * np.random.random_sample(7417)` | — | 6217–7416 | 1200 of 1200 |
| F1B5 | , column 'Sun Exposure (hours/week)' | `np.random.seed(42)`, then `np.random.randint(0, 2**16)`, then `0 + 30 * np.random.random_sample(8617)` | — | 7417–8616 | 1200 of 1200 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `s002_vdd_dataset.csv` | the supplementary dataset, transcribed (15 columns, 1,200 rows) |
| `replay.py` | regenerates the dataset with NumPy only, compares every cell, writes `compare.csv` |
| `compare.csv` | published, generated (exact) and difference for every value |
| `checks.py` | consistency checks that need no generator (needs `scipy`) |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | the supplementary file and the article XML, kept locally, not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "This Project was funded by the Deanship of Scientific Research (DSR) at King Abdulaziz University, Jeddah, under grant no. (GPIP:1215-611-2024). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
