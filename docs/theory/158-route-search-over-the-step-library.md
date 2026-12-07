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
- a production in the mask checks a result it does not compute and declares no results (§1 item 2). Grade 4's
  recognitions declare theirs (`options`: a clause's relation in each order its check accepts, a rectangle's
  sides, an equation's forms); its `cnt.choose` accepts any whole number from 1 and cannot list them.
- a production in the mask is one the subject's hook names as giving only some of its results: `FREE`, a
  step that takes a place from a continuum (Book I's point taken anywhere, and constructions whose place the
  method chooses), and `CHOICES`, a choice its `apply` gives nothing for.

A node is certified when every one of its gate items is; generated gates have no problem and stay provisional
(P §7.15 item 7). A search that stops at its limit is not a failure and certifies nothing (P §7.15 item 12;
questions.md Q-FORCING, "Answers removed": "Where it finishes, the gate is certified as before").

LIMIT is 20,000 moves (a move is a production on a tuple of carriers its ports take). It is the convention
recorded under Q-ROUTES ("Bounded search, default 20,000 states"), not a derived number; a state of the
closure is reached by a move, so moves are what the limit counts.

**What a shortcut is.** A route the search finds is a skill-free strategy: the same steps on the same places
of whatever problem is posed. The locked "It must take the skill to pass" and the guess bound (decision
2026-12-07 "The guess bound is FSRS's own 1 in 10": a player without the skill may pass no more often than
MAX_GUESS = 1/10, whatever they do, note 136 §2) settle when one counts:

1. **A route is a shortcut when it passes more than MAX_GUESS of the skill's instances.** For a step posed
   alone (a family `step:<production>`) the instances are the gate's own problem and the production's other
   stored applications on the sampled problems (its uses, the evidence of the domain, P §7.2); the route is
   replayed on each, a step that chose among several results making the same choice. A route that passes on
   the anchor's numbers only is a coincidence and counts once among them. Where a gate has no other instance
   (a where-step's or a pick's anchor, a sampled family), its own problem is the only evidence, and a route
   that passes it is a shortcut of the gate as posed.
2. **A move is a step like any other.** Copying a given, writing the givens as the answer, or reading a part
   of a value computes nothing, but it is a strategy, and copying the input passes every instance of `× 1`.
   Note 136's skill-free strategies (recall, an answer sheet, random play) do not include it, so gate G14
   does not bound it either; it is bounded here.
3. **An answer every instance shares is no exemption.** If every instance's answer is one value, a route (or
   an answer sheet, note 136 §3) that writes it passes all of them.
4. **An act is typed as the subject types it** (P §7.9 rule 3, grade 4's `canonical`): a "largest that fits"
   whose share fits exactly is the division fact, so it is not in the closure when the fact is the unit.
5. **A where-step is searched like any other unit.** Its anchor's checker judges the value its operation
   gives on the inputs chosen (`where_ok`), so a route that reaches that value without the operation passes
   it, and the gate does not show the choice (§1).

Where a skill's content is exactly a move (n × 1 is n, a whole as n/n), every route of it is moves and the
locked text allows its problems to be passed by them ("unless repeating those moves on new values is exactly
what the skill is"); the search cannot tell that case from a bypass, so such a gate stays provisional and is
listed, and its certificate is the problem side's posing, which mixes it with problems those moves fail (§5).

**Choosing the problem.** The anchor chooser (grade 4's `tools/split_anchor.py`) takes, among the stored
applications of a step in its existing order, the first whose anchor the search finds no shortcut for, under
the units on every worked solution the step is used on (a superset of what the gate's mask holds, since the
DAG's edges are read off the same uses, note 156); the dag stage then searches every gate under its own mask
and reports what is left.

## 4. What it found (2026-12-07)

Grade 4, 222 searched gate items (one node's gate is generated). The first search: 127 separated, 66
shortcuts, 17 stopped, 12 unsearched. Two records were then fixed: a where-step on division whose step was the
division in its "digits moved" form (a call the operation makes in one step on the operands it chose is now a
form of it), and a factor's partner read off a quotient already found, which divides nothing and so chooses
nothing (grade 4's `teacher.partner`). The 12 unsearched recognitions now declare their results (§3).

Now (§3 as above), with the anchor chooser searching every skill's stored occurrences (§3, "Choosing the
problem") and grade 4's pictures drawn (a shape, a protractor reading and two rays are dicts of what is drawn,
so their counts are not on the page as numbers; they were lists, whose counts the search read as cells): 165
separated, 34 shortcuts, 24 stopped, so 165 of 223 nodes are certified. No stored occurrence avoids the 34. In
25 the answer is a given, a part of one, or the givens rearranged (`mul.one`, `pv.bring_down`, `div.zero`,
`pv.all_zero`, `frac.whole_as`, `geo.rect_sides_from`, `frac.of_parts`, `frac.cmp_like`, `dec.in_units`,
`card.largest_left`, `card.smallest_left`; 14 where-steps whose operation copies the value chosen). In four
(`pv.ones`, `pv.tens_count`, `pv.div10`, `aux:round_digit:digits[j]`) it is a digit of a number written in
the chart. Five where-steps (`aux:divide:part,used`, `aux:frac.cmp_like`, `aux:insert_all:placed[i - 1],x`,
`aux:logic.and_not`, `aux:partial_products:p,u`) show in every occurrence's earlier work values a held step
turns into the answer. Each is listed in `content/grade4/procedure/routes.json`; where the moves are the skill,
the posing settles them (§3).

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
