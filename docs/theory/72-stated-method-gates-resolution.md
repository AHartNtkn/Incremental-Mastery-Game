# 72. Families whose every route adds two or more units: stated-method realizations

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

**Status:** research (Claude, 2026-11-26); a rule by the decision of 2026-11-26 "Stated-method realizations for families no whole-outcome realization can ship". Governs: the gate realization of a family whose every whole-outcome realization fails §7.15 item 1 (note 15 §7.14 item 4; note 35 L1-L2). Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** `procedure/dag.py` (note 67) refuses a family when every
realization has two or more admitted methods and each method has two or
more units that some other method lacks. That method's lesson would then
introduce several units (§7.15 item 1). Note 67 §1 names three remedies:
a realization with one method; method nodes with their own scored gates
(note 35 L2 item 3); or written problems between the methods' steps.
Which of them can work, and which one does the procedure select?

## 1. Measured

Grade 4 bank at 0d72b4e (271 problems, 216 atoms). A family is flagged
when every bank problem of it has w ≥ 2, where w is the least, over its
methods, of the method's units outside the units common to all of its
methods. 37 families are flagged.

Draws from each flagged family's own generator (5,000 to 20,000 seeded
draws per family, `extend.py` seeds) split them into two groups:

- **9 families** have instances with w ≤ 1: area_perimeter, between_test,
  dec_compare, equiv_denominator, equiv_test, frac_plot, mixed_sum_test,
  scale_read and sum_times. Usually the instance has one method only, as
  when only one way applies. These realizations were added to the bank
  (`extend.py FAMILY:@gate`; decision of 2026-11-26).
- **28 families** have no such instance in any draw. Two examples. In
  angle_equation every instance admits both the difference equation and
  the missing-addend equation. In estimate_total each of the two or three
  numbers is rounded by one of two taught methods, so the routes are the
  products of those choices.

## 2. Why no other realization or added problem helps

**Proposition.** Let v be a whole-outcome gate with routes r₁ … r_k, and
let M be the union of the components of v's predecessors (C5–C7 of note
67). Then M ⊆ ∩ᵢ units(rᵢ).

*Proof.* u precedes v only if, on every route rᵢ of v, some route of u's
gate (base steps removed) embeds in rᵢ (C4–C5). Embedding maps steps to
steps of the same type, so the units of that route of u are units of rᵢ.
u's components K[u] are the units common to all of u's gate routes. So
K[u] ⊆ units(rᵢ) for every i. Embedding composes (C4), so the same holds
along the transitive closure. ∎

So v's lesson introduces at least min over i of |units(rᵢ) − ∩ⱼ units(rⱼ)|
= w units, whatever the rest of the graph is. **Written problems between
the methods' steps cannot lower w.** No predecessor can hold a unit that
only some routes use. A whole-outcome realization of these 28 families
cannot ship on the DAG contract. That is note 35 L2 item 1's case ("if
the two routes separately need mastered a or mastered b and neither is a
predecessor… report that the proposed contract cannot ship on this
graph"), and its remedy is the other one it names: "use another feasible
whole realization for the outcome".

## 3. A stated-method realization is such a realization

A realization is a whole task of the class: the same goal and the same
checker on the answer (§7.14 item 1). The routes it admits are fixed by
the task itself. The task may state the method ("find the length by
writing a difference equation") as part of its givens. Then:

- **Its stored trace is one method,** the stated method's trace exactly
  as the family's solver writes it, plan decisions included. The player
  still commits each plan decision: the statement makes the right pick
  readable, and nothing is supplied (§7.16 item 10), dropped or merged
  (§7.16 item 7).
- **It forces its method** (note 35 L2 item 2). Every other method's
  route is refused by the interface (§7.16 rule 11, "or the interface
  refuses it"), so d₋ = ∞ and d₊ < ∞.
- **A pass certifies the outcome.** The checker on the answer is the
  family's. A pass also certifies the stated method's units, which is
  more than the outcome needs and never less.
- **Its lesson adds at most one unit.** With one route, every atom on it
  has a single-step node (realized or generated, C3), and that node is
  called on every route of the gate (C4–C5). So the gate's new units are
  only the units on no other node, as for any one-route family.

The class stays the family's class: one class per registered whole task
(C2), with the stated-method problems as candidate realizations next to
the unrestricted ones. The candidates are
ranked by L1 order as usual. The unrestricted problems remain practice
items, which accept any admitted method. They are placed only where the
frontier makes some route doable (note 35 L1, "additional bank items").

**Method nodes (L2 item 3) are not selected.** They need "the registered
objectives [to] call for separate mastery" of each method. Grade 4's
registered whole tasks are its families; no source or decision registers
mastery of each taught method as an objective. Units on the methods that
are not stated are taught by no gate. A unit no gate's route calls is not
a DAG node (§7.15 item 5).

## 4. The rule

For a family F whose bank realizations all fail §7.15 item 1 on w:

1. Search F's Θ for an instance with w ≤ 1 (`extend.py F:@gate`). If one
   exists, add the least such instance, in dag.py's order of
   realizations, to the bank as a realization of F.
2. Otherwise, take the least stated-method realization in dag.py's order
   of realizations: over F's draws, the (instance, method) whose method
   has the fewest steps. The method's key is the sequence of its plan
   picks, the choices where more than one taught method applies
   (`Trace.pick`, `taken` in grade 4's teacher), or the method's name
   where the solver names its methods itself. Store it as a generated
   problem of F itself, like the realizations of rule 1. Its givens are
   the instance's givens plus the stated plan, the words of its plan
   picks in order. The plan is not a parameter of Θ: the instance is the
   givens without it. It stores that method's trace alone. F's
   certificate covers it, since the instance is in F's Θ and the trace is
   one of F's traces there (§7.18 rule 12).
3. If neither exists, F cannot ship on the DAG contract (L2 items 1 and
   4): report it, with its routes' extra units.

## 5. Open

- Whether a stated method is a problem the target distribution contains.
  The sources do state methods ("use a model", "round to the nearest
  hundred by…"), but §7.2 estimates the distribution only from the
  sources, and no grade 4 family samples such prompts yet. Rule 4.2 adds
  the realizations as generated gate candidates (§7.14 item 1: the gate
  bank is generated from the registry). It does not add them to D.
- *Answered by [note 91](91-free-commits-carry-no-evidence-resolution.md) (adopted 2026-11-30): such a pick is a free commit, unscored and not an observation of the unit.* Whether the plan decisions of the unrestricted family ("either works")
  are units a gate must certify at all. When every option applies on all
  of Θ, a pick recognises nothing that varies (§7.15 item 5).
