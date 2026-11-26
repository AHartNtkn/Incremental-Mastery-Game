# Theory review: note 79, where a column digit is committed, and what a mis-drop costs (review 2)

**Verdict: fail, two must-fix findings.** W1 to W4 are answered, and the
results in §§2–5 are right in direction. Two things still need fixing:
- §5 cites Inkpen's 15% for what it is not: it counts pick-up misses and
  misses into empty space, and it is not a rate of wrong committed
  answers (X1). The conclusion survives with the correct figures.
- §4 keeps `add.fact` on a board, but §2's own result requires its 101
  placed commits to be at the chart cell. Rule 7(d) then needs one
  template for the type's placed and unplaced uses (X3).

The 44 px slip rate can be bounded from Inkpen only partly (X2).
Reviewer: the thread that wrote review 1, not note 79's author (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `5546632`
([note 79](../../theory/79-column-digits-and-slips-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- §§2 to 6 against note 15 §7.15 item 6, §7.16, §7.17 item 4, §7.18
  rules 7(d), 8, 10 and 11, and `content/grade4/TRANSLATE.md` §1.
- Inkpen, Booth & Klawe, UBC TR-96-20, read in full:
  - 68 children aged 9 to 13;
  - 64 scored trials per style per child: 4 blocks of 16, every source
    size, target size and distance twice;
  - errors are of two kinds, "pickup errors" (missing the source) and
    "drop errors" (missing the target), and a trial ran until a
    successful drop;
  - Table 3 gives the mean errors by style and sex;
  - no error figure is broken down by target size;
  - no physical screen size is given.
- On the bank, each of §1's ten digit types was counted inside and
  outside traces that use `pv.split` and `pv.compose`.

## Review 1's findings

| Finding | Status |
|---|---|
| W1 the commit at the place is required by rule 10 | Resolved (§2), with the finding against grade 4's rack |
| W2 place labels | Resolved (§3) |
| W3 the place is a consequence of the step | Resolved (§4) |
| W4 slips cannot change the selection | Resolved in substance (§5); the figure cited is wrong (X1) |
| W5 the column sum | Passed to the trace review, but §4's interim choice conflicts with §2 (X3) |

## Common-sense look at slot-fill placement

A designer would ship this. Under each column of the chart the child
drags a digit tile from a 0–9 tray into the ones cell, and a 1 into the
cell above the next column. That is how digit tiles work in many
children's maths tools, and it matches the hand method. Two things to
watch, neither a reason to reject it:

- When a column sum is 10 or more, the child also commits 15 somewhere
  before placing 5 and 1. That is heavier than by hand. Whether it stays
  is the trace review's question (W5).
- Mis-picking a neighbouring tile is the likely slip in a tray, not
  mis-dropping (X2).

## Findings

**X1 (the 15% is not a slip rate). Must fix.** The paper says "the
children in this study made errors on approximately 15% of the
trials". That is the whole study, both styles, both error kinds. It does
not match its own Table 3 either: over 128 trials per child, the totals
come to about 19%.

Two things make it the wrong quantity for s:
- **Pickup errors** are misses of the source; the child tries again and
  commits nothing.
- **Drop errors** are misses of the target into empty space; the trial
  continues until a successful drop.

Neither is a wrong response committed. The nearest figure is drag drop
errors: 4.25 (girls) and 3.73 (boys) mean per child. Over 64 trials per
style, which the paper implies but does not state as the unit, that is
about 6 to 7%. Cite that, say what it counts, and keep §5's conclusion,
which holds a fortiori: any of these rates is far below the 1/2 that
s ≥ 1 − g needs.

**X2 (bounding s at 44 px). Correction.** Inkpen does not break errors
down by target size. A bound follows from two premises:
1. errors fall as the target grows (state it with a source);
2. each target size had equal trials, which the design gives.

Then the 32 px rate is at most twice the pooled rate, so a 44 px rate is
at most about 13% drop errors for drag (twice 6.6%, girls).

This holds only if 44 CSS px is at least as large *physically* as
Inkpen's 32 px. Neither source gives the physical size, so that premise
is open.

Which Inkpen category maps to s depends on the template:
- **On a board**, a missed drop lands on a neighbouring detent and
  commits a wrong number, so drop errors map to s.
- **On slot-fill with one destination cell**, a missed drop lands on
  nothing and is retried, so s from drops is about 0. The slip that
  commits a wrong digit is a mis-pick of a neighbouring tile, which is
  Inkpen's pickup error: about 14 to 17% per trial, on the same unit
  assumption. That applies unless the template lets the player see and
  put back a wrong tile before dropping, which TRANSLATE.md should
  declare.

State the bound, its premises, and this mapping. The research ask in §6
is then needed only for the physical-size premise.

**X3 (`add.fact` and rule 7(d)). Must fix.**
- §2 requires a product with a computed place to be committed at that
  cell. §1 shows `add.fact` feeds `pv.compose` 101 times, wherever a
  column sum is below 10 and is itself the digit. §4 keeps `add.fact` on
  note 78's board "until" the trace review rules, which contradicts §2
  for those 101 commits.
- Four of the ten digit types also occur outside chart traces:
  - `add.fact` 72 times;
  - `sub.fact` 58;
  - `div.qdigit` 16;
  - `sub.self` 13.

  Rule 7(d) allows one template per type in every occurrence.
- `slot-fill` with an R_T tray serves both kinds of occurrence, since
  its destination is "the slot the step fills": a chart cell where the
  product has a place, a rack place where it has none.
- Say that this is the template for every type with a computed place at
  any occurrence, `add.fact` included. The trace review's question
  (whether 15 is written at all) stays where §4 sends it.

## What a passing version needs

- Replace the 15% with the drop-error figures and what they count (X1).
- State the 44 px bound with its premises and the template mapping (X2).
- Apply §2 to `add.fact` and the other mixed-use types through one
  slot-fill template (X3).
