"""Counts what the first official statements left out about America's own part.

Run from anywhere: python3 -I count_left_out.py
Needs Python 3 and nothing else. It reads left-out-own-part.csv (the 39 actions
with a claim) and sets it beside the other three tests, in exaggerations.csv,
second-test.csv, and story-changes.csv.

Before the statement, the U.S. had attacked the other side, plotted against it in
secret, helped it in secret, or armed or encouraged its enemies. An American
record or a court confirms that, and the statement leaves it out.
"""
import collections
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = HERE if os.path.exists(os.path.join(HERE, "left-out-own-part.csv")) else os.path.join(os.path.dirname(HERE), "data")


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


rows = load("left-out-own-part.csv")
left = [r for r in rows if r["result"] != "nothing found"]
clear = [r for r in left if not r["close_call"]]
assert len({r["case"] for r in rows}) == len(rows) == 39


def name(r):
    return "%s %s" % (r["place"], r["start"][:7])


print("First statements that left out America's own part: %d of %d; without close calls %d" % (len(left), len(rows), len(clear)))
for label, some in (("all", left), ("without close calls", clear)):
    print("  by party, %s: R %d of %d, D %d of %d" % (
        label, sum(r["party"] == "R" for r in some), sum(r["party"] == "R" for r in rows),
        sum(r["party"] == "D" for r in some), sum(r["party"] == "D" for r in rows)))
parts = collections.Counter(p.strip() for r in left for p in r["rule_part"].split(","))
print("  by part of the rule (an action can have two):", dict(sorted(parts.items())))
print("  known in public at the time (a rough label):", dict(collections.Counter(r["public_then"] for r in left)))
for r in left:
    print("    %s (%s)%s" % (name(r), r["president"], "  [close call]" if r["close_call"] else ""))
print("  not counted:", "; ".join(name(r) for r in rows if r["result"] == "nothing found"))

# The same 39 actions on the other three tests.
ex = [r for r in load("exaggerations.csv") if r["source"] == "statement"]
inflated = {r["case_or_action"]: r["close_call"] for r in ex if r["result"] == "exaggerated"}
false = {r["case_or_action"] for r in ex if r["result"].startswith("false")}
short = {r["case"]: r["close_call"] for r in load("second-test.csv") if r["does_the_purpose_rest_on_claims_that_held_up"] != "yes"}
print("True claims fell short of the purpose: %d of 39; without close calls %d" % (len(short), sum(not v for v in short.values())))
moved = {r["case"]: r["close_call"] for r in load("story-changes.csv") if r["changed"] == "yes"}
mine = {r["case"]: r["close_call"] for r in left}
by_case = {r["case"]: r for r in rows}
for label, keep in (("counting every close call as a problem", lambda d: set(d)),
                    ("counting no close call as a problem", lambda d: {c for c, why in d.items() if not why})):
    three = set(by_case) - false - keep(short) - keep(inflated) - keep(moved)
    four = three - keep(mine)
    print("\n%s:" % label)
    print("  none of the first three problems: %d" % len(three))
    print("  none of the four: %d  %s" % (len(four), "; ".join(name(by_case[c]) for c in sorted(four, key=int))))
