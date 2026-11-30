# 100. Counting binding alternatives in grade 4's evidence

**Status:** research (Claude, grade 4 thread, 2026-11-30); round 4, after reviews 1 to 4 failed rounds 1 and 2 and note 102's answer (not determined) left round 3's pending decision open. §2 items 3 and 4 are re-derived from note 69 rules 1 and 2: grade 4's `ports` law is (H). Governs: note 69 §4 rule 4 at grade 4's translate, certify, rank and record stages; grade 4's `ports` pick law (§7.18 rule 6); note 99 §4 step 1. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 69 §4 rule 4 says the m and a of G14, the guess rate and e (§7.18 rules
8, 9, 11) count the binding alternatives as well as the responses. Grade 4's evidence counts
responses only (note 99 §2). What is a binding under grade 4's `ports` law, what is the count at one
context, and how large is the change?

## 1. How large it is (bounds, measured at the trace step's arity on one trace)

The figures below are measured on every bank trace step whose selected template's law picks
`ports` (option-drop, number-board and every field), at record c4f4fbd5. The display at a step is
the givens, the earlier steps' results on that trace, and the components of either that some step
of the problem reads (§2 item 1). The binding's length is fixed at the trace step's own number of
inputs, and the accepted bindings are those of the same trace's enabled steps of the type. At one
length, (O′)'s groups are among (H)'s and (H)'s among (O)'s, and §3 counts (H) at every length the
law allows and the enabled steps of every alive method, so the b of the "distinct carriers,
ordered" row is a lower bound on §3's; the other rows count (O) or a quotient of it and bound
nothing about (H). The a is a lower bound too (one trace's enabled steps are a subset of the
alive methods'), so the "a < b" rows bound nothing in either direction; they show the order of the
change, not its size (review 3 F2).

| | contexts |
|---|---|
| contexts of the 176 types with a `ports` law | 5,329 |
| a < b, a carrier allowed in several ports (ordered, or as multisets) | 4,945 |
| a < b, distinct carriers, ordered | 4,948 |
| a < b, distinct carriers, as sets | 4,736 |
| too many assignments to enumerate (more than 400,000) | 98 to 105 |

13 types have a = b at every bank context under these bounds. They include `ang.full_turn`,
`ang.straight`, `unit.area` and `unit.perimeter`.

Bank trace steps that bind one carrier to two ports (an input list naming one carrier twice):
183 over all traces, in six types. Two of them have `one` laws under their selected templates
(`card.put` on card-drop, `pv.all_zero` on tile-to-cell), where the pick binds one carrier and the
question does not arise. The other 147 are in four `ports` types: `add.fact` (number-board),
`frac.decide_same`, `frac.cmp_like` and `frac.via_numerators` (option-drop) (reviews 1 F3, 2 F2).

Of the 176 `ports` types, 45 have a signature with an unbounded `<sort>*` token (review 1 F7).

So rule 4 is not a correction at the margins. It changes e for most types that a field, a board
or an option set serves, and only for those.

## 2. What the texts settle

1. **The display.** Rule 1: offers are computed from the display, never from the traces. The
   carriers are what the compiler lays out: each given, each product, and each component a step
   reads (compile.ts, "a component a step reads is laid out on its own carrier"). At a context, the
   display holds the givens and the route's earlier products.
2. **The accepted acts.** Rule 2: an act is correct exactly when its binding and response equal an
   enabled step of a method still alive. So a counts, over the enabled steps of the type on every
   method whose steps so far agree with the route, the pairs of that step's binding with a response
   the step accepts: its result, or for a check type the responses its stated runs accept
   (`translate.accepted_in`; decision "Grade 4 counts a check type's accepted field responses over
   the whole field, from stated accepted runs") (review 1 F4). At a certified instance the methods
   are `solve_all`'s.
3. **What a binding is.** Rule 1 offers "every legal binding of visible carriers to the type's
   input ports", so a binding gives each input port one carrier: a function from the signature's
   port positions (a variadic port's positions in their order) to the display's carriers. Rule 2
   calls an act correct "exactly when its binding and response equal an enabled step of a method
   still alive", and wrong when it is "production-correct but on no alive method". Two such
   functions are equal when they agree at every port. Note 15 §7.10 rule 3 gives each production
   "a typed local template with ports, guard and symmetries", and note 38 §5 encodes a tuple
   preserving "port order" under "allowed symmetries"; grade 4's productions declare no symmetry
   (`productions.py`, `procedure/construct.py`: no symmetry field), and no rule says rule 2's
   equality is taken under one (search of `docs/decisions.md`, `docs/principles.md`, note 15, note
   38, note 69 and `tools/translate.py` for "symmetr", "commutat", "same binding", "either order").
   So, as the rules and productions stand, this is note 102's answer's exact-port reading (its
   §10, first clause) and U_bind = 0 (its Theorem 1): a pick of a trace step's distinct carriers
   at two ports of one sort in the other assignment is another binding, even where the production
   gives the same result. By rule 2 it is wrong unless an alive method enables it, and the route
   search reports it; by §7.16 rule 11 such a route is refused or its method is traced and checked.
   The 1,248 same-result reorderings of review 4 F2 are therefore a question for the traces (would a
   careful teacher accept the method?) or for the productions (does one declare a symmetry, §7.10
   rule 3, and does rule 2 then compare under it?), not for the pick law. Item 4 shows the pick law
   is the same under either answer.
4. **The pick law.** A pick law says which port functions are legal at a display and how a gesture
   decodes to one (rule 1: legal "when the template's pick and drop law and the ports' declared
   sorts allow it"). It is a convention published before candidates (§7.18 rule 6), and a candidate
   commit must decode to the step's input occurrences (rule 7(a); the fidelity objective's T1,
   note 38 §1, an input of note 102). A law under which a trace step does not decode makes every
   template of that pick infeasible at its type, and a type with no feasible template is refused,
   a reported obstruction with its lost weight (decision 2026-11-30). Rule 4 needs m, so the count
   must be finite. Measured on the 5,329 `ports`-law trace steps
   ([`100-measurements/pick_orders.py`](100-measurements/pick_orders.py), the display laid out in
   the compiler's order):

   | reading | steps it cannot decode | finite without a limit |
   |---|---|---|
   | (O) ordered, repetition allowed | none | no: the 45 types with a `<sort>*` port (no limit has a source outside the traces, note 102 res. §9.2) |
   | (O′) ordered, distinct carriers | 147 (a carrier at two fixed ports; 4 types) | yes |
   | (H) ordered, repetition at fixed ports, distinct within a `*` port | none (no trace step binds a carrier twice within a `*` port) | yes: a `*` list is no longer than the display's carriers of its sort (note 102 res. §8.2) |
   | (M), (S), (S′) a set or multiset, decoded in display order | 1,142 at fixed ports of one sort (52 types) and 435 within a `*` port (20 types); (S), (S′) also those of the 147 where a set cannot say which carrier repeats (note 102 res. §9.1) | yes |

   A set of two distinct carriers of one sort decodes to one port function only by a rule that
   orders them (note 102 res. §9.1). Display order fails at the steps above; value order fails at
   34 types whose trace steps take such carriers both ways; no set is bound in two orders at one
   display, so only a decoder that reads the traces could decode every step, and rule 1 forbids
   offers that depend on the traces. Under a symmetry quotient (note 102 res. §10, second clause)
   a set still fails wherever the swap is not a symmetry: at 679 of the 1,142 steps (35 types) the
   swapped assignment does not give the step's result, so no verified symmetry identifies the two.
   The mixed readings (an ordered fixed part with a set `*` part, or distinct fixed carriers with
   repetition in a `*` part) fail at the 435 or the 147 steps, or are unbounded.

   So among the readings built from order (kept or not) and repetition (allowed or not, at fixed
   ports and within a `*` port), with no parameter, (H) is the only one that decodes every trace
   step with a finite count, and it does so under either clause of note 102's answer: the
   clauses differ in rule 2's equality, which item 3 leaves to the traces and the productions, not
   in the gesture. Both clauses of note 102's answer are written with (H) at a `*` port. A law outside this family would
   restrict (H) by a further rule; none is published or proposed, and a restriction by type list or
   by a numeric bound would need a source that rule 6 and note 102 res. §9.2 do not supply. Grade
   4's `ports` law is (H).

Items 1 to 3 are the rules' text. Item 4 is derived from them and measured. Note 102 asked for the
objective that ranks pick laws; its answer did not determine one, and its fallback keeps (S)
(decision record in note 102's index row, graded C with A4 amended). Item 4 does not need that
objective: (H) is the only reading here that meets fidelity at every trace step with a finite
count.

## 3. The count

At one context, with B the legal bindings under §2 item 4's law (H) and L the template's language:

- m = |B| · |L| (every binding comes with every response, rule 1; L does not depend on the
  binding for option-drop, number-board or a field);
- a = item 2's count of (binding, response) pairs (§1 counts accepted bindings instead, a lower
  bound on it; review 4 F4);
- rule 8's e = 1 − a/m under the blind law.

The ranking e is note 78 rule 4's where |R_T| ≥ 2 and note 98's switch does not apply: L is
restricted to the responses in R_T, so e = 1 − a_W/(|B|·|W|), with a_W the accepted pairs whose
response is in W. Where |R_T| = 1, the ranking is note 99's question, evaluated on this count
(review 1 F5).

A context whose only legal binding is the trace step's counts as now (rule 4's last sentence).

Grade 4's sorts are disjoint, so |B| is counted by sort without enumerating groups, by dynamic
programming over the signatures as automata on sorts (`tools/bindings.py`, checked against
enumeration at lengths 1 to 4; not yet on the pipeline's path).

## 4. The status quo, from the code (reviews 1 F1, 2 F1)

- **The record** counts responses only, no bindings (`tools/translate.py` `candidates`).
- **The renderer** picks grade 4's operand group as a set: `ItemView.tsx` orders the pick only
  where a law drops among `operands` (Book I's), and grade 4 has none, so the selection toggles and
  a commit is matched by `sameSet`. That is (S): grade 4's items cannot commit the 147 `ports` steps
  that bind one carrier twice today.
- **Book I's** operand group is ordered, (O).

## 5. Where it lands

- `tools/translate.py`: the conventions publish (H) in the law's text; the contexts
  carry the display and the alive methods' enabled steps; `candidates` multiplies m by |B| and
  counts a over the accepted bindings for every `ports` template.
- `tools/certify.py`, `tools/rank.py` (the copy proof is slot-fill's, a `one` law, so unchanged),
  `tools/record.py`: read the counts through `candidates`; certify is rerun.
- `procedure/check.py` reproduces m and a; procedure-p changes it to count bindings the same way.
- `tools/bindings.py` counts (H): no length limit, distinct carriers within a `*` port.
- The item compiler: the renderer's pick follows (H), an ordered group (today it is (S), §4).

Then note 99 §4 step 2: evaluate its options 1 to 3 on that record.
