# Theory review: note 88 §4c Rule M″ and §4d's shares (review 11)

**Verdict: fail, two findings and three corrections.** Rule M″ reads
Anthony's 01:09 words well on two points:

- "more expensive than a basic upgrade" is a level due then;
- "meaningful" together with "saving up for" points to the top of the
  interval.

It also treats a session as one return, which is right, though the note
gives the wrong reason. Two things fail:

- The price is set at the very limit of "one per session" for the
  reference. So every player poorer than the reference cannot get one
  per session, and the note does not source reading "the player" as the
  reference (AG1).
- §4d's new split takes its shares from the no-bonus run. At a
  continuous crossing, the per-puzzle refusal then fires at the value the
  calculation is defined to return (AG2).

Reviewer: the thread that wrote reviews 1 to 10 of note 88 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `afb4ec3` (§4c) and
`c995398` (§4d's shares)
([note 88](../../theory/88-puzzle-budget-and-monument-sizes-resolution.md)).
No tool records reviews of theory notes, so this file is the record.

## What was checked against what

- Rule M″ against Anthony's 01:09 words
  (`docs/vision/anthony-in-his-own-words.md` §6).
- Rule M″ against the decision that the second currency runs in real
  time (2026-11-26) and the day-lattice decision (2026-11-26).
- Rule M″ against Rule S, Rule M, §4's guarantee table and the
  F_ref/F_member trade (Anthony 00:20), and §4b's d.
- §4d's shares against review 8 (AD1) and game review 17's trace.

## What holds

- **Lower bound.** A basic upgrade is a level, and the level due at o_j
  costs d·Y_ref(o_j). So p_j > d·Y_ref(o_j). Right.
- **The top of the interval.** "Meaningful" gives a direction and no
  measure. "Saving up for sounds right" supports the top too, more
  directly: below about one return's coins, a monument may be
  affordable at once with no saving. Cite that sentence for the choice.
- **Rule M kept.** The reference saves for the monument, Rule S's times
  are computed with it bought, and d is computed with these prices
  spent. Right.
- **The refusal when d ≥ δ₋.** Then no price is both above a level and
  within one return's coins, so Anthony's conditions cannot all hold.
  Refusing and naming d is honest.
- **The test town.** At d ≈ 1.316 > δ₋ it is refused, and the reason is
  the content, not the rule.

## Findings

**AG1 ("the player" is read as the reference, at zero margin). Must
fix.** Anthony: "the player should be able to get one per gameplay
session, if they desire." Rule M″ sets p_j = δ₋·Y_ref(o_j), the exact
limit for the reference. The note's own "Which player" paragraph says a
member below the reference's income "needs F_ref/F_member returns".
The reference is the fastest member, with every puzzle at the curated
best (§4). So at the price chosen, every other player fails the
condition, and fails it from the first monument whose opening follows
any puzzle bonus.

§4 accepted the same gap for levels, citing Anthony's 00:20
"trade-off between the minor rewards and the big rewards". The 01:09
words are a new statement about monuments, and their subject is "the
player", not the strongest puzzler. Either source the reading or change
the bound:

- **Source it.** Argue that 00:20's trade covers monuments too: a
  player who earns less from puzzles waits longer for every purchase.
  State in §4's table that "one per session" holds only for the
  reference.
- **Change the bound.** Set the upper limit on a stated class of
  players, such as every member at that content state, or members whose
  puzzles meet some stated score. Use the least of their coins over a
  return. The interval may then be empty more often, and the refusal
  says so.

As written, the note states the consequence but not why it is
acceptable. That is a reading with no source.

**AG2 (the no-bonus shares fail the per-puzzle check at a continuous
crossing). Must fix.** §4d now sets B̄_p = (v − 1)·a⁰_p/Σa⁰ and refuses
if any B̄_p < a_p·v on the returned path. At the least sufficient v with
a continuous crossing, D(v) = 0, so Σ a_p = 1 − 1/v. Then the only split
with Σ B̄_p = v − 1 and every B̄_p ≥ a_p·v is B̄_p = a_p·v exactly.
That needs a⁰_p/Σa⁰ = a_p/Σa_p, so the no-bonus shares must equal the
shares on v's own path.

They generally do not. Review 17's trace has a⁰ = (0.19588, 0.22758)
and a at F₁ = (0.19511, 0.22658). The first puzzle's share is 0.46257
from the no-bonus run but 0.46269 on the bonus path. So at an exact
crossing that puzzle is short, and the calculation refuses at the value
it is defined to return. The test town passes only if a return-grid
jump leaves slack larger than that difference.

The sum test (D) and the per-puzzle test disagree, so the bisection
searches for one condition while the check enforces another. Make them
one condition. Either:

- define D(v) = min_p (B̄_p(v) − a_p(v)·v)/v under the stated split, and
  bisect on that, so the returned v meets the per-puzzle rule by
  construction; or
- take the shares from v's own path by the fixed-share iteration the
  builder already measured, with its own settle check and refusal.

## Corrections

**AG3 (zero margin for the reference too).** p_j = δ₋·Y_ref(o_j) is
priced at the income rate at o_j. The coins the reference actually
earns over the next return can be less, so it then waits two returns,
not one. This happens because a building's amplifier min(1, R/0.9) can
fall between reviews (decision 2026-11-26, the second currency). The
note's "buys it at o_j or the next return" assumes it cannot. Set the
upper bound by what the reference path actually earns over the return
after o_j, which the path gives. Or have the calculation check that each
monument is bought by o_j + δ₋, and refuse otherwise.

**AG4 (a session is a return, for a different reason).** The note says
returns are δ₋ apart because that is "the shortest gap that changes
anything". Coins run in real time (decision 2026-11-26), so a second
session the same day does see new coins. The reason δ₋ is right lies
elsewhere:

- a monument opens when its units are learned;
- units are stamped at the next day start (the day-lattice decision);
- so new monuments appear at most once a day, and a second same-day
  session has no new monument to buy, whatever the price.

So "one per session" binds at daily sessions, and δ₋ is the right
spacing. Session length is irrelevant. What a session can spend is the
coins earned since the last one, so the coordinator's worry about a
session shorter than a day's income does not bite. Several monuments
opening on the same day are still one per session over consecutive
days, so the condition still holds. Give this reason in place of the
one stated.

**AG5 (§4b's d > δ₋ was a report, and is now a refusal).** §4b says
that if d > δ₋ "the calculation reports d", and Anthony's "about a
dozen" levels stands until content changes. Rule M″ now refuses every
such course that has a monument. Say in §4b that the report becomes a
refusal when monuments exist, and point to §4c, so the two sections do
not give different outcomes for the same d.

## Common-sense look

- **The strong puzzler.** Its puzzle's skills arrive, the monument costs
  a day of income, and it builds it the next session. That meets "saved
  for, not excessively" exactly. Good.
- **A typical player.** Its income is lower, so the same monument takes
  it about 1.7 sessions or more. That breaks the one condition Anthony
  stated in numbers. AG1 is not pedantry. It is the case most players
  will meet.
- **The test town refused.** A town with twelve levels and d ≈ 1.3 days
  now shows no coin side at all. The refusal is honest, but it makes the
  content remedy (more levels or a longer course) urgent for any course
  shaped like it.

## What a passing version needs

A sourced reading of "the player", or an upper bound set on a stated
class (AG1). One condition for both the bisection and the per-puzzle
check (AG2). The bound or a check that uses the path's actual coins
over the return (AG3). The session reason given from the day lattice of
openings (AG4). §4b pointed at §4c's refusal (AG5).
