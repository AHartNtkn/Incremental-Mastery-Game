# Theory review 2 of note 97: reviewer focus

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** note 97 §4 (M10′) at b7ff84be
**Declared question:** are review 1's findings resolved, and do M10′'s claims follow?
**Verdict:** fail

## What is resolved

- **F1a, the in-arm capture–recapture.** M10′ scores every arm against the
  same known set K and observes the unions directly. That removes the
  in-arm capture–recapture bias.
- **F1b, the end point.** There is one fixed end point and one test, with
  no repeated looks.
- **F1c, FF's off-focus capture.** FF is no longer estimated by LP from an
  off-focus capture.
- **The wording.** The grouping now reads 63/37.

## F1. K's selection bias is not the same for every arm

§4 says K's bias "is the same for every arm, because all arms read the
same revisions and are scored on the same K". But K is the defects that
the record's reviews and M7's checks found, and those were mostly
generalist reviews. Under the dependence §3 names, generalists share
which defects are easy to see. So K over-represents the defects that
generalists catch, and that raises GG more than GF.

I simulated it (`m10k.py`, 2,000,000 defects):
- generalists share catchability (half the defects at 0.5, half at 0.2,
  mean 0.35);
- the record is one generalist;
- the blind check detects at 0.25, unrelated to the generalists;
- F detects at 0.42, unrelated to the generalists.

| scored on | GG | GF | GF − GG |
|---|---|---|---|
| all defects | 0.555 | 0.623 | +0.068 |
| K | 0.598 | 0.642 | +0.044 |

The selection removes about a third of GF's real advantage. It is the
same mechanism as review 1 F1a, entering through K instead of through
LP. The comparison is not fair to focus. §4 should state this bias as
favouring GG, or score the arms on defects selected independently of
generalist detection, for example only those M7/M7b's blind checks found.

## F2. K is about 200 defects, not about 450

§4 says the record has "79 theory review rounds, with about 5.7 known
defects each (M1: 160 defects over 79 rounds), so K is roughly 450".
But 160 over 79 is 2.0 per round. The 5.7 in review 1 was my estimate of
the defects *present* per round (2/0.35), not of those known. The known
set is:
- M1's 160 theory defects;
- plus the blind checks' defects that the record never found, 36 without
  prior exposure (`m9.py --sets m7,m7b`: |C| 53, m 17).

That makes K about 196. A defect present in several revisions does not
make several independent pairs.

## F3. At that size M10′ cannot separate a real effect

The note leaves the power to be reported afterwards. It can be computed
now, from the inputs §2–§3 already give. I used:
- d = 0.35 for each generalist;
- F at d_f 0.55 and d_o 0.25 (review 1's large effect), with the focus
  alternating by revision;
- groups 63/37;
- McNemar's exact test at α = 0.05, with 3,000 simulations.

| K | power |
|---|---|
| 200 | 0.11 |
| 450 | 0.21 |

That is before F1's selection shrinks the effect further. So M10′ lands
in the no-decision row about nine times in ten even when focus is truly
better by about 0.06. A6's exit is "if the derivations make it likely
that every answer lands in a no-decision row, do not send". It is written
for asks, but the same reasoning applies to spending about 240 blind
reads on a measurement whose outcome is known in advance.

**To pass:**
- correct K;
- state the selection bias as favouring GG, or remove it;
- give the power at the corrected K before running. If it is as low as
  this, either say M10′ is not run and GG stands by A6, or design a
  measurement with enough discordant defects to decide, for example
  more defects per read or several focused readers per revision.
