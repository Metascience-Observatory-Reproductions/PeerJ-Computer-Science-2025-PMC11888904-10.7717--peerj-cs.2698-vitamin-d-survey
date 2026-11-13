"""Consistency checks for PMC11888904 that need no generator (except check 7, a technical one).

Reads s002_vdd_dataset.csv (the supplementary file, transcribed). Needs numpy and scipy.
Run:  python checks.py
"""

import csv
from collections import Counter
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
with open(HERE / "s002_vdd_dataset.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
col = lambda name: [r[name] for r in rows]
num = lambda name: np.array([float(x) for x in col(name)])
N = len(rows)

VD = "Vitamin D Level (ng/mL)"
LEVEL = "VDD Deficiency Level"
NUMERIC = {VD: (5, 70), "BMI": (18, 40), "Dietary Calcium (mg)": (400, 1500),
           "Dietary Vitamin D (IU)": (200, 800), "Sun Exposure (hours/week)": (0, 30)}

print("1. The file")
print(f"   rows: {N}; columns: {len(rows[0])}")
ids = col("Patient ID")
print(f"   Patient IDs are P1..P{N} in order: {ids == [f'P{i + 1}' for i in range(N)]}")
src = HERE / "sources" / "peerj-cs-11-2698-s002.csv"
if src.exists():
    with open(src, encoding="utf-8", newline="") as f:
        raw = list(csv.reader(f))
    print(f"   the original file has {len(raw[0])} header cells; the last is empty and empty in "
          f"all {len(raw)} lines: {all(r[-1] == '' for r in raw)}")
else:
    print("   (sources/ not present; the empty 16th column of the original file was not re-checked)")

print("\n2. Table 1 and the text, against the file")
# Paper, "Data acquisition": "a comprehensive survey of 1,700 participants";
# Table 1 prevalence (%): Adequate 43, Insufficient 31, Deficient 19, Severely deficient 7;
# "We discovered that a quarter of the participants were deficient in vitamin D".
cnt = Counter(col(LEVEL))
print(f"   participants in the paper: 1,700; rows in the file: {N}")
print("   Table 1 prevalence (%):  Adequate 43, Insufficient 31, Deficient 19, Severely deficient 7")
print("   file shares (%):         " + ", ".join(
    f"{k} {100 * cnt[k] / N:.1f}" for k in ("Sufficient", "Insufficient", "Deficient", "severly deficient'")))
print(f"   file labels: {dict(cnt)}")

print("\n3. Measurement columns lie in round-number ranges and are flat")
for name, (lo, hi) in NUMERIC.items():
    x = num(name)
    h, _ = np.histogram(x, bins=10, range=(lo, hi))
    chi = stats.chisquare(h)
    print(f"   {name}: min {x.min():.2f}, max {x.max():.2f}, range {lo}-{hi}, "
          f"10 equal bins {h.tolist()}, chi-square p = {chi.pvalue:.2f}")
age = num("Age")
print(f"   Age: min {age.min():.0f}, max {age.max():.0f} (integers 18-89)")
cats = ["Sex", "Race", "Location", "Season", "Medication", "Health Conditions", "Lifestyle Factors"]
for name in cats:
    c = Counter(col(name))
    p = stats.chisquare(list(c.values())).pvalue
    print(f"   {name}: {dict(c)}; equal-share chi-square p = {p:.2f}")

print("\n4. The paper's correlations (p < 0.05) among the variables and vitamin D level")
# Paper, "Data acquisition": "Our statistical analysis revealed correlations (p value < 0.05)
# among these variables and vitamin D levels".
v = num(VD)
sig = 0
for name in ["Age", "BMI", "Dietary Calcium (mg)", "Dietary Vitamin D (IU)", "Sun Exposure (hours/week)"]:
    r, p = stats.pearsonr(v, num(name))
    sig += p < 0.05
    print(f"   Pearson r({VD}, {name}) = {r:+.3f}, p = {p:.2f}")
for name in ["Sex", "Race", "Location", "Season", "Medication", "Health Conditions", "Lifestyle Factors", LEVEL]:
    groups = [v[[i for i, x in enumerate(col(name)) if x == k]] for k in sorted(set(col(name)))]
    p = stats.f_oneway(*groups).pvalue
    sig += p < 0.05
    print(f"   one-way ANOVA of {VD} by {name}: p = {p:.2f}")
print(f"   comparisons with p < 0.05: {sig} of 13")

print("\n5. Vitamin D level against the deficiency label")
# The paper gives no cut-offs; 20 and 30 ng/mL are common clinical conventions, used here only
# to describe the file.
for lab in ("Sufficient", "Insufficient", "Deficient", "severly deficient'"):
    x = v[[i for i, l in enumerate(col(LEVEL)) if l == lab]]
    print(f"   {lab}: n = {len(x)}, mean {x.mean():.1f}, min {x.min():.2f}, max {x.max():.2f}, "
          f"share below 20 ng/mL {100 * (x < 20).mean():.0f}%")

print("\n6. The 13 \"severly deficient'\" labels")
lab = col(LEVEL)
idx = [i for i, l in enumerate(lab) if l == "severly deficient'"]
print(f"   rows: {', '.join(ids[i] for i in idx)}")
print(f"   all within the first {max(idx) + 1} rows; none after row {max(idx) + 1}")
# the label list used by replay.py gives 'Deficient' in each of these rows (see replay.py)
np.random.seed(42)
np.random.randint(18, 90, N)
np.random.choice(["Male", "Female"], N)
np.random.choice(["Caucasian", "African American", "Asian", "Hispanic", "Other"], N)
for _ in range(5):
    np.random.random_sample(N)
for opts in (["Urban", "Rural", "Suburban"], ["Winter", "Spring", "Summer", "Fall"],
             ["None", "Steroids", "Anticonvulsants", "Diuretics"],
             ["None", "Diabetes", "Hypertension", "Osteoporosis"],
             ["Sedentary", "Active", "Smoker", "Non-Smoker"]):
    np.random.choice(opts, N)
gen = np.random.choice(["Deficient", "Insufficient", "Sufficient"], N)
first = idx[-1] + 1
gdef = [i for i in range(first) if gen[i] == "Deficient"]
print(f"   generated 'Deficient' in rows 1-{first}: {len(gdef)}; published 'severly deficient'' "
      f"in those rows: {len(idx)}")
print(f"   so {len(gdef) - len(idx)} generated 'Deficient' cells in rows 1-{first} are published "
      f"unchanged: {[ids[i] for i in gdef if i not in idx]}")
print(f"   generated 'Deficient' in rows {first + 1}-{N}: "
      f"{int((gen[first:] == 'Deficient').sum())}, all published as 'Deficient': "
      f"{all(lab[i] == 'Deficient' for i in range(first, N) if gen[i] == 'Deficient')}")
other = [i for i in range(N) if i not in idx and lab[i] != gen[i]]
print(f"   other differences between the published and generated labels: {len(other)}")

print("\n7. Stream position (technical)")
# replay.py draws the file's columns in order from one seeded stream. The screen reports the
# first 'uniform' column as stream position 2617 of doubles after one 32-bit word was set aside;
# the three earlier calls consumed an odd number of words, so that alignment is 'w1'.
rs = np.random.RandomState(42)
rs.randint(0, 2 ** 16)   # one 32-bit word
u = rs.random_sample(3817)[2617:3817]
print(f"   {VD} == 5 + 65 * u (u: doubles 2617-3816 after one skipped word): "
      f"max |published - generated| = {np.abs(5 + 65 * u - np.array([float(x) for x in col(VD)])).max():.4f}"
      f" (printed to 2 decimals)")
