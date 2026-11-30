# Theory review: note 97, reviewer focus (review 6, second reader)

**Verdict: fail, on three findings (F1, F2, F3).** F4 and F5 are minor.

- **Reviewer:** "Review the item, gates and graph tools". This thread did
  not write note 97.
- **Role:** the second independent reader of this round (decision
  2026-11-30 "Two independent reviewers read each review round of a theory
  note"). I did not read any other review of note 97. My findings are
  recorded here on their own, for M10.
- **Reviewed:** [note 97](../../theory/97-reviewer-focus-resolution.md) at
  `428d2c6e`. The note is unchanged at `33c5fd46`.
- **Declared question:** whether the note's claims follow from its inputs.
  That covers its cuts, its power and stakes arithmetic, and its no-ask
  reasoning.
- **Method:**
  - recomputed from `92-measurements/m5-kinds.csv` and `m1-findings.csv`;
  - `c2-parallel.py`'s `run()` with E[D₀] held fixed;
  - McNemar's power from the note's own discordance rates, in closed form
    and by simulation;
  - a simulation of the pilot's estimate of ρ.

  `m1.py`, `m5.py` and `m9.py` refuse to run on a shallow clone, so I read
  their stored CSVs.

## What holds

- **The groups.** Of M5's 160 theory defects, group A is 86 + 11 + 4 = 101
  (63%) and group B is 59 (37%).
- **The cuts (§3).**
  - GG = 1 − 0.65² = 0.578.
  - FF beats GG when (1 − d_f)(1 − d_o) < 0.4225. That gives d_f > 0.578
    at d_o = 0, and d_f > 0.472 at d_o = 0.2.
  - GF beats GG exactly when s·d_f + (1 − s)·d_o > d, under independence.
  - GF has no unread group.
- **The discordance rates.** Under §1's definition of GF, the focus
  alternates by revision. F then detects 0.40 per defect on average, from
  (0.55 + 0.25)/2. This gives:
  - b = 0.65 · 0.40 · 0.65 = 0.169;
  - c = 0.65 · 0.35 · 0.60 = 0.137;
  - GF's union = 0.61, which is GG at d = 0.375.
- **The power figures.**
  - McNemar at α = 0.05 is 0.13 at K = 200 and 0.23 at K = 450.
  - Under the design effect 1 + 19ρ, the power at K = 2,200 is 0.776,
    0.495 and 0.358 at ρ = 0, 0.05 and 0.10.
  - The pilot's standard error of b − c is 0.050 at 120 defects.
- **The stakes.** With E[D₀] fixed at 12.86 and r = 2, `run()` gives I1
  ×10⁻⁴ of:
  - 40.0 / 28.0 at d = 0.35;
  - 47.0 / 32.9 at d = 0.375;
  - 54.4 / 38.0 at d = 0.40.

  This is exactly as stated.
- **The A2 exit.** d_f, d_o and the dependence are properties of this
  project's reviewers, and an ask may not take up experiments (decision
  2026-11-24). So the unknowns cannot be sent.

## Findings

**F1. The pilot cannot estimate ρ well enough to size M10″. Yet M10″ "is
then sized from ρ".**

- I simulated the pilot as specified: 20 notes with 6 defects each, a
  binary discordance indicator at the note's rate of 0.306, and the
  one-way ANOVA estimator of ρ. The results:

  | true ρ | sd of the estimate | 5th to 95th percentile |
  |---|---|---|
  | 0 | 0.059 | −0.089 to 0.103 |
  | 0.05 | 0.071 | −0.057 to 0.177 |
  | 0.10 | 0.081 | −0.024 to 0.241 |

- So the pilot cannot tell ρ = 0 from ρ = 0.10.
- Over that range, the note's own figures move M10″'s size a great deal:
  - at 20 defects per note, the power at fixed K falls from 0.77 to 0.36;
  - at 6 per note, the design effect goes from 1.0 to 1.5.
- M10″'s size, and so its cost, is left to an estimate that does not
  separate the cases that matter. The same holds for the claim that
  ρ = 0.10 makes the cost "more".
- **For a pass**, do one of these:
  - size M10″ by a stated bound on ρ, such as the pilot's upper confidence
    limit, and give the cost at that bound;
  - size the pilot to estimate ρ to a precision that fixes M10″'s size
    within a stated factor;
  - drop ρ from what the pilot "estimates" and say how M10″ is sized
    without it.

**F2. Whether to spend the pilot and M10″ is put to Anthony. The note's
own objective decides it.**

- Section 4 ends: "Whether to spend the pilot, and then M10″, is a choice
  about agent time." The status line puts it to Anthony.
- The objective is I1, "correct accepted work per unit of agent time"
  (note 96 §2's table, note 92 §2.1). The measurement's cost is agent
  time, and its payoff is a rise in I1. Both are in the objective's units.
- CLAUDE.md rule 2 and decision 2026-11-30 "A question a well-defined
  question can settle goes to the researchers" say an unsettled choice is
  researched, not put to Anthony.
- The comparison can be made from what the note already has.
  - `run()` at r = 2, d = 0.35 and t_p = 3 spends about 60 t_r per note.
  - A gain of 17.5% in I1 is worth about 0.15 × 60 ≈ 9 t_r per future
    note.
  - The pilot and M10″ at the natural load cost about 60 + 1,100 reads,
    so about 1,160 t_r.
  - Break-even is then about 130 future theory notes reviewed, if focus
    works as assumed, and more if it may not.
  - The record gives the pace: 19 notes in theory reviews over 5 days,
    out of 97 notes.

  These figures are indicative only. They show that the choice is a
  derivation, with a horizon and a prior on the effect as inputs, not a
  preference.
- **For a pass:**
  - derive the value of the pilot and of M10″ in I1 units, over a stated
    horizon taken from the record's pace and a stated prior range for the
    focus effect;
  - take the decision from that, or name the input that cannot be
    sourced. An input that cannot be sourced is an A2 exit, not a
    question for Anthony.

**F3. "About 6 per note", the natural load, rests on the withdrawn 5.7
figure.**

- §4 says twenty planted defects are "about 3.5 times a note's natural
  load". That makes the load 20/3.5 ≈ 5.7.
- 5.7 is the struck M10′ text's "about 5.7 known defects each". That is
  450/79, which review 2 withdrew because the record has 160/79 = 2.0
  found per round.
- From the record, the load is:
  - about 2.0 found per round;
  - about 2.5 known per round with M7's blind finds ((160 + 36)/79);
  - 12.86 present before the first round in the I3 model §4 itself uses.

  None of these is about 6.
- The planting density is the variable the note says may change the
  split-attention effect under test. So it should be fixed from a sourced
  load, and it sets M10″'s count of notes and reads (370 and 1,100).
- **For a pass:** fix the natural load per revision read from M1 and M7
  (or the I3 model), and recompute the planting density and M10″'s notes
  and reads from it.

**F4 (minor, count). The note gives two figures for the power at 2,200.**

- §4 says "power 0.80 needs about 2,200 planted defects". The next
  paragraph says "the power at 2,200 defects is … 0.77 at ρ = 0".
- From the note's own b and c, power 0.80 needs about 2,340. 2,200 gives
  0.776, and 2,000 gives 0.74.

**F5 (minor). The status line and pointers are stale.**

- **The status line.**
  - It gives "power of about 0.2" for M10′. The body gives 0.13 at the
    corrected K ≈ 196. 0.24 was at the withdrawn K = 450.
  - It says "Reviews 1 to 3 applied", but §4 applies review 4.
- **Withdrawn M10′ still named.** "Lands in" (§1) and "Governs" still name
  M10′, which §4 withdraws.
- **Note 92's index row.** It gives M10″ as "≈330 reads". Note 97 now
  plants at the natural load, about 1,100 reads or more, after a 60-read
  pilot.
- **The literature paragraph.** It names no study for "mixed across
  studies and replications". The paragraph decides nothing, so this is
  unsourced but harmless. Cite the studies, or drop the claim.

## For a pass

1. **F1:** M10″ sized without relying on a ρ estimate the pilot cannot
   give.
2. **F2:** whether to spend the pilot and M10″ derived in I1 units, or the
   missing input named as an A2 exit.
3. **F3:** the natural load sourced, and the planting density and M10″'s
   size recomputed from it.
4. **F4 and F5:** the power figure, the status line and the pointers
   corrected.
