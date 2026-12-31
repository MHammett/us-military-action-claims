# Official reasons for U.S. military action: 70 claims, checked

Data behind two forthcoming mikehammett.net articles by Mike Hammett: one on how well the official reasons for U.S. military action have held up, and one on how U.S. interventions have turned out. The main list has the facts that presidents and their officials gave as reasons for 41 U.S. military actions from 1948 to 2017, what turned up later, and a grade for each one. A second list does the same for letters that presidents sent Congress from April 2017 through early November 2026.

## Results

| Kind of claim, 1948 to 2017 | Claims | Held up | Partly | Did not | Can't tell |
|---|---|---|---|---|---|
| An event | 38 | 37 | 0 | 1 | 0 |
| Who carried out an attack | 6 | 6 | 0 | 0 | 0 |
| Hidden weapons | 5 | 2 | 0 | 3 | 0 |
| Secret foreign involvement | 4 | 1 | 2 | 1 | 0 |
| An enemy's plans, or what would happen next | 17 | 5 | 3 | 5 | 4 |
| **The last three rows together (hidden or future threats)** | **26** | **8** | **5** | **9** | **4** |

The letters since April 2017 hold 11 claims about hidden or future threats. Five held up, five partly held up, and one did not.

### Did the true claims back the stated purpose?

"Held up" only means that a claim was true. A second test takes each of the 39 actions that came with a claim, quotes what the official said the force was for, and asks whether that purpose still stands on the claims that held up.

| Answer | Actions | Claims that held up | Which actions |
|---|---|---|---|
| Yes | 24 | 35 | The rest |
| In part | 11 | 13 | Lebanon 1958, Thailand 1962, Dominican Republic 1965, Cambodia 1970, Grenada 1983, Panama December 1989, Saudi Arabia 1990, Haiti 1994, Iraq 1998, Afghanistan and Sudan 1998, Libya 2011 |
| No | 4 | 3 | Taiwan 1955, Taiwan 1958, Vietnam 1964, Iraq 2003 |

The table names each action by the year of the official's statement. In the files, `start` is when the action began, so the row for Taiwan 1955 starts in 1954 and the row for Vietnam 1964 starts in 1962.

A yes means that every claim held up, or that the one that did not was an extra argument. In part means that some of the purpose leaned on a claim that failed, was only partly right, or cannot be settled. No means that the purpose itself did. A yes takes the official's own logic as given, so it does not say that the action was wise, lawful, or in proportion.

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

On December 29, 2026, the first model went back through the statement and the evidence behind every claim. No grade changed, and ten claims got better sources. It had made the grades itself, so that tested the sources and added no new opinion. That evening, a review of the article on official reasons, also by AI, led to better sources for two more claims on the main list (Iraq in 1991 and Kosovo in 1999). It also changed one grade on the list of letters. The claim that Nicolás Maduro led the Cartel de los Soles went from "did not hold up" to "partly held up," because reporting from outside the government backs one part of it. On December 30, a second reading of all 39 statements turned up one reason that the list had left out, and it is now the 70th claim. President Obama said in August 2014 that ISIS had neared Erbil, where Americans were working. It held up. The same model made the second test that day, and it has had no second grader. On December 31, another review by AI changed a second grade on the list of letters. The claim that Iran was still seeking the means to have nuclear weapons in March 2026 went from "did not hold up" to "partly held up," because the Associated Press had reported that Iran would not let UN inspectors into the bombed sites or hand over its uranium enriched close to weapons grade. No person has checked the grades or the second test.

The grades are judgment calls. Libya in 2011, Taiwan in 1954 and 1955, the Dominican Republic in 1965, and Cambodia in 1970 are the easiest to argue with. In the second test, they are Cambodia in 1970, Haiti in 1994, Iraq in 1998, Thailand in 1962, and both Taiwan cases.

## Layout

| Path | What it holds |
|---|---|
| `data/claims-worksheet.csv` | The main list, in 72 rows: 70 claims, and two actions that came with no factual claim. `case` numbers the actions, so an action with three claims has three rows |
| `data/second-test.csv` | The second test, one row per action, with the official's words on what the force was for and the reason for each answer |
| `data/claims-since-2017.csv` | The 11 claims from the letters to Congress, with the letter's own words |
| `data/war-powers-letters-2017-2026.csv` | The 27 letters, grouped into 15 actions |
| `data/second-grading.csv` | The second grading of 36 of the 70 claims, beside the first grades and the grades now |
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
- Links were checked on December 29, 2026, the two added next on December 30, and two more on December 31. Ten of the 173 sit on three sites that would not open in that check (UPI's archive, GV Wire, and the UN refugee agency). Six of the ten had been read earlier the same day, and other sources back what the other four say.

## License

The scripts (`scripts/`) are under the MIT License (`LICENSE`). Everything else written or compiled for this work (the lists, the grades, and this README) is under Creative Commons Attribution 4.0 International (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/): reuse it freely, with credit to Mike Hammett.

The linked sources stay under their own terms, which these licenses do not change.
