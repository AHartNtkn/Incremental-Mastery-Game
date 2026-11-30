# 103. Why a theory note takes so many review rounds (note 92 C10)

**Status:** research (Claude, 2026-11-30). The cause is measured: fixes to defects breed most later findings. R1 and R2 (answer side claims by deletion, labels in place) are decided by derivation on I1. How to fix a defect is measured going forward (M14). No ask is sent. Round 1 findings (reviews 1 and 2) are applied. Governs: how an author answers review findings on a theory note; docs/workflow-correction.md W5.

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
fixes to defects on the question, each of which makes on average more
than one new finding of some class (0.95 pooled, 1.4 on notes 98 and
101). A series like that ends only when a round happens to find nothing,
so it runs long. Notes 98 and 101 took 19 and 13 rounds. The I3 model
with the two kinds kept apart (`python3 docs/theory/92-measurements/n103-two-kind.py`, whose run() is
review 1's) gives 14 to 21 rounds at note 98's rates and 5 to 6 at the pooled
rates. (A total of X₀/(1 − g) matching the findings is an identity, not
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
rate with the same model (`n103-two-kind.py`), for t_p = 3, 10 and 30 t_r:

| Rates | D₀, N₀ | rounds A0 → A1 | P correct A0 → A1 | I1 ×10⁻⁴ at t_p 3 / 10 / 30, A0 → A1 |
|---|---|---|---|---|
| pooled | 2, 1 | 5.0 → 3.6 | 0.868 → 0.846 | 560→711 / 386→448 / 204→217 |
| pooled | 4, 1 | 6.4 → 4.8 | 0.865 → 0.831 | 426→533 / 317→368 / 183→195 |
| pooled | 2, 3 | 6.3 → 3.8 | 0.896 → 0.870 | 453→674 / 334→437 / 191→218 |
| note 98 | 2, 1 | 14.4 → 11.5 | 0.898 → 0.772 | 196→222 / 170→185 / 123→125 |
| note 98 | 4, 1 | 20.6 → 17.3 | 0.907 → 0.755 | 125→135 / 114→120 / 91→91 |
| note 98 | 2, 3 | 15.0 → 11.8 | 0.916 → 0.785 | 189→217 / 165→182 / 121→124 |

A1's I1 is at least A0's at every point, and higher at all but one,
where they tie (note 98's rates, D₀ 4, t_p 30). **A1 is decided by the
derivation**, and no ask is sent (A4, second exit). Its effect is
modest: 1 to 3 fewer rounds.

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
per defect fixed for each method. With about 2 defect fixes a round, 30
rounds per method (60 fixes each) separate 0.8 from 0.4 children per
fix at power about 0.8 (Poisson counts 48 against 24).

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
  set. Note 100 (two rounds, then parked) is too short to inform them.
