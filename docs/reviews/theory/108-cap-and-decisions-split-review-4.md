# Theory review 4 of note 108: a cap on workflow notes, and splitting decisions.md (round 2, reader B)

This file restores the reader B review that was lost from `d7abdbcc`.
That commit's file, review 3, holds reader A's review.

**Verdict: pass, with no findings.** Round 2 resolves every finding of
round 1: those of review 1 (mine) and review 2 (reader A). The fixes
introduce no new defect.

- **Reviewer:** reader B of round 2 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)"). The procedure followed is that decision, decision 2026-11-30
  "Reviews run until clean (note 92 C1, status quo kept)", decision
  2026-11-26 "Review findings are measured defects" (W1, note 87 R1), and
  decision 2026-11-26 "A review answers its declared question".
- **Read:** reviews 1 and 2 of round 1. I also read the diff of
  `5d98c1f2`, which changes the note and adds
  `92-measurements/m17-decisions-rows.csv`.
- **Not read:** reader A's round 2 review.
- **Reviewed:** [note 108](../../theory/108-cap-and-decisions-split-resolution.md)
  at `5d98c1f2`.
- **Declared question:** is each round 1 finding resolved, and did the
  fixes introduce a new defect?

## Round 1 findings

| Finding | Resolution | Holds |
|---|---|---|
| B1 (mine), F1 (A): the hand classing of M5's 38 rows | §1 names five rows that involve `decisions.md`. The CSV classes each row, the other 33 are counted, and §3 derives D4 from the five | Yes (below) |
| S1 (mine): note 94's C9 left out | Nine decisions, with C9 counted as status quo | Yes |
| S2 (mine), S2 (A): "mostly rules" | "Mostly" is gone, and the mix is stated with an example of each kind | Yes |
| S1 (A): the critical path rests on unstored reports | It is now cited from `verify.py` and `owners.json` at `7c7dc210`. Only the waits and the 4 to 5 hours of compute stay with the reports | Yes. In round 1 I checked that verify shows the four stale and the four never-run stages, and that each owner has a builder assigned |

## The five rows, checked against their reviews

| Row | What the review says | The CSV's class | Correct? |
|---|---|---|---|
| Book I trace review 6, M4 | It places the superseded sentence in `decisions.md` and in `productions.py` | Unstruck text in an entry | Yes |
| Note 88 review 6, AB4 | It names the stale "Still open" text in the 2026-11-27 entry and "(k, D_j)" in the 2026-11-26 entry | Unstruck text | Yes |
| Game review 17, H2 | The file has no label "H2". The row is the review's handed-on item 2: "decisions.md, the 2026-11-27 entry's 'The calculation' bullet ... should be struck or pointed at §4b" | Unstruck text | Yes. I missed this row in round 1 |
| Note 88 review 9, AE1 | The amendment quotes the 2026-11-26 coin entry and reads its content wrongly | A misread of the content of an entry that was found | Yes |
| Game review 19, finding 1 | The review itself says the entry landed 27 seconds before the reviewed commit, so the work was in flight | Code not yet in line with the entry | Yes |

38 − 5 = 33 rows remain, as §1 says.

**D4 still follows.**
- P moves unstruck text with its entry, so it would not change the three
  unstruck-text rows.
- In the other two rows, no worker failed to find an entry because of the
  file's layout. That failure is the defect P addresses, and it is the
  trigger R2 names.
- So W1 opens no change.

§5 now states the classing as a hand reading, with one judge per row and
two readers checking.
