"""Counts how often six other AI models agreed with the first answers on three counts.

Run from anywhere: python3 -I count_second_opinion.py
Needs Python 3 and nothing else. It reads second-opinion.csv.

A model agrees when its answer comes to the same yes or no as the first answer: a
real crisis came first or not, something was left out or not, and the true claims
were enough or not.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = HERE if os.path.exists(os.path.join(HERE, "second-opinion.csv")) else os.path.join(os.path.dirname(HERE), "data")
with open(os.path.join(DATA, "second-opinion.csv"), encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

for count in dict.fromkeys(r["count"] for r in rows):
    part = [r for r in rows if r["count"] == count]
    differ = [int(r["models_that_differ"]) for r in part]
    print("%s: %d actions" % (count, len(part)))
    print("  all six agreed with the first answer on %d, more than half on %d, an even split on %d" % (sum(d == 0 for d in differ), sum(d < 3 for d in differ), sum(d == 3 for d in differ)))
    print("  looked up at a source because two or more differed: %d" % sum(d >= 2 for d in differ))
    for r in part:
        if r["first_answer"] != r["answer_now"]:
            print("  changed: %s, %s, from \"%s\" to \"%s\"" % (r["place"], r["start"], r["first_answer"], r["answer_now"]))
