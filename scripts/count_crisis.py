"""Counts the 43 U.S. actions by what was already happening when the U.S. went in.

Run from anywhere: python3 -I count_crisis.py
Needs Python 3 and nothing else. It reads what-was-happening.csv and sets it beside
the other tests of official reasons, in story-changes.csv, exaggerations.csv,
second-test.csv, left-out-own-part.csv, and claims-worksheet.csv.

An action began with a real crisis if an attack on Americans, the invasion or
shelling of another country, or mass killing, famine, or flight was already under
way, by a source outside the U.S. government, and the first job was to deal with it.
"""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = HERE if os.path.exists(os.path.join(HERE, "what-was-happening.csv")) else os.path.join(os.path.dirname(HERE), "data")


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def fisher(a, b, c, d):
    """Two-sided Fisher exact test for the table [[a, b], [c, d]]."""
    n, r1, c1 = a + b + c + d, a + b, a + c
    p = lambda x: math.comb(c1, x) * math.comb(n - c1, r1 - x) / math.comb(n, r1)
    return sum(p(x) for x in range(max(0, r1 - (n - c1)), min(r1, c1) + 1) if p(x) <= p(a) * (1 + 1e-9))


def ahead(rows):
    scored = [r for r in rows if r["came_out_ahead"]]
    return sum(r["came_out_ahead"] == "yes" for r in scored), len(scored)


rows = load("what-was-happening.csv")
crisis = [r for r in rows if r["pile"] == "answered it"]
other = [r for r in rows if r["pile"] != "answered it"]
clear = lambda part: [r for r in part if not r["close_call"]]
close = lambda part: [r for r in part if r["close_call"]]
name = lambda r: r["place"] + " " + r["start"][:4] + ("*" if r["close_call"] else "")
assert len({r["case"] for r in rows}) == len(rows) == 43

print("%d actions. First job was to deal with something already under way: %d (%d close calls). Political or preventive: %d (%d close calls)"
      % (len(rows), len(crisis), len(close(crisis)), len(other), len(close(other))))
print("If every close call went one way, the first group would be %d to %d" % (len(clear(crisis)), len(crisis) + len(close(other))))
for kind in dict.fromkeys(r["what_was_under_way"] for r in crisis):
    part = [r for r in crisis if r["what_was_under_way"] == kind]
    print("  %s: %d, ahead %d of %d  %s" % ((kind, len(part)) + ahead(part) + ("; ".join(map(name, part)),)))
print("  political or preventive: %d, ahead %d of %d  %s" % ((len(other),) + ahead(other) + ("; ".join(map(name, other)),)))
print("U.S. came out ahead: %d of %d against %d of %d; clear calls only, %d of %d against %d of %d"
      % (ahead(crisis) + ahead(other) + ahead(clear(crisis)) + ahead(clear(other))))
for answer in ("yes", "partly"):
    part = [r for r in crisis if r["grew_into_a_political_job"] == answer]
    print("Grew into a political job, %s: %d  %s" % (answer, len(part), "; ".join(map(name, part))))

# The 39 actions with a stated reason: does the split line up with the other counts?
first, second = {r["case"] for r in crisis}, {r["case"] for r in other}
changed = {r["case"]: r["changed"] == "yes" for r in load("story-changes.csv")}
inflated = {r["case_or_action"]: r["result"] == "exaggerated" for r in load("exaggerations.csv") if r["source"] == "statement"}
short = {r["case"]: r["does_the_purpose_rest_on_claims_that_held_up"] != "yes" for r in load("second-test.csv")}
left = {r["case"]: r["result"] != "nothing found" for r in load("left-out-own-part.csv")}
print("\nThe 39 actions with a stated reason, crisis against the rest:")
for label, test in (("the story changed later", changed), ("a real danger made bigger", inflated),
                    ("true claims fell short", short), ("America's own part left out", left)):
    a, b = [test[c] for c in test if c in first], [test[c] for c in test if c in second]
    print("  %-28s %d of %d against %d of %d  (p = %.3f)" % (label, sum(a), len(a), sum(b), len(b), fisher(sum(a), len(a) - sum(a), sum(b), len(b) - sum(b))))
held = lambda group: [c["grade"] == "held up" for c in load("claims-worksheet.csv") if c["case"] in group and c["claim_type"] != "none"]
a, b = held(first), held(second)
print("  %-28s %d of %d against %d of %d  (p = %.3f)" % ("claims that held up", sum(a), len(a), sum(b), len(b), fisher(sum(a), len(a) - sum(a), sum(b), len(b) - sum(b))))
