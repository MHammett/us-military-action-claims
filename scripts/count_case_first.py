"""Count what came before each action: a vote, a public case, a hint, or nothing.

Run from anywhere: python3 -I count_case_first.py
Needs Python 3 and nothing else. It reads case-first.csv,
case-first-since-2017.csv, story-changes.csv, and story-changes-since-2017.csv.
"""
import collections
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = HERE if os.path.exists(os.path.join(HERE, "case-first.csv")) else os.path.join(os.path.dirname(HERE), "data")
ORDER = ["Congress voted first", "public case, a month or more", "public case, less than that",
         "only a vague warning first", "told as it began, or afterward", "kept from the public"]


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


rows, recent = load("case-first.csv"), load("case-first-since-2017.csv")
story = {r["case"]: r["changed"] for r in load("story-changes.csv")}
story_recent = {r["action"]: r["changed"] for r in load("story-changes-since-2017.csv")}

for name, data, key, changed in (("1948 to 2017", rows, "case", story), ("since 2017", recent, "action", story_recent)):
    print("%s: %d actions" % (name, len(data)))
    for label in ORDER:
        got = [r for r in data if r["what_came_first"] == label]
        known = [r for r in got if r[key] in changed]
        print("  %-32s %2d   story changed in %d of %d" % (
            label, len(got), sum(changed[r[key]] == "yes" for r in known), len(known)))
    first = [r for r in data if r["group"] in ("1", "2")]
    rest = [r for r in data if r["group"] in ("3", "4")]
    for label, got in (("made a case first", first), ("did not", rest)):
        known = [r for r in got if r[key] in changed]
        print("  %-32s %2d   story changed in %d of %d" % (
            label, len(got), sum(changed[r[key]] == "yes" for r in known), len(known)))
    print()

labels = collections.Counter(r["what_came_first"] for r in rows)
strict = labels[ORDER[0]] + labels[ORDER[1]]
loose = strict + labels[ORDER[2]] + labels[ORDER[3]]
print("range for 1948 to 2017: %d if only a vote or a month-long case counts, %d if every vague warning counts too" % (strict, loose))
short = sorted((int(r["days_ahead"]), r["place"], r["first_act_date"][:4]) for r in rows if r["what_came_first"] == ORDER[2])
print("days of notice in the short cases:", ", ".join("%d (%s %s)" % x for x in short))
no_vote = [r for r in rows if r["group"] != "1"]
backed = [r for r in no_vote if r["backed_later_in_law"]]
print("started without a vote: %d; later backed in law by both chambers: %d (%s)" % (
    len(no_vote), len(backed), ", ".join("%s %s" % (r["place"], r["first_act_date"][:4]) for r in backed)))
print("close calls marked: %d of %d, and %d of %d since 2017" % (
    sum(bool(r["close_call"]) for r in rows), len(rows), sum(bool(r["close_call"]) for r in recent), len(recent)))
