# Theory review 3 of note 97: reviewer focus

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 97 at 85f03830, especially M10″'s power and the I1 stakes
**Declared question:** are review 2's findings resolved, and do the power and stakes arithmetic follow?
**Verdict:** fail

## What holds

- **Review 2 is applied.** K is about 196, the selection favours GG, and
  M10′ is not run.
- **The discordant rates.** With the focus alternating, F detects
  0.5·0.55 + 0.5·0.25 = 0.40 on every defect. So:
  - b = P(G1 misses, G2 misses, F finds) = 0.65·0.65·0.40 = 0.169;
  - c = P(G1 misses, G2 finds, F misses) = 0.65·0.35·0.60 = 0.137.
- **The power.** The normal approximation gives 0.77 at 2,200 planted
  defects and 0.74 at 2,000. The note's 0.80 and 0.75 are close, and the
  exact test can differ by that much.
- **The size.** 110 notes × 20 defects is 2,200, and three readers per
  note is 330 reads.
- **The d equivalence.** GF's union, 1 − 0.65·0.60 = 0.61, equals GG at
  d = 1 − √0.39 = 0.375. A union of 0.64 equals GG at 0.40.

## F1. Two live versions in §4

§4 still holds M10′ as a plan to run, under the heading "Measurement
M10′". Its "Its size" bullet still says "about 5.7 known defects each …
K is roughly 450 defects", and says the power is reported with the
result. The "Why M10′ is not run" paragraph below it then contradicts
it. §5 still cites "M10′'s per-kind records", from a measurement that is
not run. The superseded text needs striking or a banner, by the repo
convention.

## F2. The stakes overstate the gain

§4 says that from d = 0.35 to 0.38–0.40, "I1 rises by roughly a fifth to
a half … (note 96 §3's table)". Note 96's table moves E[D₀] = 4.5/d with
d. But focus would change how well reviewers detect defects, not how
many are made. So the stakes must hold E[D₀] at 4.5/0.35 = 12.86. I ran
c2-parallel's `run()` with r = 2 and N = 40000 (`stakes.py`):

| d per reviewer | E[D₀] | I1 ×10⁻⁴, t_p = 3 | t_p = 30 | gain over d = 0.35 |
|---|---|---|---|---|
| 0.35 | 12.86 | 40.0 | 28.0 | — |
| 0.375 | 12.86 | 47.0 | 32.9 | +18% |
| 0.40 | 12.86 | 54.4 | 38.0 | +36% |
| 0.40 | 11.25 (4.5/d) | 56.4 | 39.0 | +41% |

The gain is about a sixth to a third, not a fifth to a half. Even with
E[D₀] moving, it does not reach a half. The stakes are also conditional
on the effect assumed here (d_f 0.55, d_o 0.25), which nothing has
measured. A reader of the decision should see that.

## F3. The power assumes 2,200 independent defects

McNemar treats each planted defect as an independent pair. But the 2,200
sit in 110 notes, about 20 per note, each read by the same three readers.
How carefully one reader reads one note moves all 20 of its outcomes
together. With a within-note correlation ρ, the effective count is
divided by 1 + 19ρ:

| ρ | design effect | power at 2,200 |
|---|---|---|
| 0 | 1 | 0.77 |
| 0.05 | 1.95 | 0.49 |
| 0.10 | 2.9 | 0.36 |

The note does not state this assumption. It also does not ask whether 20
planted defects, about 3.5 times the natural load of about 5.7, change
how readers read. Split attention is exactly the hypothesis under test.
Scoring readers on the natural defects, as the note proposes, checks
whether planted defects behave like natural ones. It does not check this.

**To pass:**
- strike or banner the superseded M10′ text;
- restate the stakes with E[D₀] fixed, about +18% to +36%, as
  conditional on the assumed effect;
- state the independence assumption behind the power, and either size
  M10″ for a stated ρ (for example more notes with fewer defects each),
  or measure ρ from a pilot first.

Anthony should get these corrected numbers.
