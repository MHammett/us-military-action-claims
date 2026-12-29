"""Compare the two gradings in second-grading.csv.

Run from anywhere: python3 -I scripts/compare_grades.py
Needs Python 3 and nothing else. "hard" rows are the 26 claims about hidden or
future threats. "control" rows are ten easier claims mixed in as a check. Kappa is
Cohen's kappa, which is agreement beyond what chance alone would give.
"""
import collections
import csv
import os

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
with open(os.path.join(DATA, "second-grading.csv"), encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))


def agreement(name, group):
    first = collections.Counter(r["first_grade"] for r in group)
    second = collections.Counter(r["second_grade"] for r in group)
    n = len(group)
    same = sum(r["first_grade"] == r["second_grade"] for r in group)
    chance = sum(first[k] * second[k] for k in first) / n / n
    kappa = (same / n - chance) / (1 - chance) if chance < 1 else 1.0
    print(f"{name}: same grade on {same} of {n}, kappa {kappa:.2f}")


agreement("all 36", rows)
agreement("hidden or future threats", [r for r in rows if r["set"] == "hard"])
agreement("easier claims", [r for r in rows if r["set"] == "control"])
print("\nWhere they differed")
for r in rows:
    if r["first_grade"] != r["second_grade"]:
        print(f"  {r['place']}, {r['start'][:4]}: first {r['first_grade']} | second {r['second_grade']} "
              f"({r['second_confidence']} confidence) | now {r['grade_now']}")
