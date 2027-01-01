"""How often a second, blind reader agreed with the first on three counts.

Run from anywhere: python3 -I compare_sorts.py
Needs Python 3 and nothing else. It reads second-sort.csv.

Both readers are AI models. The second was a different model. It was given the
written rules and the official statements, and it did not see the first answers.
"""
import collections
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = HERE if os.path.exists(os.path.join(HERE, "second-sort.csv")) else os.path.join(os.path.dirname(HERE), "data")
rows = list(csv.DictReader(open(os.path.join(DATA, "second-sort.csv"), encoding="utf-8", newline="")))
YES = {"exaggeration": {"exaggerated"}, "changed story": {"yes"},
       "case made first": {"Congress voted first", "public case, a month or more", "public case, less than that"}}


def kappa(pairs):
    n = len(pairs)
    same = sum(a == b for a, b in pairs) / n
    left, right = (collections.Counter(p[i] for p in pairs) for i in (0, 1))
    chance = sum(left[k] * right[k] for k in left) / n / n
    return (same - chance) / (1 - chance)


total = collections.Counter()
for count, yes in YES.items():
    for era in ("1948 to 2017", "since 2017"):
        g = [r for r in rows if r["count"] == count and r["actions"] == era]
        full = [(r["first_reader"], r["second_reader"]) for r in g]
        main = [(a in yes, b in yes) for a, b in full]
        agree = sum(a == b for a, b in main)
        total[era, "same"] += agree
        total[era, "all"] += len(g)
        print("%-16s %-13s yes or no: same on %d of %d (kappa %.2f), yes from the first %d, the second %d, both %d; every label: same on %d of %d"
              % (count, era, agree, len(g), kappa(main), sum(a for a, _ in main), sum(b for _, b in main),
                 sum(a and b for a, b in main), sum(a == b for a, b in full), len(g)))
        moved = [r["place"] for r in g if r["answer_now"] != r["first_reader"]]
        if moved:
            print("    answers changed afterward:", "; ".join(moved))
for era in ("1948 to 2017", "since 2017"):
    print("all three counts, %s: same on %d of %d, %.0f%%" % (era, total[era, "same"], total[era, "all"], 100 * total[era, "same"] / total[era, "all"]))
