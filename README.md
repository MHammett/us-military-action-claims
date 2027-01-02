# Official reasons for U.S. military action: 70 claims, checked

Data behind a forthcoming five-part mikehammett.net series by Mike Hammett on U.S. foreign intervention. Part 3, on how well the official reasons have held up, uses nearly all of it, and parts 1, 4, and 5 use some of the counts. The main list has the facts that presidents and their officials gave as reasons for 41 U.S. military actions from 1948 to 2017, what turned up later, and a grade for each one. A second list does the same for letters that presidents sent Congress from April 2017 through early November 2026.

## Results

| Kind of claim, 1948 to 2017 | Claims | Held up | Partly | Did not | Can't tell |
|---|---|---|---|---|---|
| An event | 38 | 35 | 2 | 1 | 0 |
| Who carried out an attack | 6 | 6 | 0 | 0 | 0 |
| Hidden weapons | 5 | 2 | 0 | 3 | 0 |
| Secret foreign involvement | 4 | 2 | 2 | 0 | 0 |
| An enemy's plans, or what would happen next | 17 | 5 | 5 | 2 | 5 |
| **The last three rows together (hidden or future threats)** | **26** | **9** | **7** | **5** | **5** |

The two events that partly held up were real, and a president added something to each: Panama in December 1989 and Erbil, Iraq, in 1996.

The letters since April 2017 hold 11 claims about hidden or future threats. Five held up, five partly held up, and one did not.

### Did the first reading miss anything?

Yes. On the evening of December 31, 2026, the same statements and letters were read again for any fact or forecast that the official vouched for, used as a reason or as the danger to be stopped, and tied to a person, a place, or an act. That turned up 21 more claims, which are in `data/broader-claims.csv`. The table above keeps to the first reading.

| Claims about hidden or future threats | Claims | Held up | Partly | Did not | Can't tell |
|---|---|---|---|---|---|
| In the statements, first reading | 26 | 9 | 7 | 5 | 5 |
| In the statements, second reading | 17 | 4 | 5 | 1 | 7 |
| **In the statements, both** | **43** | **13** | **12** | **6** | **12** |
| In the letters, both | 13 | 5 | 6 | 2 | 0 |

The other two are events, and both were real. The second reading has the same rule for grades and the same single grader, and a third one would probably find more.

### Did the true claims back the stated purpose?

"Held up" only means that a claim was true. A second test takes each of the 39 actions that came with a claim, quotes what the official said the force was for, and asks whether that purpose still stands on what held up.

| Answer | Actions | Claims that held up | Which actions |
|---|---|---|---|
| Yes | 27 | 38 | The rest |
| In part | 9 | 10 | Taiwan 1955, Dominican Republic 1965, Cambodia 1970, Grenada 1983, Panama December 1989, Haiti 1994, Iraq 1998, Afghanistan and Sudan 1998, Libya 2011 |
| No | 3 | 2 | Taiwan 1958, Vietnam 1964, Iraq 2003 |

The table names each action by the year of the official's statement. In the files, `start` is when the action began, so the row for Taiwan 1955 starts in 1954 and the row for Vietnam 1964 starts in 1962.

A yes means that every claim held up, or that the part that did not was an extra argument (Thailand in 1962, Saudi Arabia in 1990, Somalia in 1992, and Erbil in 1996). In part means that some of the purpose leaned on a claim that failed, was only partly right, or cannot be settled. No means that the purpose itself did. A yes takes the official's own logic as given, so it does not say that the action was wise, lawful, or in proportion.

So the true claims fell short in 12 of the 39. Haiti, Libya, and the 1998 strikes on Afghanistan and Sudan are close calls, and without them it is nine.

### Was a real danger made bigger?

A claim can hold up and still be blown up, because the grades set aside details that the reason did not need. So each first statement was also checked for exaggeration. Something real had to be behind the words, and the words had to make it bigger, worse, closer, surer, or better connected than the evidence supports. For a number, that means more than 25% above the best outside figure and above the top of the outside range. The rule was written before the sorting. Goals, values, promises, background, and quotes of other people are left out, and so is intent, so an honest mistake counts.

| First statements | Actions | A real danger made bigger | Without the close calls |
|---|---|---|---|
| On the main list, 1948 to 2017 | 39 | 15 | 9 |
| Under Republican presidents | 21 | 8 | 6 |
| Under Democratic presidents | 18 | 7 | 3 |
| In letters to Congress, April 2017 to 2024 | 7 | 0 | 0 |
| In letters to Congress, 2025 and 2026 | 8 | 4 | 2 |

In nine of the 15, records from inside the government show that someone had said less, or had doubts, by the time the president spoke. One more statement on the main list was false with nothing real behind it (Vietnam in August 1964), and one cannot be settled (Haiti in 1994).

The 15 overlap with the grades and the second test. In four of them, every graded claim held up. Nine are also among the 12 whose true claims fell short of the purpose. Fourteen of the 39 first statements had none of the three problems: true claims that fell short, a danger made bigger, or a story that changed later. If no close call counts as a problem, it is 22.

Officials exaggerated at other times too. This covers only the first statement about each action, because nobody can list every statement.

### Was any of it staged?

A false flag is an attack or other act that a government stages and blames on someone else. It counts here only when a document, a confession, a court, or an independent investigation shows it. **None has been shown to be behind any of the 41 actions.** That does not prove that there were none, because one that fooled everybody would look like an ordinary event on this list.

`data/staged-incidents.csv` has 20 rows on what turned up instead.

| What turned up | Rows | Where |
|---|---|---|
| An accusation of staging that an outside body rejected | 4 | South Korea 1950, Bosnia 1995, Kosovo 1999, Syria 2017 |
| An event that did not happen | 1 | Vietnam, August 4, 1964 |
| Something hidden, reworded, planted, arranged, or forged around a real event | 5 | Vietnam, August 2, 1964; Dominican Republic 1965; Libya 1986; Kuwait 1990; Iraq 2003 |
| Since 2017: two rejected accusations and two open disputes over who attacked | 4 | Syria 2018, the Caribbean 2025, Iraq in December 2019, Iran in June 2026 |
| Staged by U.S. agents in covert operations, which neither list includes | 3 | Iran 1953, Guatemala 1954, Cuba 1961 |
| U.S. plans that were never carried out | 2 | Syria 1957, Cuba 1962 |
| Another country's, for comparison | 1 | Germany in Poland, 1939 |

### Did the story change later?

The first explanation of each action was compared with what officials said afterward. The story changed if a president, a cabinet-level official, or an official U.S. document set a new or bigger goal, gave a new main reason, or took back a fact used to explain the action. The change had to come while U.S. forces were still in the action or within a year of the first official word. A change of emphasis, a goal that got smaller, a change made only in secret, and a new reason from someone below cabinet level do not count.

| Actions | How many | Story changed |
|---|---|---|
| On the main list, 1948 to 2017 | 39 | 18 |
| In letters to Congress since 2017 | 15 | 3 |

Of the 18, the first change was a new goal in ten, a new main reason in five, and a fact taken back in three. Seven came within four weeks and 14 within a year. They came under eight presidents, four from each party. Each action counts once, however many times its story moved. Later statements were found by searching the American Presidency Project for the place and reading the sentences about goals and reasons, so both numbers may miss some. Eight of the 18 are easy to argue with, and the `close_call` column says why. Without them, it is 10. So is one of the three since 2017.

### Did the first statement leave out America's own part?

A statement can be true and still leave out what the U.S. had already done. An action counts here if both of these are true.

1. Before the statement, the U.S. had attacked the government, group, or territory that the statement names as the danger (a), secretly tried to overthrow that government or kill its leader (b), secretly paid, armed, or informed it (c), or secretly armed or publicly urged on its opponents in the same fight (d). A U.S. government source or a court confirms that now.
2. The statement does not tell the listener. Naming the act in even one sentence clears it.

"That government" means the same ruler or ruling party. The rule was written before the statements were read for it.

| First statements, 1948 to 2017 | Actions | Left something out | Without the close calls |
|---|---|---|---|
| All | 39 | 24 | 15 |
| Under Republican presidents | 21 | 15 | 10 |
| Under Democratic presidents | 18 | 9 | 5 |

Eight of the 24 are about Saddam Hussein's Iraq, so they share much of the same evidence. Anything still secret cannot be counted, so the number may be low. Leaving something out is not a lie, and it does not make the danger any less real. The `public_then` column is only a rough label.

Three of the 39 first statements had none of the four problems: Greece in 1948, Jordan in 1970, and Bosnia in 1995. If no close call counts as a problem, it is 14.

### Was a real crisis already under way?

This count adds the two world wars, for 43 actions. An action goes in one of the first three rows if one of those things was already happening where the U.S. acted, by a source outside the U.S. government, and the first job was to deal with it. An attack or mass harm had to have come in the 12 months before, and mass harm means at least 1,000 civilians dead or 100,000 people driven from their homes. The rule was written before the sorting.

| What the U.S. was responding to | Actions | Close calls | U.S. came out ahead |
|---|---|---|---|
| An attack on Americans | 6 | 1 | 4 of 5 |
| Another country being invaded or shelled | 6 | 4 | 3 of 6 |
| Mass killing, famine, or flight | 8 | 4 | 6 of 7 |
| **All three** | **20** | **9** | **13 of 18** |
| None of those | 23 | 8 | 14 of 21 |

If every close call went one way, the first group would be anywhere from 11 to 28. In eight of the 20, the U.S. went on to bring down a government, build one, or fight for one: World War II, South Korea, Lebanon in 1982, Somalia in 1992, Bosnia, Kosovo, Afghanistan in 2001, and Libya in 2011. Motives were not tested.

The last column uses the outcome codes in [Tufts University's Military Intervention Project](https://github.com/dw-data/us-foreign-policy), matched by hand, where the U.S. won or got the other side to yield. It leaves out four actions with no clear result.

### What came before the force?

Each action was also sorted by what Congress and the public had been told before the first U.S. strike, landing, or deployment. It goes in the first row that fits. The rule was written before the sorting, and three clarifications were added while it was under way.

| What came first | On the main list, 1948 to 2017 | Story changed later | In letters since 2017 | Story changed later |
|---|---|---|---|---|
| Congress voted for it | 6 | 2 of 6 | 0 | |
| Officials made a public case, more than once, starting a month or more ahead | 5 | 2 of 5 | 4 | 2 of 4 |
| Officials made a public case with less notice than that | 12 | 6 of 11 | 4 | 1 of 4 |
| Only a vague warning | 5 | 2 of 5 | 0 | |
| The first explanation came as it began, or afterward | 10 | 4 of 10 | 7 | 0 of 7 |
| Hidden or denied while it went on, or for at least a year | 3 | 2 of 2 | 0 | |
| **All** | **41** | **18 of 39** | **15** | **3 of 15** |

A public case means that the president, a cabinet-level official, or the UN ambassador said at least one day ahead that force would or might be used, and why. "All options are open" and a refusal to rule force out count as a vague warning. A vote counts only if both chambers passed it, and a law passed earlier counts only if the president relied on it. That gives 23 of the 41 a case beforehand. It is 11 if only a vote or a month-long case counts, and 28 if every vague warning counts too. The `close_call` column explains the rows that are easiest to argue with.

Of the 35 on the main list that began without a vote, five were later backed by a law: Taiwan (1955), Vietnam (1964), Lebanon (1983), northern Iraq (1991), and Somalia (1993, with a cutoff date).

## How the actions were picked

The 41 actions come from two published lists, so nobody chose them for this article: the 35 American cases in [Patricia Sullivan and Michael Koch's data on military interventions](https://plsullivan.web.unc.edu/wp-content/uploads/sites/1570/2011/09/MIPS_codebook_Sullivan.pdf) (Appendix D) and the 12 actions that [Gallup compared in April 2017](https://news.gallup.com/poll/208334/support-syria-strikes-rates-low-historical-context.aspx). Six are on both. Gallup treats the 1998 strikes on Afghanistan and Sudan as one action, and so does this list.

The letters come from New York University's [War Powers Resolution Reporting Project](https://warpowers.lawandsecurity.org/). They are the 27 that reported actual or imminent fighting after Gallup's list ends in April 2017, through the project's update of November 2, 2026.

## How a claim was picked and graded

The claims are the facts given as reasons in the first presidential address that explained the action, or in the first official statement if there was no address. Goals, values, and legal arguments are left out. Facts that make up one reason count as one claim.

The grade follows the official's own words, which are in the `words_in_the_statement` column. Where one part of those words has outside backing and another part does not, the claim partly held up. A part counts only if the reason for force needs it. Evidence that the official offered for a claim is not a part, and neither is a detail such as a troop count.

| Grade | What it means |
|---|---|
| Held up | Someone outside the U.S. government backs it, such as the UN, a court, another government, the other side, or reporters and scholars |
| Partly held up | One part has that backing, and another part does not |
| Did not hold up | Better evidence says otherwise |
| Can't tell | Nothing outside the U.S. government settles it, usually because force was used before the feared thing could happen |

U.S. records can count against a claim but not for it.

## Who graded it, and what that is worth

An AI model did the first grading, working from the sources. A second AI grader, in a separate session with no web access, graded the 26 claims about hidden or future threats without seeing those grades and agreed on 20 of them. It also agreed on all ten easier claims mixed in as a check. Looking up the sources behind the six differences changed three grades. The second grader worked from memory, and most of its written reasons were never checked against a source, so `second-grading.csv` gives its grades and leaves the reasons out.

On December 29, 2026, the first model went back through the statement and the evidence behind every claim. No grade changed, and ten claims got better sources. It had made the grades itself, so that tested the sources and added no new opinion. That evening, a review of the article on official reasons, also by AI, led to better sources for two more claims on the main list (Iraq in 1991 and Kosovo in 1999). It also changed one grade on the list of letters. The claim that Nicolás Maduro led the Cartel de los Soles went from "did not hold up" to "partly held up," because reporting from outside the government backs one part of it. On December 30, a reread of all 39 statements turned up one reason that the list had left out, and it is now the 70th claim. President Obama said in August 2014 that ISIS had neared Erbil, where Americans were working. It held up. The same model made the second test that day. On December 31, another review by AI changed a second grade on the list of letters. The claim that Iran was still seeking the means to have nuclear weapons in March 2026 went from "did not hold up" to "partly held up," because the Associated Press had reported that Iran would not let UN inspectors into the bombed sites or hand over its uranium enriched close to weapons grade. Later that day, the first model graded every claim on the main list again, this time on the official's exact words and with a search for evidence on both sides. Two of the short claims on the list had left out part of what the president said. Seven grades changed. Taiwan in 1955, Cambodia in 1970, and Iraq's ties to terrorists in 2003 went from "did not hold up" to "partly held up." Outside help in Lebanon in 1958 went from "partly held up" to "held up." The massacre feared in Benghazi in 2011 went from "did not hold up" to "can't tell," because the air campaign began before anyone could find out. The events in Panama in December 1989 and Erbil in 1996 went from "held up" to "partly held up." Of the 12 grades that have changed on the two lists since the first grading, ten moved in the officials' favor and two moved against them. The second grader worked from the short versions and has not seen the exact words. The first model also made the calls on changed stories, on staged incidents, on exaggerations, and on what came before the force on December 31.

On January 1, 2027, a different AI model sorted three of those counts again. It had the written rules and the official statements, and it did not see the first answers. `data/second-sort.csv` has both answers for every action and what settled each difference.

| Count, 1948 to 2017 | Same answer, yes or no | Yes from the first | Yes from the second | Yes from both |
|---|---|---|---|---|
| A real danger made bigger | 34 of 39 | 15 | 12 | 11 |
| The story changed | 35 of 39 | 18 | 16 | 15 |
| A vote or a public case came first | 39 of 41 | 22 | 22 | 21 |

Both readers found all nine of the exaggerations that are not close calls. They agreed least on what counts as a vague warning. Every difference was checked against a source, and an answer changed only when the rule and a source called for it. Lebanon in 1958 moved up to a public case, because the secretary of state had called intervention there a last resort two weeks before the landing. The strikes on Iran that resumed in June 2026 now count as a changed story and as a case made more than a month ahead. The first changes on Kosovo, the Islamic State, and southern Iraq turned out to be earlier than the list had said, and Somalia in December 1992 became a close call.

That evening, six models from different companies (OpenAI, Google, Mistral, xAI, Anthropic, and Perplexity) gave a second opinion on three more counts. They got the rule and a shuffled list, and they did not see the first answers. `data/second-opinion.csv` has what each one said.

| Count | Actions | All six agreed with the first answer | More than half did | Looked up because two or more differed | What changed |
|---|---|---|---|---|---|
| A real crisis came first | 43 | 17 | 35 | 15 | Laos in 1964 moved to "none of those." Jordan in 1970 stayed a crisis for a different reason |
| America's own part left out | 39 | 9 | 19 | 27 | Libya in March 1986 and Taiwan in 1996 were added |
| The true claims were enough | 16 | 8 | 10 | 7 | Thailand in 1962 and Saudi Arabia in 1990 went from "in part" to "yes" |

The third list has only the actions in which a claim did not fully hold up. In the other 23, the rule answers itself. Agreement on the second was low mostly because the models were told which statement to judge and were not given its text. One said that all 39 had told the listener, and two often said that they did not know. Two of the six said that the U.S. had done something that counts in all 22 of the first answers, although they often named a different act. The models worked from memory, so what they said was treated as a lead, and an answer changed only when the rule and a source called for it. Their reasons and the sources they named were not all checked, so the file leaves them out.

The staged incidents, the 11 claims in the letters, and the 21 claims from the second reading have had no second grader. No person has checked any of this.

The grades are judgment calls. Lebanon in 1958, the Dominican Republic in 1965, Cambodia in 1970, and Libya in 2011 are the easiest to argue with. In the second test, they are Haiti in 1994, the 1998 strikes on Afghanistan and Sudan, and Libya in 2011. The `close_call` columns say why.

## Layout

| Path | What it holds |
|---|---|
| `data/claims-worksheet.csv` | The main list, in 72 rows: 70 claims, and two actions that came with no factual claim. `case` numbers the actions, so an action with three claims has three rows. `words_in_the_statement` has the official's own words, with three dots between phrases from different sentences |
| `data/broader-claims.csv` | The 21 claims from the second reading: 19 from the statements and two from the letter on Venezuela |
| `data/second-test.csv` | The second test, one row per action, with the official's words on what the force was for, the reason for each answer, and why a call is close |
| `data/claims-since-2017.csv` | The 11 claims from the letters to Congress, with the letter's own words |
| `data/war-powers-letters-2017-2026.csv` | The 27 letters, grouped into 15 actions |
| `data/second-grading.csv` | The second grading of 36 of the 70 claims, beside the first grades and the grades now |
| `data/exaggerations.csv` | The 39 first statements and the 15 newer actions: the words, what was real, how it was stretched, what the evidence shows, any doubt inside the government by then, and why a call is close |
| `data/story-changes.csv` | The 39 actions with a claim: the first official words, the first change if there was one, its date, what was searched, and why a call is close. Where nothing changed, the first words are the purpose quoted for the second test |
| `data/story-changes-since-2017.csv` | The same for the 15 actions in the letters |
| `data/staged-incidents.csv` | The 20 rows on staged, faked, or hidden events, on accusations of them, and on two open disputes |
| `data/left-out-own-part.csv` | The 39 first statements: what the U.S. had already done, who confirms it, which part of the rule it meets, and why a call is close |
| `data/what-was-happening.csv` | The 43 actions, with the world wars as WW1 and WW2: what was under way and who says so, the first job, whether it grew into a political one, why a call is close, and the Tufts outcome code |
| `data/case-first.csv` | All 41 actions: the first act and its date, the first public word and how many days ahead it came, any vote before or after, and why a call is close |
| `data/case-first-since-2017.csv` | The same for the 15 actions in the letters |
| `data/second-sort.csv` | Both readers' answers on exaggerations, changed stories, and what came first, the answer now, and what settled each difference |
| `data/second-opinion.csv` | What six models said on the three counts above, the first answer, the answer now, and what settled each difference |
| `scripts/` | Nine short scripts that recount every total here. Python 3, standard library only |

Where a cell holds more than one link, they are separated by a semicolon with a space on each side.

## Rerunning the counts

```
python3 -I scripts/count_claims.py
python3 -I scripts/compare_grades.py
python3 -I scripts/count_story_changes.py
python3 -I scripts/count_case_first.py
python3 -I scripts/count_exaggerations.py
python3 -I scripts/compare_sorts.py
python3 -I scripts/count_left_out.py
python3 -I scripts/count_crisis.py
python3 -I scripts/count_second_opinion.py
```

## Limits

- Neither list includes covert operations, so these totals do not measure how often the government misleads.
- Only the first explanation of each action was graded. Reasons that came later are counted as changes, and nobody has checked whether they were true.
- The search for false flags looked at known accusations and declassified records, not at every archive.
- The groups that matter most are small. Five claims are about hidden weapons, and four are about secret foreign involvement.
- Links were checked on December 29, 2026, the two added next on December 30, and the rest on December 31. Ten of the 187 in the older files sit on three sites that would not open in that check (UPI's archive, GV Wire, and the UN refugee agency). Six of the ten had been read earlier the same day, and other sources back what the other four say. The links in the five files on changed stories, staged incidents, and what came before the force, and in the file from the second reading, were opened on December 31, and so were the ones that are new in the file on exaggerations. One was gone from its library's site that day (the Roanoke Times of August 28, 1993), and a stored copy was read. The links added on January 1, 2027, were opened that day, except two that were read in a search result: the New York Times page on Lebanon and the UN refugee agency's count for Libya.

## License

The scripts (`scripts/`) are under the MIT License (`LICENSE`). Everything else written or compiled for this work (the lists, the grades, and this README) is under Creative Commons Attribution 4.0 International (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/): reuse it freely, with credit to Mike Hammett.

The linked sources stay under their own terms, which these licenses do not change.
