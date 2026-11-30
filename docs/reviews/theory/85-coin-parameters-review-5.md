# Theory review: note 85, coin parameters from the balance objective (review 5)

**Verdict: pass, with two corrections that change no rule.**

TT1 to TT4 are resolved. Rule M prices monuments on the reference path,
and it refuses any monument the reference would buy after t_c. Together
with the lower envelope, that gives every member a no-tail end. Prop. 8
shows that, with shared prices, a goal at every ceiling and no
post-content tail cannot both hold. The note chooses no tail.

That choice is right, but the reason given for it is not (UU1).
Property I part 2 also overstates what reviews reopen (UU2). Both are
shown below from the note's own text. Neither changes Rule S, Rule B,
Rule M or k*.

Reviewer: the thread that wrote reviews 1 to 4, not note 85 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `d6834d0`
([note 85](../../theory/85-coin-parameters-from-the-balance-objective-resolution.md)).
No tool records reviews of theory notes, so this file is the record.
Under note 87's rule for findings, each item below cites the note's own
text that it contradicts. No hypothetical input is used.

## What was checked against what

- The revision against review 4, note 76 (D3, D4, Prop. 8, Prop. 9, and
  §4 item 6 on monument gates), Anthony's 22:20 words as the note quotes
  them, and the note's own §4 and Prop. 5.
- Rule M's O3 argument and Prop. 8, by hand.

## Review 4's findings

| Finding | Status | Where |
|---|---|---|
| TT1 one standard for O3 | Resolved | Rule M: G_j = D_j·Y_ref(t_j), a monument the reference buys after t_c is refused, and lines past ℓ_max are rejected by the same standard. Prop. 8 states the trade, and the note chooses no tail (UU1 is about the reason) |
| TT2 monuments and note 76 | Resolved | Unit gates, as in note 76 §4 item 6. Monument puzzles count in P_total, ordered by the reference's purchase time, and each member's delay is a simulator output |
| TT3 wording and distance | Resolved | Rule M is now a price rule, not a surplus inequality. An open monument is at most D_j days of reference income away |
| TT4 the early-opening fix | Resolved | The fix is rule B's split, within κ, because the DAG and the units fix where puzzles open |

## What holds

- **No tail for any member.** The reference buys every level and every
  monument by t_c, by Rule S's ℓ_max and Rule M's refusal. Every other
  member has at least the reference's cumulative coins at each content
  state (the envelope). Each faces the same prices, and each passes every
  gate no later: it has more L at the same content, and the same units.
  So following the reference's purchases, indexed by content, is
  feasible for every member, and everything is bought by its own
  completion. Right.
- **Prop. 8.** Prices are shared (D2, Prop. 1). If the poorest member at
  each content state can buy everything by completion, a member richer by
  more than the remaining items' prices buys out what is open before its
  completion. Keeping something unaffordable for the richest through
  completion leaves the poorer members a tail. The argument is informal
  about item granularity, but its conclusion holds, and the note's
  numbers (39% to 46% in the toy) are the cost it keeps.
- **O1 for the reference with monuments.** While the reference saves for
  a monument, a frontier level is still affordable each day. Saving is
  its choice, so O1 holds. Rule S's t_ℓ and ℓ_max are computed on the
  path with monuments bought, so levels and monuments share one budget.
- **Monument puzzles in P_total.** Placing them in the opening order at
  the reference's purchase time keeps rule B and k* on one path.
- **D_j as a chosen input.** It is bounded above by the refusal, and its
  effect, shorter ceilings, is measured by the simulator. It is an
  authored size per monument, like a curated puzzle, not a balance
  constant left to a playtest.

## Corrections

**UU1 (the choice of no tail is right, but "fails more of the
objectives" is not).** "The choice: no tail" says a full ceiling before
completion "fails only O2", while a tail fails O1 and O3. But the note's
Prop. 5 bullet says of the same returns: "O1, read on levels, fails on
those returns". At a full ceiling no open item is unbought, so O1 ("some
open coin item is affordable") is false, as review 3's RR1 showed. So
each option fails two objectives: the ceiling fails O1 and O2, the tail
O1 and O3. Counting failed objectives does not decide between them.

The note's own sources do decide it:

- Note 76 D3 makes a ceiling before completion the push to learn. The
  player waits for something learning will reopen.
- After completion, a tail has nothing to learn and nothing to reopen.
  That is Anthony's "busy work to do when the game is essentially over",
  which O3 names.

Replace the count with that reason. The choice stands.

**UU2 (reviews do not end the everything-bought ceiling).** Property I
part 2 says that at a full ceiling "the next item is opened by learning:
the next lesson's building, or the next gate on L, which reviews also
move". The choice paragraph says "every lesson or review that passes the
next gate ends it". But the cost the note keeps is the "everything
bought" column: every open level is bought, and all of a member's gates
up to ℓ_max are passed. There is no next gate on L for a review to pass.
§4 says so itself: from then on "its coin ceiling is the buildings that
lessons add … which on its own fails D4 because reviews reopen nothing
there".

So in that column only a lesson, or a monument whose units a lesson
completes, ends the ceiling. Reviews end only the "gate ceiling" column.
State the two columns separately in Property I part 2 and the choice
paragraph.

## Common-sense look

- **The fastest player.** A level a day, monuments saved for between
  them, and everything bought as the content ends. Good.
- **A puzzler.** About 6% more income per puzzle at the curated best, and
  monument puzzles count among them. A record solution pays like one.
  Good.
- **A slow learner.** Monuments now give it something to save for in many
  quiet stretches. The rest are full ceilings, about two days in five in
  the toy. Until the next lesson there is nothing to spend on, and
  reviewing does not change that (UU2). This is the weakest part of the
  economy. Prop. 8 shows it is the price of not giving faster players a
  tail, and the note states it with numbers for the simulator to replace.
  I would ship it on those terms.
- **The end.** Fixed. Nobody waits on a purchase after the content is
  complete.
- **Neglected.** Outside O1, as §5 says. A review restores income and
  moves no price.

## The rule

Rule S, rule B with the budget κ as a stated choice, k* as conditional on
the split, Rule M, Props. 1 to 8 and Property I can be carried into
`docs/decisions.md`, with UU1's reason and UU2's two columns written in.
