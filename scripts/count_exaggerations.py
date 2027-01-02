"""Count the exaggerations in exaggerations.csv.

Run from anywhere: python3 -I count_exaggerations.py
Needs Python 3 and nothing else.

The rule was written on December 31, 2026, before any statement was sorted.
Exaggerated means that something real was behind the official's words, and the
words made it bigger, worse, closer, surer, or better connected than the evidence
supports:
  size       a number more than 25% above the best outside figure and above the
             top of the outside range, or an extent that outside evidence narrows
  nature     what was there is described as something worse than outside evidence, or
             the government's own records, show
  links      a real enemy is tied to a bigger one, and the tie lacks support
  certainty  it is said as known, and the government's own records from the time
             show doubt about that point
  time       a danger is put closer than the evidence shows
Left out: adjectives with no fact to test, rounding, goals, values, promises,
background that is not part of the reason, and quotes of other people. Intent is
not judged. An action counts once, however many facts its statement stretched.

The last lines compare this count with the grades, the second test, and the count
of changed stories, from the files next to it.
"""
import collections
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = HERE if os.path.exists(os.path.join(HERE, "exaggerations.csv")) else os.path.join(os.path.dirname(HERE), "data")
rows = list(csv.DictReader(open(os.path.join(DATA, "exaggerations.csv"), encoding="utf-8", newline="")))
for source, label in (("statement", "1948 to 2017, first statements"), ("letter", "since 2017, letters to Congress")):
    g = [r for r in rows if r["source"] == source]
    ex = [r for r in g if r["result"] == "exaggerated"]
    clear = [r for r in ex if not r["close_call"]]
    print("%s: exaggerated in %d of %d actions; %d of them close calls, %d without them"
          % (label, len(ex), len(g), len(ex) - len(clear), len(clear)))
    print("  all results:", dict(collections.Counter(r["result"] for r in g)))
    print("  kinds:", dict(collections.Counter(k for r in ex for k in r["kinds"].split("; "))))
    for name, sub in (("all", ex), ("without close calls", clear)):
        print("  by party, %s: R %d of %d, D %d of %d" % (name,
              sum(r["party"] == "R" for r in sub), sum(r["party"] == "R" for r in g),
              sum(r["party"] == "D" for r in sub), sum(r["party"] == "D" for r in g)))
        print("  presidents, %s: %d of %d" % (name, len({r["president"] for r in sub}), len({r["president"] for r in g})),
              sorted({r["president"] for r in sub}))
    d = [r for r in ex if r["doubt_inside_by_then"]]
    print("  someone inside had said less or had doubts by then: %d of %d; without close calls %d of %d"
          % (len(d), len(ex), sum(not r["close_call"] for r in d), len(clear)))
    for r in ex:
        print("    %s, %s (%s): %s%s" % (r["place"], r["start_or_letter_date"][:4], r["president"], r["kinds"],
                                         "  [close call]" if r["close_call"] else ""))


def load(name):
    return list(csv.DictReader(open(os.path.join(DATA, name), encoding="utf-8", newline="")))


ex = [r for r in rows if r["source"] == "statement" and r["result"] == "exaggerated"]
grades = collections.defaultdict(set)
for c in load("claims-worksheet.csv"):
    grades[c["case"]].add(c["grade"])
hidden = [r for r in ex if grades[r["case_or_action"]] == {"held up"}]
print("\nExaggerated, although every graded claim held up: %d" % len(hidden), [r["place"] + " " + r["start_or_letter_date"][:4] for r in hidden])
false = {r["case_or_action"] for r in rows if r["source"] == "statement" and r["result"].startswith("false")}
short = {r["case"]: r["close_call"] for r in load("second-test.csv") if r["does_the_purpose_rest_on_claims_that_held_up"] != "yes"}
changes = [r for r in load("story-changes.csv") if r["changed"] == "yes"]
print("Exaggerated, and the true claims fell short of the purpose: %d" % len({r["case_or_action"] for r in ex} & set(short)))
every = {r["case_or_action"]: r for r in rows if r["source"] == "statement"}
for label, some, moved, fell in (("counting every close call as a problem", ex, changes, set(short)),
                           ("counting no close call as a problem", [r for r in ex if not r["close_call"]], [r for r in changes if not r["close_call"]], {c for c, why in short.items() if not why})):
    ok = set(every) - false - fell - {r["case_or_action"] for r in some} - {r["case"] for r in moved}
    print("None of the three problems, %s: %d of %d" % (label, len(ok), len(every)),
          sorted(every[c]["place"] + " " + every[c]["start_or_letter_date"][:7] for c in ok))
