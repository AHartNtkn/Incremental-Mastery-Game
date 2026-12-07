# 158. The route search over the step library, and what it certifies

**Status:** rule (Claude, 2026-12-07), built as `procedure/routes.py` and read by `procedure/dag.py`.
Governs: procedure/routes.py; node status in procedure/dag.py (P §7.15 items 7, 10, 12; §7.16 rule 11).
Carried into P §7.15 item 12 and decision 2026-12-07 "The route search over the step library is built".

**The question.** P §7.15 item 12 asks for a bounded search for the routes the stored traces don't cover,
and §7.16 rule 11 says what it is for: "containment over every valid derivation (§7.13) and ... shortcuts
that skip the unit a gate certifies, which are fixed by choosing the problem, never by refusing the route".
Note 67 C9 makes a node provisional while one of its gate items "lacks a certified route set". The search
was never built on the skill side (the problem side's search over compiled items is not something the skill
side may read, procedure/tasks.md), so every node of every bag was provisional. What exactly is searched,
what counts as finishing, and when does a gate's route set count as certified?

## 1. The search

A *route* of a problem is a sequence of steps, each applying one registered production of the subject's step
library to carriers already on the page: the givens, the cells of a structured value (`#k`, read once, as
`check.py` reads them), and the products of earlier steps. A step is judged as the step check judges a stored
step: arity, ports, bounds, then run (or check). A route *passes* when its last result passes the problem's
end state (§2). That is P §7.16 rule 11's "valid derivation", and "an attempt is judged by its end state"
(decision 2026-12-01 "Items are playgrounds").

Every production is a function of its inputs and a step never removes a carrier, so the carriers any route
reaches are the closure of the givens under the allowed productions, and a passing route exists exactly when
some carrier of the closure passes as a last step. The search grows the closure one carrier at a time and
tries each tuple of carriers once, when its last carrier arrives. It ends when a route passes, when the
closure is complete (*finished*), or when it has tried LIMIT moves (*stopped*). This is exhaustive over
routes for the existence question, which is the only one separation asks; it is far cheaper than a search
over sequences of steps, which revisits the same carriers in every order.

**What the traces seed** (P §7.3's "the route search over the step library that P §7.3 seeds with the
traces"). The library leaves three things open, and the stored traces fix them:

1. a production whose ports take a run of any length (`<sort>*`) is tried at the lengths the bank's traces
   apply it with;
2. a production that checks a result rather than computing one is tried with the results it declares
   (`picks`, `options`) and those its steps in the problem's own traces give; where it declares none, other
   results are not in the closure (§3);
3. a production that declares `ends` writes the answer: no step reads the answer boxes, so it is tried only
   as a route's last step, and with as many inputs as the problem's stored answer has parts (the answer
   boxes the problem has). Without this the closure of grade 4's `ans.state` is lists of lists of every
   length the bank uses, and no search of grade 4 finished.

**Separation.** For a node v whose new unit is u, the gate's mask is the base, the units of what a player
holds when the gate is posed (v's strict predecessors' components, and the prerequisites its problem poses
beyond them, as `dag.py` computes M(v)), and u (P §7.15 item 10). A route of the gate under the mask that
never applies a production making u, and passes, is a *shortcut*: a player without u passes (§7.16 rule 11).
The productions making u are its own step types; for a pick (`pick:<goal>:<card>`) its card; for a where-step
(`aux:…`) the operation whose inputs it chooses, in every form the values give it (the subject's `canonical`,
read off the bank's steps that carry a where-step). The search for a shortcut is the closure under the mask
less those productions.

## 2. The end state

A gate's end state is its checker when the checker judges the result alone. A checker that reads the steps
(Book I's written-anchor checkers confirm that the anchor's declared rule is its one taught step) judges a
method, not an end state, and certifies nothing about other routes: the subject gives the end state in
`tools/routes_hook.py` (`end_state(family, problem)`), or the gate is *unsearched*. Book I's hook reads the
anchor's goal: a statement is reached when the last result states every fact of it, a construction when it
states the facts its new points carry, a decision when it decides the option its stored step decides.

## 3. What certifies

A gate item's route set is certified (note 67 C9) when its separation search **finishes with no shortcut**
and the closure it finished is every valid derivation under the mask. It is not, and the search says why
(`procedure/routes.json`), when:

- the subject's traces open scopes (a supposition, a call) and the closure does not open them;
- the step builder completes a step beyond its inputs (`extras`: Book I supplies a triangle's vertices and
  the points a parallel is written with, and runs each production under the figure's readings) and the
  subject's hook gives no `apply` that does the same;
- a production in the mask checks a result it does not compute and declares no results (§1 item 2).
- a production in the mask is one the subject's hook names as giving only some of its results: `FREE`, a
  step that takes a place from a continuum (Book I's point taken anywhere, and constructions whose place the
  method chooses), and `CHOICES`, a choice its `apply` gives nothing for.

A node is certified when every one of its gate items is; generated gates have no problem and stay provisional
(P §7.15 item 7). A search that stops at its limit is not a failure and certifies nothing (P §7.15 item 12;
questions.md Q-FORCING, "Answers removed": "Where it finishes, the gate is certified as before").

LIMIT is 20,000 moves (a move is a production on a tuple of carriers its ports take). It is the convention
recorded under Q-ROUTES ("Bounded search, default 20,000 states"), not a derived number; a state of the
closure is reached by a move, so moves are what the limit counts.

The search is over derivations. A guess that writes a right answer without a step is not a route, and how
often one passes is gate G14's (P §7.18 rule 9), on the problem side.

## 4. What it found (2026-12-07)

Grade 4, 222 searched gate items (one node's gate is generated): 127 separated, 66 shortcuts, 17 stopped,
12 unsearched (a `rel.*` or `geo.rect_sides` recognition in the mask checks results it does not compute).
So 127 of 223 nodes are certified. Of the shortcuts, 52 use base steps only: the answer is already on the
page or is the givens rearranged (a written anchor whose result equals an input, `mul.one`, `pv.bring_down`;
a where-step's anchor whose earlier work shows the value it asks for), and 12 compute it with a step the
player holds (`card.decide_fits_low` answers `card.decide_fits_high`'s anchor). Two where-steps' anchors are
shortcuts by their own stored step: the step's rule is not a form of the operation its `aux` names. Each is
fixed by choosing the problem (§7.16 rule 11) or the record, on the skill side; they are listed in
`content/grade4/procedure/routes.json`.

Book I, 275 gate items: 270 stopped, 5 finished but unsearched (Book I's traces open suppositions), no
shortcut within the limit. No Book I node is certified, and none can be until its hook gives `apply` and the
closure opens suppositions (§3). That is the remaining build for Book I.

## 5. Not settled here

- **Where the closure is infinite.** Arithmetic and constructions make the closure infinite, so a search that
  stops proves nothing (grade 4's 17; nearly all of Book I's). Whether a carrier is in the closure of
  arbitrary computable productions is undecidable in general (it contains the halting problem), so no
  certificate exists from the library as it is declared: one needs a property of the productions that
  bounds what they can make (a measure that every allowed production does not increase toward the goal).
  Which property, declared how, is the open problem; until it is settled such gates stay provisional, as
  Q-FORCING's row records.
- **Other methods of the domain's problems.** Edges come from the kept method's uses (note 156, note 144:
  each method is its own skill). A route of a sampled problem with fewer units than its kept method would
  change which method is kept; the search is not yet run on the sampled problems for that.
