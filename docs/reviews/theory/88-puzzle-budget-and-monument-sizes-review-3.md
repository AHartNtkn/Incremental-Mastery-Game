# Theory review: note 88 §4, Anthony's three rules (review 3)

**Verdict: fail, one finding and two corrections.** WW2, WW3 and WW4
are resolved, and so are XX1 and XX2. WW1 is not. Prop. 4 reduces the
problem to k = G(k) on the premise that ℓ(t) and ℓ_max "do not depend on
k or F". Rule S's own definition makes them depend on both: within a
round, each level bought raises income by a factor set by k, and the
next levels cost the same. Review 2's toy, run at five values of k,
gives ℓ_max from 8 to 14. So G's monotonicity, which the iteration
needs, is not shown.

Reviewer: the thread that wrote reviews 1 and 2 of note 88 (CLAUDE.md
rule 3, workflow-correction.md W8). Reviewed at `76d6a7f`
([note 88](../../theory/88-puzzle-budget-and-monument-sizes-resolution.md)).
No tool records reviews of theory notes, so this file is the record.
Under note 87, the finding cites the note's own definition and a run of
it. No planted input is used.

## What was checked against what

- §4 and §5 against review 2, note 85 (Rule S: one price per level,
  δ₋·Y_ref(t_ℓ), the same for every building; Prop. 7; Rule M), and
  Anthony's 00:12 and 00:20 words.
- Prop. 4's reduction, by hand and by review 2's toy (reference at
  λ = 1, N = 200, F = 1, a level's price set at one day of income when
  the reference first needs it, cheapest level first). The toy was run
  at k = 1.2, 1.5, 2, 3 and 4.

## Review 2's findings

| Finding | Status | Where |
|---|---|---|
| WW1 the fixed point | Not resolved | Prop. 4 states k = G(k) and iterates from 1, but its premise that ℓ_max is independent of k and F is false (YY1) |
| WW2 late puzzles | Resolved | §4: a bonus that starts at the end cannot change what is affordable by the end, so (a) and (b) cannot both hold for such a puzzle. That is right, with shared prices. The construction refuses by name (YY2 is about which set it computes on) |
| WW3 the reference's guarantees | Resolved | The table states O1, Property I part 1 and Rule M's no-tail argument for members below F_ref, and names it as Anthony's 00:20 "trade-off between the minor rewards and the big rewards" |
| WW4 "decent" and "max" | Resolved | (b)'s "really good" is later and more precise, so it sets the reference. "Max" is read as the best known attainable score, the curated best. Beating the curation still pays, but outside the balance, and that keeps ε out of k. That is a reading with its reason |
| XX1 two live versions | Resolved | The status block, §2's list and §5 now match §4 |
| XX2 first order | Resolved | The closed form is labelled sufficient, not least |
| XX3 h and the phrases | Partly | The two phrases are now read separately. h is YY3 |

## What holds

- **WW2's impossibility.** Prices are shared. The reference buys
  everything at about t_c, and its bonus from a puzzle that opens at
  t_c − T adds at most B̄_p·∫X over T. So the leave-one-out member is
  short by about that much, which tends to 0 as T does, and (b) can hold
  only if something stays for sale after t_c, against (a). The note
  states this, and does not hide it in a reading.
- **The guarantee table.** Each row follows from prices set on F_ref:
  a level costs F_ref/F_member of the member's days. Each wait is
  shortened by a puzzle improvement (note 85 Prop. 2), which is the
  trade Anthony names.
- **(a) by the gates.** Items open by lessons and units, so nothing can
  be bought before its content, whatever a member's coins.
- **I_p decreases in k at a fixed ℓ(t).** X ∝ k^(ℓ(t) − 1)·Σm_i grows
  faster with a larger k, so ∫X/X_c falls.

## Finding

**YY1 (ℓ(t) and ℓ_max depend on k and F, so the reduction to one
variable fails). Must fix.** Prop. 4: "each level costs one day of the
reference's income when due (Rule S), so the frontier climbs one level
per round of n(t)·δ₋ days whatever k and F are". But Rule S sets one
price per level, p(ℓ) = δ₋·Y_ref(t_ℓ), "the same for every building"
(note 85 §2). Within a round the reference buys level ℓ on its n
buildings in turn, all at that one price. Each purchase multiplies one
building's output by k, so after j of them income is
Y(t_ℓ)·(1 + (k − 1)·j/n). The round therefore takes about

  n·δ₋·∫₀¹ dx/(1 + (k − 1)x) = n·δ₋·ln k/(k − 1),

which is n·δ₋ only as k → 1 and 0.69·n·δ₋ at k = 2. The frontier climbs
faster for a larger k. A puzzle opening on the reference path also
raises F_ref, and with it income, within a round, so the budget speeds
the frontier too. The toy, with only k varied:

| k | 1.2 | 1.5 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| ℓ_max | 8 | 9 | 10 | 12 | 14 |

So G(k) = (1/(1 − Σa_p(k)))^(1/(ℓ_max(k, F) − 1)) has two opposing
dependences. Σa_p rises with k, through I_p. The exponent
1/(ℓ_max − 1) falls with k. Its monotonicity is not established, so
"the sequence increases, and it converges to the least fixed point" does
not follow, and existence is open too. The calculation has to be stated
on the pair (k, F_max) with ℓ(t; k, F) and I_p(k, F) from the reference
path, together with either a proof that the map is monotone (then the
iteration stands) or another computation with a stated convergence
condition. Anthony's 23:08 rule needs this: an iteration without a
convergence argument is not yet a calculation.

## Corrections

**YY2 (which puzzles the calculation runs on).** "Until it is answered,
the calculation runs on the puzzles it can satisfy and refuses with the
list of puzzles whose a_p blocks it." Many subsets of puzzles have
Σa_p < 1, so "the puzzles it can satisfy" is not one set. Choosing a
subset would be a picked value. State a rule. Either refuse the whole
calculation with the list, or exclude puzzles by a stated criterion such
as the latest-opening first. Also state what bonus an excluded puzzle
carries meanwhile: none, or Rule B′'s floor.

**YY3 (h = δ₊ is still a lower bound).** The new argument is that a wait
of up to δ₊ is reasonable for a weekly player, so h ≥ δ₊, and Prop. 1
prefers the least budget, so h = δ₊. But (b) requires that the
leave-one-out wait be not reasonable. The sources show that waits up to
δ₊ are reasonable. They do not show that a wait just over δ₊ is
unreasonable. Prop. 1 chooses the least budget among those that meet
(b). It cannot choose how (b) is read. With the threshold of "reasonable"
known only to be at least δ₊, a budget built on h = δ₊ meets (b) only if
the threshold is exactly δ₊. Record h = δ₊ as the weakest reading the
sources allow, and say that a larger threshold raises F_max. Do not
describe it as "the value the sources fix".

## Common-sense look

- **A strong puzzler.** The reference: a level a day, and everything
  bought as the content ends. Good.
- **A player who skips puzzles.** The table now says plainly that it
  buys levels every F_ref/F_member days and finishes late, and that a
  puzzle is the remedy. That is Anthony's stated trade.
- **A capstone puzzle.** Refused by name, with a question to Anthony
  that is honestly put. The game still needs YY2's rule for what it
  computes meanwhile.
- **The numbers.** Until YY1 is fixed, k could come out anywhere the
  iteration happens to stop. That is the one thing that still has to be
  computed properly.

## What a passing version needs

The calculation on (k, F_max) with ℓ(t; k, F), with monotonicity proved
or another computation that has a convergence condition (YY1). A stated
rule for the puzzle set while §4's question is open (YY2). h recorded as
the weakest reading (YY3).
