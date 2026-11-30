# 103. Why a theory note takes so many review rounds (note 92 C10)

> **Superseded** by [decisions.md, "2026-11-30. Theory holds mathematics; workflow rules live in docs/workflow.md"](../decisions.md#2026-11-30-theory-holds-mathematics-workflow-rules-live-in-docsworkflowmd) (2026-11-30). The text below no longer applies; follow the pointer.

**Status:** research (Claude, 2026-11-30). The cause is measured: fixes to defects breed most later findings. Answering side claims by deletion and labels in place (A1) is not separated from the status quo, which stands; the rate that decides it is measured from the record (M15). How to fix a defect is measured going forward (M14). No ask is sent. Round 1 findings (reviews 1 and 2) round 2 findings (reviews 3 and 4) and round 3 findings (reviews 5 and 6) and round 4 findings (reviews 7 and 8) and round 5 findings (review 9; review 10 passed) and round 6's (review 12; review 11 passed) are applied. Passed round 7 (reviews 13 and 14). Governs: how an author answers review findings on a theory note; docs/workflow-correction.md W5.

2026-11-30. Claude's research. Procedure only. From Anthony's question
of 2026-11-30 13:30 UTC: "Why so many rounds? I would not expect that
many to be needed generally. The suggest each individual round is likely
very inefficient."

## 1. The measurement (M13)

`python3 docs/theory/92-measurements/m13.py` at 47be15c5 covers 70
paired reviews and 118 findings on notes 97 to 101, the notes reviewed
since two readers became the rule (judgments in `m13-findings.csv`).

- **Few defects at the start.** Defects present at round 1, estimated
  from both readers by Chapman: note 98 has 2, note 101 has 2, note 99
  has 4, note 100 has 7 to 9.
- **Almost every later finding was made by a fix.** Note 98 had 30 of 33
  distinct findings made by a fix. Note 101 had 20 of 23.
- **Defect fixes breed most of it** (reviews 1 and 2, by the class of
  the item a round fixed):
  - Each defect fixed makes a new defect with probability 0.53 pooled
    (0.78 on notes 98 and 101, and 7 of 8 in note 98's defect-only
    rounds). It also makes a side or citation finding with probability
    0.42 pooled (0.64 on 98 and 101).
  - A side or citation item fixed makes almost no defect (0.03 to 0.09)
    and some side or citation findings (0.16 to 0.55).
- **No finding was off-question or a non-defect under W1.** The 0.70
  per review that m13.py prints as λ is 31 side claims the rule does not
  rest on and 18 citation, label or stale-text slips. Each is a real
  item, so none is reviewer noise.
- **Fixes are large and fast.** The median fix diff is 56 lines, and
  the author resubmits a median 1.5 minutes after a failure.

## 2. Why that makes many rounds

Few defects are present when review starts (2 to 9 on the question).
Almost every later finding is in text a fix wrote. Most of it comes from
fixes to defects on the question, each of which makes on average 0.95
new findings of some class pooled, and 1.4 on notes 98 and 101. A series like that ends only when a round happens to find nothing,
so it runs long. Notes 98 and 101 took 19 and 13 rounds. The I3 model
with the two kinds kept apart (`python3 docs/theory/92-measurements/n103-two-kind.py`, whose run() is
review 1's) gives about 8 to 11 rounds at §1's rates for notes 98 and
101, and 4.5 to 6 at the pooled rates. Note 98's one-class-round rates
(7 of 8 defect-only rounds, with a side fix making no defect) put it at 14 to 21 (review 3, C1). (A total of X₀/(1 − g) matching the findings is an identity, not
a test: reviews 1 and 2, F1 and B1.)

So the review rounds are not inefficient because reviewers are noisy or
the drafts are bad. They are long because answering a defect usually
writes a new one.

## 3. The options and the derivation (A4)

The decision is how an author answers a finding:
- **A0 (status quo).** The author writes whatever fix they judge best.
- **A1.** A finding on a side claim (one the rule does not rest on) is
  answered by deleting or trimming that claim. A citation, label or
  stale-text finding is corrected in place, with no new claim. Defect
  fixes are unchanged.

**A1 on I1.** Deleting or correcting in place adds no claim, so those
fixes make no children. It also cannot make the rule wrong, since the
rule does not rest on a side claim. A1 shortens the series, which saves
time. But fewer rounds also mean fewer re-reads that catch defects on
the question incidentally, so P(no defect on the question accepted)
falls (review 1, B3). I1 weighs both, so the comparison is made on I1's
rate with the same model (`n103-two-kind.py`), for t_p = 3, 10 and 30 t_r.
Note 92 §2.1's I1 also charges an accepted defect its later cost c (M3):
I1 = P / (t_p + T + (1 − P) c). A1 has the lower P in every row, so c
counts against it (review 4, G1). The table gives I1 at c = 0 and c*, the
cost above which A0's I1 exceeds A1's:

| Rates | D₀, N₀ | rounds A0 → A1 | P correct A0 → A1 | I1 ×10⁻⁴ at c = 0, t_p 3 / 10 / 30, A0 → A1 | c* (t_r) at t_p 3 / 10 / 30 |
|---|---|---|---|---|---|
| pooled | 2, 1 | 4.5 → 4.0 | 0.871 → 0.864 | 605→665 / 407→432 / 210→216 | 160 / 153 / 133 |
| pooled | 4, 1 | 6.0 → 5.3 | 0.872 → 0.860 | 447→491 / 329→351 / 188→193 | 126 / 119 / 99 |
| pooled | 2, 3 | 5.0 → 4.2 | 0.891 → 0.887 | 547→629 / 382→420 / 206→216 | 474 / 467 / 447 |
| notes 98+101 | 2, 1 | 7.8 → 6.9 | 0.786 → 0.773 | 332→368 / 256→276 / 155→161 | 140 / 133 / 113 |
| notes 98+101 | 4, 1 | 11.3 → 10.0 | 0.777 → 0.754 | 216→239 / 181→195 / 123→129 | 113 / 106 / 86 |
| notes 98+101 | 2, 3 | 8.2 → 7.1 | 0.802 → 0.786 | 316→357 / 248→271 / 153→160 | 145 / 138 / 118 |
| bound (note 98 one-class) | 2, 1 | 14.4 → 11.5 | 0.898 → 0.772 | 196→222 / 170→185 / 123→125 | 33 / 26 / 5.6 |
| bound (note 98 one-class) | 4, 1 | 20.6 → 17.3 | 0.907 → 0.755 | 125→135 / 114→120 / 91→91 | 28 / 21 / 0.5 |
| bound (note 98 one-class) | 2, 3 | 15.0 → 11.8 | 0.916 → 0.785 | 189→217 / 165→182 / 121→124 | 38 / 31 / 11 |

M3 puts c for a theory defect at 0.1 to 0.7 hours of redoing, with the
work built on it. A theory round takes 1 to 7 minutes (note 92 §2.2), so
c is about 1 to 42 t_r. At §1's point estimates c* is 86 to 474 t_r,
above that whole range.

**But the comparison turns on s,** the rate at which fixing a side or
citation item makes a defect (c in the script), and M13 does not pin s
down: 0.03 ± 0.17 on notes 98 and 101 and 0.05 ± 0.17 pooled by least
squares, and 0 of 8 (1 of 11 pooled) in the side-only rounds (review 5,
H1). A bootstrap over the 26 answered rounds of notes 98 and 101 gives
5–95% intervals of a 0.45–1.0, b 0.26–1.0, s 0–0.27 and e 0–0.51; the
one-class rates lie inside them (review 6, D1). With §1's other rates held, c* at t_p 30 for D₀, N₀ = (2, 1), (4, 1),
(2, 3) is (`n103-two-kind.py`, last block):

| s | pooled | notes 98+101 |
|---|---|---|
| 0 | −4 / −3 / 1 | −8 / −17 / −11 |
| 0.02 | 26 / 10 / 54 | 60 / 36 / 57 |
| 0.03 | 55 / 36 / 104 | 113 / 86 / 118 |
| 0.05 | 133 / 99 / 447 | 394 / 239 / 768 |

A negative c* means A0's I1 is higher at any c. If deleting side claims
removes no defect, A1 only shortens the series, and the lost re-reads cost
more than the time saved. Against M3's top of 42 t_r, the cut lies near
s = 0.02 to 0.035, well inside the measurement's error. (The one-class
bound's low c* comes from its s = 0, not from its high a and b, so it is
the s = 0 case above, not a separate one. There A0 wins for c above
0.5 to 11 t_r at t_p 30, 21 to 31 at t_p 10 and 28 to 38 at t_p 3: review 6,
D2; review 7, E2.) **A1 is not separated.** By
A6's no-decision row, **A0 stands**. s is a rate of this project's own
process, so it is measured, not asked (A2):

**M15 (prospective, commissioned).** `m13.py`'s origin() attributes a
finding to the commit whose fix wrote its text, not to the item fixed. A
round that fixes defects and side items in one commit therefore cannot
give s, which is why M13 left it at ±0.17, and the record has only 11
items from side-only rounds (review 8, J2). So from now on, a round's
fixes to side or citation items go in their own commit, separate from its
defect fixes (R3). m13.py groups and writes its counts only by round (fix:k), though
origin() keeps the adding commit, so before M15's first count it is extended to group children by the commit that
added their text, labelled side or defect (review 9, K1). A finding with
no locating quote (20 of M13's 118 were attributed by hand, at round
level) is counted against the round's defect commit for the decision,
which can only lower s and so never adopts A1 on an unlocated finding.
After a round that fixed only side or citation items, which has no defect
commit, an unlocated finding is left out of the decision count (review 12,
L1). The bound on s counting each unlocated finding against the side
commit is reported beside it. The fix itself does not change. A1 is
evaluated again if the 95% lower bound on s rises above 0.035, which
takes about 600 side fixes if s is near 0.05; above that cut c* exceeds
M3's 42 t_r at every t_p from 3 to 30 (c* falls as t_p rises, so t_p 30
is the binding case). Until then A0 stands by A6. No value of s alone
decides A0 over the domain: even at s = 0, c* at t_p 3 is 10 to 28 t_r (c* = K − t_p, from the
table's t_p 30 column),
so the comparison also turns on t_p (M2) and c (M3) there (review 7, E1).

**The large lever is how a defect is fixed.** Each defect fix makes a
new defect with probability 0.53 to 0.88, and is the source of most
side findings too. Lowering that is note 94's C9 question. C9 was not
separated for theory, and its record is exhausted for the diff check.
But the paired reviews now produce defect fixes every day, so the
question can be measured going forward at little cost:

**M14 (prospective, commissioned).** On theory notes under review,
alternate by round between two ways of fixing defects on the question:
- (a) patch the text the finding names, as now;
- (b) rederive the affected step or section from its inputs, and
  replace it whole.

A round fixes its defects by one method only, so the next pair's
findings attribute to that method. `m13.py`'s origins give the children
per defect fixed for each method. 60 fixes per method separate 0.8 from
0.4 children per fix at power about 0.8 (Poisson counts 48 against 24).
The long series fix about 1 defect a round, so that is about 50 to 64
rounds per method (review 3, C2).

## 4. Rule

**R1 (not decided).** How an author answers a side claim, a citation, a
label or a stale-text finding stays as now (A0). Deleting side claims and
correcting labels in place (A1) is not separated from A0 (§3), and M15
measures the rate that decides it.

**R2 (measurement M14).** Defect fixes alternate by round between
patching and rederiving the affected step, until M14 separates them.
The better method is then adopted by C9's application.

**R3 (measurements M14 and M15).** In each review round of a theory note,
the author commits fixes to defects on the question and fixes to side or
citation items as two separate commits. This also keeps M14's counts of
children per defect fix free of side fixes' children.

## 5. Residual

- The side-claim and citation classes are one judge's (W9).
- The two-kind rates rest on two long series (98 and 101) and a pooled
  set. Note 100 (two rounds, then parked) is too short to inform them.
  A1 against A0 turns on s, which M15 measures.
- Under R3 the author classes each item at fix time. A defect fix
  misclassed as side would inflate s, which errs toward reopening A1
  (review 10).
- At about one side item per answered round, M15's 600 side fixes take
  several hundred rounds (review 10). Until then A0 stands.
