# Official reasons for U.S. military action: 69 claims, checked

Data behind a forthcoming mikehammett.net article by Mike Hammett on how U.S. military interventions have turned out. The main list has the facts that presidents and their officials gave as reasons for 41 U.S. military actions from 1948 to 2017, what turned up later, and a grade for each one. A second list does the same for letters that presidents sent Congress from April 2017 through early November 2026.

## Results

| Kind of claim, 1948 to 2017 | Claims | Held up | Partly | Did not | Can't tell |
|---|---|---|---|---|---|
| An event | 37 | 36 | 0 | 1 | 0 |
| Who carried out an attack | 6 | 6 | 0 | 0 | 0 |
| Hidden weapons | 5 | 2 | 0 | 3 | 0 |
| Secret foreign involvement | 4 | 1 | 2 | 1 | 0 |
| An enemy's plans, or what would happen next | 17 | 5 | 3 | 5 | 4 |
| **The last three rows together (hidden or future threats)** | **26** | **8** | **5** | **9** | **4** |

The letters since April 2017 hold 11 claims about hidden or future threats. Five held up, three partly held up, and three did not.

## How the actions were picked

The 41 actions come from two published lists, so nobody chose them for this article: the 35 American cases in [Patricia Sullivan and Michael Koch's data on military interventions](https://plsullivan.web.unc.edu/wp-content/uploads/sites/1570/2011/09/MIPS_codebook_Sullivan.pdf) (Appendix D) and the 12 actions that [Gallup compared in April 2017](https://news.gallup.com/poll/208334/support-syria-strikes-rates-low-historical-context.aspx). Six are on both. Gallup treats the 1998 strikes on Afghanistan and Sudan as one action, and so does this list.

The letters come from New York University's [War Powers Resolution Reporting Project](https://warpowers.lawandsecurity.org/). They are the 27 that reported actual or imminent fighting after Gallup's list ends in April 2017, through the project's update of November 2, 2026.

## How a claim was picked and graded

The claims are the facts given as reasons in the first presidential address that explained the action, or in the first official statement if there was no address. Goals, values, and legal arguments are left out. Facts that make up one reason count as one claim.

| Grade | What it means |
|---|---|
| Held up | Someone outside the U.S. government backs it, such as the UN, a court, another government, the other side, or reporters and scholars |
| Partly held up | One part has that backing, and another part does not |
| Did not hold up | Better evidence says otherwise |
| Can't tell | Nothing outside the U.S. government settles it, usually because force was used before the feared thing could happen |

U.S. records can count against a claim but not for it.

## Who graded it, and what that is worth

An AI model did the first grading, working from the sources. A second AI grader, in a separate session with no web access, graded the 26 claims about hidden or future threats without seeing those grades and agreed on 20 of them. It also agreed on all ten easier claims mixed in as a check. Looking up the sources behind the six differences changed three grades. The second grader worked from memory, and most of its written reasons were never checked against a source, so `second-grading.csv` gives its grades and leaves the reasons out.

On December 29, 2026, the first model went back through the statement and the evidence behind every claim. No grade changed, and ten claims got better sources. It had made the grades itself, so that tested the sources and added no new opinion. No person has checked the grades.

The grades are judgment calls. Libya in 2011, Taiwan in 1954 and 1955, the Dominican Republic in 1965, Kosovo in 1999, and Cambodia in 1970 are the easiest to argue with.

## Layout

| Path | What it holds |
|---|---|
| `data/claims-worksheet.csv` | The main list, in 71 rows: 69 claims, and two actions that came with no factual claim. `case` numbers the actions, so an action with three claims has three rows |
| `data/claims-since-2017.csv` | The 11 claims from the letters to Congress, with the letter's own words |
| `data/war-powers-letters-2017-2026.csv` | The 27 letters, grouped into 15 actions |
| `data/second-grading.csv` | The second grading of 36 of the 69 claims, beside the first grades and the grades now |
| `scripts/` | Two short scripts that recount every total here. Python 3, standard library only |

Where a cell holds more than one link, they are separated by a semicolon with a space on each side.

## Rerunning the counts

```
python3 -I scripts/count_claims.py
python3 -I scripts/compare_grades.py
```

## Limits

- Neither list includes covert operations, so these totals do not measure how often the government misleads.
- Only the first explanation of each action was tested. Reasons that officials added later are not counted.
- The groups that matter most are small. Five claims are about hidden weapons, and four are about secret foreign involvement.
- Links were checked on December 29, 2026. Ten of the 165 sit on three sites that would not open in that check (UPI's archive, GV Wire, and the UN refugee agency). Six of the ten had been read earlier the same day, and other sources back what the other four say.

## License

The scripts (`scripts/`) are under the MIT License (`LICENSE`). Everything else written or compiled for this work (the lists, the grades, and this README) is under Creative Commons Attribution 4.0 International (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/): reuse it freely, with credit to Mike Hammett.

The linked sources stay under their own terms, which these licenses do not change.
