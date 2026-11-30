# Theory review 12 of note 103: why a theory note takes so many review rounds (round 6, reader A)

**Verdict: fail (L1, minor).** Round 6 answers review 9 (K1) and records
review 10's residuals. Under it, M15 says that `m13.py` is extended to
group children by the commit that added their text. It also gives a rule
for a finding with no locating quote. The rule's claim "never adopts A1
on an unlocated finding" holds in every round that has a defect commit.
But it names no commit to count against in a round that fixed only side
or citation items, and such rounds occur in ordinary use.

- **Reviewer:** thread "Review note 103 round 1 (reviewer A)", one of the
  two independent readers of round 6 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note"). The procedure
  followed is that decision, with decision 2026-11-30 "Reviews run until
  clean", decision 2026-11-26 "Review findings are measured defects"
  (workflow-correction.md W1) and decision 2026-11-26 "A review answers
  its declared question".
- **Read:** reviews 9 (reader B, round 5) and 10 (mine, round 5), as the
  brief asks.
- **Not read:** review 11, the other reader's round 6 review. My first
  push of this review mistakenly wrote it over review 11's file
  (`10a5b7ed`), and this commit restores review 11 unchanged. I wrote this
  review before seeing anything of review 11 except its file name, and I
  have not read its text.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `3bbe7053`. Its changes since round 5 (`85fd5593`) are `f98db97a`
  (review 9) and `3bbe7053` (review 10's residuals). I also read
  `m13.py`'s `origin()` and `m13-findings.csv` at that commit.
- **Method:**
  - I read the diff `85fd5593..3bbe7053` of the note in full.
  - I counted the hand-attributed rows of `m13-findings.csv`. For each
    one, I listed the classes of the findings of the round whose fix it is
    attributed to, using `m13-computed.csv`.

## Question

Do the note's claims follow from measurement M13 and the I3 model? That
covers the branching account against notes 98 and 101's review histories,
the model table, and whether option A1 is at least as good as A0 on I1.

## Verdict

Not accepted: L1 is on the question (minor).

## Checked (holds)

- **"20 of M13's 118 were attributed by hand."** 20 rows of
  `m13-findings.csv` have `origin_hand`: 19 are `fix:k` and one is
  `before` (97 F5).
- **The direction of the unlocated-finding rule.** M15 reopens A1 only
  when s's 95% lower bound passes 0.035. Counting an unlocated defect
  against the defect commit leaves the side commits' count unchanged or
  lower, so it cannot raise s. Reporting the bound with the defect
  counted against the side commit brackets the effect.
- **The record has no unlocated finding after a side-only round.** All 19
  `fix:k` hand attributions fall in rounds whose findings include at
  least one defect. So M13's figures are unaffected.
- **Review 10's residuals** are recorded in §5 as written in review 10.
- **The status line** lists reviews 1 to 10, with review 10 as a pass.

## Findings on the question

**L1 (minor). The rule for an unlocated finding names no commit when the
round fixed only side or citation items (§3, M15: "is counted against the
round's defect commit for the decision, which can only lower s and so
never adopts A1 on an unlocated finding").**
- Under R3, a round that fixed only side or citation items has a side
  commit and no defect commit.
- Such rounds occur in ordinary use:
  - the record has 11 items in them (review 5's check, part 2);
  - notes 98 and 101 have rounds 5, 14, 15, 16 and 18 of 98, and 7 of
    101.
- Unlocated findings also occur in ordinary use: 20 of 118 in M13.
- So the next pair can report an unlocated defect after a side-only
  round. The rule then gives the decision count nowhere to put it, and
  "never adopts A1 on an unlocated finding" is not shown there.
- The record has no such case yet (Checked), so M13's figures are
  unaffected.
- Needed: one clause for that case. For example, leave it out of the
  decision count and report it in the side-commit bound. That keeps the
  stated direction.

## Handed on

- **(Minor, citation.)** "origin() returns only the round (fix:k)" is not
  what `m13.py` line 160 does: it returns `f"{tag}:{k}", h`, and `h` is
  kept as `r["intro"]`. What is missing is that m13.py groups and writes
  out only by the round tag, as review 9 K1 said. The sentence that
  follows ("m13.py is extended to group children by the commit") is
  right as it stands.
