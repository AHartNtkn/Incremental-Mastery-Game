# The search cost of long items

2026-11-26. Claude's research. Procedure only: no subject content. Derived
from [note 37](archive/37-certifying-route-sets-resolution.md) (certifying route
sets), applied to interfaces whose moves read only their own inputs. It
answers the question the Book I restart raised: whole-task items whose
worked solutions run to tens or hundreds of commits must have their
admitted route sets certified (note 15 §7.16 rule 5, §7.18 rule 13), and
forward search to the cap grows as T(q, b) = Σ qⁱ (note 37). The caps are
part of each item's format (note 37 Q3, "tighten the cap") and raising a
state limit does not change exponential growth, so the answer cannot be a
larger limit.

## Definitions

- **Move, commit, route, admitted, cap b, U(h):** as in note 37.
- **Local move.** Its legality and its products are functions of the
  objects and facts it names as inputs (including their positions), and it
  only adds to the workspace. Nothing it does depends on what else the
  workspace holds.
- **Local success.** The success test, and every scored event that a claim
  reads, reads only named objects and facts of the final workspace.
- **Ground instance.** For given givens, the finite set of objects, facts
  and ground moves (a rule with a binding of its inputs) reachable within
  b commits, when that set is finite.
- **Construction move.** A move whose product is a new object (a point,
  line or circle in a drawing interface). **Inference move:** a move whose
  product is a fact about existing objects.
- **Relevant ground moves R.** The ground moves from which some success
  fact can be reached backwards: a move is relevant if one of its products
  is read by the success test or is an input of a relevant move.

## Result

**L1. Under locality, an admitted route uses only relevant moves, and every
commit of it is an ancestor of the success.** Take a success h and let A be
the commits from which a fact the success test reads can be reached
through recorded inputs. A replays: each commit in A has its inputs among
the givens or the products of A, and its legality reads nothing else. A
succeeds, since the success test reads only facts A produced. If A ≠ K(h),
then A is a successful proper subset and h is not admitted. Every commit of
an admitted route is therefore an ancestor of the success, and so a
relevant ground move. The converse fails: a route whose commits are all
ancestors can still have a successful proper subset wired differently, so
the minimality test of note 37 is still run, but only over ancestor-closed
subsets.

*Consequence.* The search of note 37 Q1 runs over subsets of R, not over
the whole menu. This is note 37 Q1 method 2 (the relaxed planning graph)
made exact: the proof it asks for, that the skipped moves cannot influence
a guard, choice event or later observation, is locality itself.

**L2. Forcing of an execution or inference unit is a reachability test.**
Under locality, every success contains an admitted subset (note 37 Q4,
finite descent), and that subset avoids u if the success does. So u is
forced within b exactly when no success within b avoids u. Compute the
closure of the givens under all ground moves except those of u (each
ground move fires once its inputs exist; cost linear in the ground moves
and their inputs). If the success facts are not in it, no success avoids u
at any length: d₋ = ∞, exact and global, with no cap needed. If they are,
the bypass exists and only its length is open: find the least number of
commits that derive the success facts in that closure (a minimum
derivation; an exact search over the closure's producers, note 37 Q1
method 1) and compare it with b.

**L3. The cost of long items is the cost of their constructions, not their
inferences.** Inference moves add facts about existing objects, so they
never enlarge the ground instance's objects. Construction moves do. With N₀
given objects and p(N) a bound on the objects one construction can add
(automatic crossings included), the objects after c constructions are at
most N_c, where N_{i+1} = N_i + p(N_i) (note 37, "price the encoding before
solving"). Facts are then bounded by the sum over fact kinds of N_c to the
kind's arity, and ground inference moves by the sum over rules of N_c to
the rule's arity. The closure of L2 and the relevant set R are polynomial
in N_c. So the price of an item is fixed by c, the number of construction
moves a route may contain within the cap, and is polynomial for any fixed
c, however many inference commits the routes contain. A long chain of
inferences is cheap; a long construction is what grows (N_c can grow
doubly exponentially in c when p is quadratic).

**L4. Free placements must be partitioned first.** A move that places an
object at a freely chosen position has infinitely many products, so the
ground instance is infinite and nothing above is priced. It is priced only
after the positions are partitioned into finitely many cells within which
every guard and every later observation agrees (note 32; note 15 §7.18
rule 12, cells). Without such a partition the item is unpriced and stays
uncertified (note 37 Q4).

**L5. Choice and recognition events are not local.** A choice is emitted
when a menu offers at least two options (note 15 §7.12 item 3). The menu
depends on the whole workspace, so a claim about a choice unit reads a
non-local observation. For those units, search the product of the
workspace with the menu state, as note 37 Q2 prescribes for observations
across a boundary. L1–L3 still restrict the workspace part of that
product.

**L6. When locality fails, find the first failing move.** If an
interface's move reads more than its inputs (a menu, a global count, the
absence of an object), L1–L3 do not apply to items that offer it. Report
the move and fall back to note 37 Q1's priced methods for those items.

## What this decides

- **The order of work at the Interfaces step.** For each item and
  realization cell: check locality of every offered move (L6); price N_c
  and the size of R for the cap (L3, L4); decide forcing by the closure
  (L2); enumerate admitted routes as minimal derivations within R for
  conformance (§7.16 rule 5). Publish the price before searching, as
  note 37 requires.
- **What a large price means.** If the priced search is beyond the build
  limit, the item is uncertified, not failed, and note 37 Q3 chooses among
  changing the givens, masking the palette, tightening the cap and
  splitting, by declared costs. Raising the cap or the state limit is not
  among them.
- **Still open.** The build limit and the costs that note 37 Q3 asks to
  declare have no owner. By the question standard (Q1), the ask is written
  when an item's computed price first exceeds a limit, because only then
  does its answer change a decision; until then every item is priced and
  certified under L1–L6 or reported uncertified.

## Why

L1 is the subset argument of note 37's admitted-route definition applied to
moves whose guards read only their inputs: deleting work no success depends
on cannot break a replay, so such work cannot be on a minimal route.
L2 follows because forcing is a statement about every route, and every
success contains a minimal one. L3 is note 37's pricing recurrence with the
observation that only constructions enlarge the set that every other count
is taken over. Note 37's lower bound (one inspection per construction set)
is not contradicted: its guard reads a whole construction set, which is a
move with unbounded arity, and L3's bounds are polynomial only for bounded
arity and fixed c.
