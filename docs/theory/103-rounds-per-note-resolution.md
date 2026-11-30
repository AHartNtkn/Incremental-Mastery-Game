# 103. Why a theory note takes so many review rounds (note 92 C10)

**Status:** research (Claude, 2026-11-30). The cause is measured: fixes to defects breed most later findings. R1 and R2 (answer side claims by deletion, labels in place) are decided by derivation on I1. How to fix a defect is measured going forward (M14). No ask is sent. Round 1 findings (reviews 1 and 2) and round 2 findings (reviews 3 and 4) are applied. Governs: how an author answers review findings on a theory note; docs/workflow-correction.md W5.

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
fixes to defects on the question, each of which makes on average about
one new finding of some class (0.95 pooled, 1.4 on notes 98 and 101). A series like that ends only when a round happens to find nothing,
so it runs long. Notes 98 and 101 took 19 and 13 rounds. The I3 model
with the two kinds kept apart (`python3 docs/theory/92-measurements/n103-two-kind.py`, whose run() is
review 1's) gives about 8 to 11 rounds at §1's rates for notes 98 and
101, and 4.5 to 6 at the pooled rates. Note 98's one-class-round rates
(7 of 8, which overstate every §1 rate) bound it at 14 to 21 (review 3, C1). (A total of X₀/(1 − g) matching the findings is an identity, not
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
c is about 1 to 42 t_r. At §1's measured rates c* is 86 to 474 t_r, above
that whole range, so A1's I1 exceeds A0's at every point. **A1 is decided
by the derivation**, and no ask is sent (A4, second exit). Its effect is
modest: 0.5 to 1.3 fewer rounds, with P correct lower by 0.004 to 0.023.
The decision rests on §1's rates being the operating point. At the
one-class bound, c* falls to 0.5 to 38 t_r, inside M3's range, and A0
would win at t_p 30 (review 3, C1; review 4, G1). The bound is not a
measured rate: it is note 98's 8 defect-only rounds, and it overstates
each of §1's rates. If later rounds (M14 records them) put the rates near
it, A1 is evaluated again (§5).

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
rounds per method (review 3, C2), a few weeks of reviews at the current
rate.

## 4. Rule

**R1.** A finding on a side claim is answered by deleting or trimming
the claim. Add support to it only if the rule rests on it, and then it
was not a side claim.

**R2.** A citation, label or stale-text finding is corrected in place,
with no new claim.

**R3 (measurement M14).** Defect fixes alternate by round between
patching and rederiving the affected step, until M14 separates them.
The better method is then adopted by C9's application.

## 5. Residual

- The side-claim and citation classes are one judge's (W9).
- The two-kind rates rest on two long series (98 and 101) and a pooled
  set. A1 holds at those rates for any c in M3's range. It would not at
  the one-class bound for t_p 30, so if M14's rounds put the rates near
  the bound, A1 is evaluated again with them. Note 100 (two rounds, then parked) is too short to inform them.
