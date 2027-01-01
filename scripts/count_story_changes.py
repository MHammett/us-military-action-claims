"""Count the changed stories and the staged incidents.

Run from anywhere: python3 -I count_story_changes.py
Needs Python 3 and nothing else. It reads story-changes.csv,
story-changes-since-2017.csv, staged-incidents.csv, and second-test.csv.

A story changed if a president, a cabinet-level official, or an official U.S.
document set a new or bigger goal, gave a new main reason, or took back a fact,
while U.S. forces were still in the action or within a year of the first
official word.
"""
import collections
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = HERE if os.path.exists(os.path.join(HERE, "story-changes.csv")) else os.path.join(os.path.dirname(HERE), "data")


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def lasted_longer(row, days):
    return row["end"] == "ongoing" or int(row["days_long"]) > days


def fisher(a, b, c, d):
    """Two-sided Fisher exact test for a 2 by 2 table."""
    n, row, col = a + b + c + d, a + b, a + c

    def p(x):
        return math.comb(row, x) * math.comb(n - row, col - x) / math.comb(n, col)

    return sum(p(x) for x in range(max(0, col - (n - row)), min(row, col) + 1) if p(x) <= p(a) * 1.0000001)


rows = load("story-changes.csv")
changed = [r for r in rows if r["changed"] == "yes"]
print("1948 to 2017: the story changed in %d of %d actions" % (len(changed), len(rows)))
print("  first change:", dict(collections.Counter(r["kind_of_first_change"] for r in changed)))
close = [r for r in changed if r.get("close_call")]
print("  close calls: %d; without them, %d of %d changed" % (len(close), len(changed) - len(close), len(rows)))
days = sorted((int(r["days_until_the_change"]), r["place"], r["start"][:4]) for r in changed)
print("  days until the first change:")
for d in days:
    print("    %5d  %s, action that began in %s" % d)
for limit in (40, 100, 365):
    print("  within %d days: %d" % (limit, sum(d[0] <= limit for d in days)))
for cut in (183, 365):
    long_ = [r for r in rows if lasted_longer(r, cut)]
    short = [r for r in rows if not lasted_longer(r, cut)]
    a, c = (sum(r["changed"] == "yes" for r in g) for g in (long_, short))
    print("  lasted more than %d days: %d of %d changed; the rest: %d of %d (Fisher p = %.4f)"
          % (cut, a, len(long_), c, len(short), fisher(a, len(long_) - a, c, len(short) - c)))
second = {r["case"]: r["does_the_purpose_rest_on_claims_that_held_up"] for r in load("second-test.csv")}
for answer in ("yes", "in part", "no"):
    group = [r for r in rows if second[r["case"]] == answer]
    print("  second test '%s': %d of %d changed" % (answer, sum(r["changed"] == "yes" for r in group), len(group)))

newer = load("story-changes-since-2017.csv")
print("since 2017: the story changed in %d of %d actions; close calls: %d" % (
    sum(r["changed"] == "yes" for r in newer), len(newer), sum(bool(r["close_call"]) for r in newer if r["changed"] == "yes")))
for r in newer:
    if r["changed"] == "yes":
        print("    %5d  %s" % (int(r["days_until_the_change"]), r["action_name"]))

staged = load("staged-incidents.csv")
listed = [r for r in staged if r["on_the_two_lists"].startswith("yes")]
print("behind the 41 listed actions:", dict(collections.Counter(r["kind"] for r in listed)))
print("everything else:", dict(collections.Counter(r["kind"] for r in staged if r not in listed)))
