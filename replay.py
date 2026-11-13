"""Regenerate the VDD dataset of PMC11888904 from np.random.seed(42).

Paper: "Enhancing the prediction of vitamin D deficiency levels using an integrated approach of
deep learning and evolutionary computing", PeerJ Computer Science 2025, 11:e2698.
https://doi.org/10.7717/peerj-cs.2698

The supplementary file (peerj-cs-11-2698-s002.csv, transcribed in s002_vdd_dataset.csv) has 1,200
rows and 15 columns. This script regenerates 14 of them, 1,200 x 14 = 16,800 cells, with one
program: seed NumPy's legacy generator with 42 and draw the columns in file order,

    Age                  np.random.randint(18, 90, 1200)
    Sex, Race            np.random.choice(options, 1200)
    five measurements    np.random.uniform(low, high, 1200), printed rounded to 2 decimals
    Location ... VDD     np.random.choice(options, 1200)

13 cells of the last column ("VDD Deficiency Level") read "severly deficient'" where the
generator gives "Deficient". They are listed, not claimed (see README, "Not explained"). The
Patient ID column (P1..P1200) takes no draws.

Run:  python replay.py      (needs only numpy; writes compare.csv; exits non-zero if any claimed
                             cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 1200

# --- the generating recipe ---------------------------------------------------------------
np.random.seed(42)
RAW = {}   # exact draws, before rounding to the printed 2 decimals
RAW["Age"] = np.random.randint(18, 90, N)
RAW["Sex"] = np.random.choice(["Male", "Female"], N)
RAW["Race"] = np.random.choice(["Caucasian", "African American", "Asian", "Hispanic", "Other"], N)
RAW["Vitamin D Level (ng/mL)"] = np.random.uniform(5, 70, N)
RAW["BMI"] = np.random.uniform(18, 40, N)
RAW["Dietary Calcium (mg)"] = np.random.uniform(400, 1500, N)
RAW["Dietary Vitamin D (IU)"] = np.random.uniform(200, 800, N)
RAW["Sun Exposure (hours/week)"] = np.random.uniform(0, 30, N)
RAW["Location"] = np.random.choice(["Urban", "Rural", "Suburban"], N)
RAW["Season"] = np.random.choice(["Winter", "Spring", "Summer", "Fall"], N)
RAW["Medication"] = np.random.choice(["None", "Steroids", "Anticonvulsants", "Diuretics"], N)
RAW["Health Conditions"] = np.random.choice(["None", "Diabetes", "Hypertension", "Osteoporosis"], N)
RAW["Lifestyle Factors"] = np.random.choice(["Sedentary", "Active", "Smoker", "Non-Smoker"], N)
RAW["VDD Deficiency Level"] = np.random.choice(["Deficient", "Insufficient", "Sufficient"], N)

INTEGER = ["Age"]
DECIMAL = ["Vitamin D Level (ng/mL)", "BMI", "Dietary Calcium (mg)", "Dietary Vitamin D (IU)",
           "Sun Exposure (hours/week)"]
COLUMNS = list(RAW)

# the one published label that is not a generator output (listed, not claimed)
EDITED_LABEL = "severly deficient'"

# --- compare with the published values ----------------------------------------------------
with open(HERE / "s002_vdd_dataset.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == N, len(rows)

header = ["row", "Patient ID"]
for c in COLUMNS:
    header += [f"{c}_published", f"{c}_generated", f"{c}_diff"]
out = []
claimed = {c: 0 for c in COLUMNS}
ok = {c: 0 for c in COLUMNS}
not_claimed = []   # (Patient ID, column, published, generated)
failures = []

for i, r in enumerate(rows):
    line = [i + 1, r["Patient ID"]]
    for c in COLUMNS:
        pub_text = r[c]
        g = RAW[c][i]
        if c in INTEGER:
            gen_text, good = repr(int(g)), pub_text == str(int(g))
            diff = "0" if good else f"{int(pub_text) - int(g):d}"
        elif c in DECIMAL:
            gen_text = repr(float(g))
            d = float(pub_text) - float(g)
            good = abs(float(pub_text) - round(float(g), 2)) < 5e-9   # printed = round(draw, 2)
            diff = "0" if d == 0 else f"{d:.2e}"
        else:
            gen_text, good, diff = str(g), pub_text == str(g), ""
        if (c == "VDD Deficiency Level" and not good and pub_text == EDITED_LABEL
                and str(g) == "Deficient"):
            not_claimed.append((r["Patient ID"], c, pub_text, str(g)))
        else:
            claimed[c] += 1
            ok[c] += good
            if not good:
                failures.append((r["Patient ID"], c, pub_text, gen_text))
        line += [pub_text, gen_text, diff]
    out.append(line)

with open(HERE / "compare.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(header)
    w.writerows(out)

print("column: cells reproduced / cells claimed")
for c in COLUMNS:
    print(f"  {c}: {ok[c]} of {claimed[c]}")
print(f"\nNot claimed ({len(not_claimed)} cells in 'VDD Deficiency Level': published "
      f"{EDITED_LABEL!r}, generated 'Deficient'):")
print("  " + ", ".join(p for p, *_ in not_claimed))
for p, c, pub, gen in failures[:10]:
    print(f"MISMATCH {p} {c}: published {pub!r}, generated {gen!r}")

total_ok, total = sum(ok.values()), sum(claimed.values())
print(f"\n{total_ok} of {total} claimed cells reproduced ({len(not_claimed)} further cells listed, "
      f"not claimed).")
sys.exit(0 if total_ok == total else 1)
