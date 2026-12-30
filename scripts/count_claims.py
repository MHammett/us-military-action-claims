"""Count the grades in the two lists of claims.

Run from anywhere: python3 -I scripts/count_claims.py
Needs Python 3 and nothing else. The rules for picking and grading a claim are in
the README.
"""
import collections
import csv
import os

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
GRADES = ["held up", "partly held up", "did not hold up", "can't tell"]
HEAD = ("claims", "held up", "partly", "did not", "can't tell")


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def line(label, counts):
    print("%-44s %6d %8d %7d %8d %11d" % (label, sum(counts.values()), *(counts[g] for g in GRADES)))


def table(rows, kinds):
    print("%-44s %6s %8s %7s %8s %11s" % ("", *HEAD))
    by_kind = {k: collections.Counter(r["grade"] for r in rows if r["claim_type"] == k) for k in kinds}
    for k in kinds:
        line(k, by_kind[k])
    assert sum(sum(c.values()) for c in by_kind.values()) == len(rows), "a claim has an unknown kind"
    return by_kind


rows = load("claims-worksheet.csv")
claims = [r for r in rows if r["claim_type"] != "none"]
print("1948 to 2017: %d actions, %d with a factual claim, %d claims" % (
    len({r["case"] for r in rows}), len({r["case"] for r in claims}), len(claims)))
kinds = ["an event", "who carried out an attack", "hidden weapons", "secret foreign involvement",
         "an enemy's plans or what would happen next"]
by_kind = table(claims, kinds)
line("the last three kinds together", sum((by_kind[k] for k in kinds[2:]), collections.Counter()))
unsourced = [r["case"] for r in claims if r["grade"] == "held up" and not r["evidence_url"]]
print("claims marked held up with no source:", unsourced or "none")

letters = load("war-powers-letters-2017-2026.csv")
since = load("claims-since-2017.csv")
print("\nLetters to Congress since April 2017: %d letters, %d actions, %d claims about hidden or future threats" % (
    len(letters), len({r["action"] for r in letters}), len(since)))
table(since, ["hidden weapons", "secret ties", "an enemy's plans or what would happen next"])
line("all of them", collections.Counter(r["grade"] for r in since))

test = load("second-test.csv")
key = "does_the_purpose_rest_on_claims_that_held_up"
print("\nDoes the stated purpose still stand on the claims that held up?")
for answer in ("yes", "in part", "no"):
    group = [r for r in test if r[key] == answer]
    print("%-44s %6d actions %4d claims that held up" % (answer, len(group), sum(int(r["held_up"]) for r in group)))
assert sum(int(r["held_up"]) for r in test) == sum(r["grade"] == "held up" for r in claims)
