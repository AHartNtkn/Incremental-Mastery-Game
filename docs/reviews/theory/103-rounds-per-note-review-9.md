# Theory review 9 of note 103: why a theory note takes so many rounds (round 5, reader B)

**Verdict: fail (K1).** Round 5 answers reviews 7 and 8:
- M15 no longer has an A0 row;
- c* at t_p 3 is stated as K − t_p;
- the bound's wording is fixed;
- side and defect fixes now go in separate commits (R3), so that M15 can
  attribute its counts.

The argument now follows. One claim about the instrument does not:
`m13.py`'s `origin()` does not count anything per commit, and some
findings have no commit it can attribute them to.

- **Reviewer:** thread "Review note 103 round 1 (reviewer B)", one of the
  two independent readers of round 5 (decision 2026-11-30 "Two independent
  reviewers read each review round of a theory note (note 96, note 92
  C2)"). The procedure followed is that decision, decision 2026-11-30
  "Reviews run until clean (note 92 C1, status quo kept)" and decision
  2026-11-26 "Review findings are measured defects" (W1).
- **Read:** reviews 7 (mine, round 4) and 8 (reader A, round 4), as the
  brief asks.
- **Not read:** the other reader's round 5 review. It was not on main when
  I took this number.
- **Reviewed:** [note 103](../../theory/103-rounds-per-note-resolution.md)
  at `85fd5593`, the round 5 diff against `6757ae5d` (which includes
  `69a04b6a`), note 92's row C10 and the theory index row. Also
  `92-measurements/m13.py` and `m13-findings.csv`, unchanged since
  `47be15c5`.
- **Declared question:** do the note's claims follow from measurement M13
  and the I3 model?
- **Method:** I read the diff in full. I checked M15's figures against
  `n103-two-kind.py`'s s-table and against my review 7 check, and read
  `m13.py`'s `origin()`, its CSV columns and its hand-attributed rows.

## Checked (holds)

- **Reviews 7 and 8 are answered.**
  - E1 and J1: the "A0 is decided" row is gone. M15 says no value of s
    alone decides A0, and that the comparison also turns on t_p (M2) and
    c (M3).
  - E2: the status line names reviews 1 to 8. The bound's c* is given by
    t_p: 0.5 to 11 at t_p 30, 21 to 31 at t_p 10, and 28 to 38 at t_p 3,
    as in §3's first table.
  - J2: rounds commit side and defect fixes apart (R3), so a finding's
    text can be traced to one kind of fix.
- **"Even at s = 0, c* at t_p 3 is 10 to 28 t_r."** The s = 0 row at
  t_p 30, plus 27, gives 23, 24 and 28 (pooled) and 19, 10 and 16 (98 and
  101).
- **"Above that cut c* exceeds M3's 42 t_r at every t_p from 3 to 30."**
  c* falls as t_p rises, so t_p 30 is the binding case. In the pooled
  (4, 1) cell it goes from 36 at s = 0.03 to 99 at 0.05, so it crosses 42
  just above 0.03. The claim holds at §1's point values of a, b and e,
  which is what the A1 row then "evaluates again", not decides.
- **M15's size.** At s = 0.05, the lower bound passes 0.035 at about 600
  side fixes (reviews 7 and 8).
- **R1 to R3.** A0 stands by A6. R2 (M14) is unchanged. R3 changes only
  how fixes are committed, not the fixes themselves, so it leaves A0's
  practice as it is.

## Findings on the question

**K1. `origin()` does not count anything per commit, as M15 says it will,
and about one in six of the record's findings has no commit to attribute
(§3, M15: "origin() then counts the defects each side commit's text yields
in the next round").**
- *What origin() returns.* It returns a round tag, `fix:k` (m13.py line
  160). It also returns the adding commit h, kept only as `r["intro"]`.
  - Every count that m13.py prints (ι, fix-made, children per item) is
    grouped by the round tag.
  - The CSV it writes leaves `intro` out.

  So with side and defect fixes in separate commits of one round, m13.py
  still pools their children under `fix:k`, and the separation R3 buys
  is lost. M15 needs m13.py to group children by the adding commit and
  label each commit side or defect. That is a small change to the
  measurement script, but it is not what the note says origin() does now.
- *Findings with no commit.* 20 of the 118 rows in `m13-findings.csv` are
  attributed by hand (`origin_hand`), at round level only. No quote
  locates them, so origin() has no commit h for them. Three are distinct
  fix-made defects:
  - 98 Q1/R1;
  - 98 O2;
  - 100 F2.

  That is 3 of the record's 27 fix-made defects.
- *Why that matters for M15.* M15's numerator is the defects that side
  commits make, a rare event: s near 0.03 to 0.05, and 0 of 8 in note
  98's side-only rounds. So a few defects left unattributed, or assigned
  to the wrong kind of commit, move the bound M15 tests. A defect that
  lies in a relation between passages (as those three do) can come from
  either commit of its round.
- *Needed.* M15 should state that m13.py is extended to group children by
  the adding commit. It should also give a rule for a finding with no
  locating quote. For example, count it against the defect commit, which
  is conservative for A1's row since it can only lower s, or report it
  apart and bound s with and without it.

## Handed on

None.
