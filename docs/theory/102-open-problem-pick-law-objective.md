# 102. Open problem: Whether a same-result reordering of a pick is the step's own act

**Status:** open. Sent on commit. Procedure only (decision 2026-11-24): no subject content, no learner data. Constructed by [`research-asks.md`](../research-asks.md) A1–A7 with `procedure/ask.py`.

## Decision record

**Decided:** The criterion by which a subject's translate stage chooses the pick law of a template that binds a step's input ports (§7.18 rule 6's published convention): what the law must make the item accept as a correct act, what it must keep finite, and how two admissible laws are ranked. It then fixes grade 4's `ports` law among the options of note 100 §2 item 3.

**Lands in:** `content/grade4/procedure/tools/translate.py`; `docs/theory/100-binding-counts-grade4-resolution.md §2`; `docs/theory/15-skill-structure-formulation.md §7.18`

**Options:**

- Trace-commit fidelity first: the law must let every stored trace step be committed and keep every count finite without a limit read off the traces; among those, the law with the fewest acts (so H in grade 4)
- Acceptance fidelity first: an act is correct exactly when a careful teacher would accept it, so a pick of the same carriers in another order is correct where the production gives the same result (a multiset at those types' fixed ports, ordered with repetition at other fixed ports, distinct carriers within a '*' port as in H)
- One law across subjects: grade 4 publishes Book I's law (O, ordered with repetition) and a sourced limit on the group's length
- Evidence first: among the laws that commit every trace step, the one that gives the largest least ranking e (rule 11) for the build
- No criterion: the renderer's set pick (S) stays, matched by sameSet in ItemView.tsx, and rule 7(d) refuses the four types whose trace steps bind one carrier twice (status quo)

## Inputs

| Input | Kind | Value | Source |
|---|---|---|---|
| fidelity | objective | A hands-on task preserves the step: the player's act decodes to the step's input occurrences, the table of alternatives implements exactly the registered production at its key in both directions, and wrong acts set the product they express (tests T1 and T3) | docs/theory/38-hands-on-task-resolution.md §1 |
| evidence | objective | Drag or entry is decided by evidence: e_h = 1 - s_h - g_h > 0 at every required context under the declared laws; rule 11 ranks builds by their least e | docs/theory/15-skill-structure-formulation.md §7.18 |
| offers | constraint | Offers are computed from the display: every legal binding of visible carriers to the type's ports, with every response; no offer depends on the traces or on which method is alive (rule 1) | docs/theory/69-compiled-offers-and-wrong-acts-resolution.md §4 |
| verdict | constraint | An act is correct exactly when its binding and response equal an enabled step of a method still alive; a production-correct act on no alive method is wrong (rule 2) | docs/theory/69-compiled-offers-and-wrong-acts-resolution.md §4 |
| counts | constraint | m, a, the guess rate and e count the binding alternatives as well as the responses (rule 4) | docs/theory/69-compiled-offers-and-wrong-acts-resolution.md §4 |
| conventions | constraint | Instrument conventions (pick, drops, any limits) are published before candidates, shared across families, and hold no list of types (rule 6); a candidate commit passes 7(a)-(d), and a type with no passing template is refused (7(d)) | docs/theory/15-skill-structure-formulation.md §7.18 |
| player-commits | constraint | The interface never performs a step that is a skill; the player commits every step | 2026-11-24: Interfaces never perform a step that is a skill |
| refusal-reported | constraint | A family refused under rule 7(d) is a reported obstruction, with its lost weight | 2026-11-30. A family refused under rule 7(d) is a reported obstruction |
| check-accepts | constraint | A check type's accepted responses are counted from its stated accepted runs | 2026-11-30. Grade 4 counts a check type's accepted field responses over the whole field, from stated accepted runs |
| renderer | model | Grade 4's pick today: a set of carriers, toggled, matched by sameSet; Book I's: ordered, a carrier may be appended more than once | interfaces/src/render/ItemView.tsx |
| book1-law | parameter | Book I's published operand group: ordered, repetition allowed, every ordered tuple of visible carriers of the ports' sorts is a legal binding | content/euclid-book1/TRANSLATE.md |
| ports | parameter | Grade 4's port signatures and disjoint sorts; 45 of the 176 ports-law types have an unbounded <sort>* token | content/grade4/procedure/productions.py |
| bank | operating point | Grade 4's stored traces: 5,329 ports-law trace steps; 147 bind one carrier to two fixed ports (add.fact, frac.decide_same, frac.cmp_like, frac.via_numerators); at 1,248 of 2,637 enumerated ports steps another order of the same carriers gives the same result | content/grade4/procedure/bank |

Constraint search: components `content/grade4/procedure/tools/translate.py CONVENTIONS laws`, `interfaces/src/render/ItemView.tsx`, `note 15 §7.18 rules 6-8`, `note 69 §4`; terms “pick”, “operand group”, “gesture”, “instrument”, “binding”, “convention”, “careful teacher”, “order”.

## Domain

**Start states:** A compiled grade 4 item at its initial layout: the givens on their carriers, nothing committed. The states are those reachable by the player's acts under note 69 §4 rules 1-3 (offers from the display, verdict from the alive methods, wrong acts set their product), with the renderer's pick as the law under decision.

| Instance | What it is | Source | |
|---|---|---|---|
| mul.fact, two ports of one sort, commutative | GEN-area_perimeter-gate step s2: mul.fact on two number carriers; the other order of the same carriers gives the same result | content/grade4/procedure/bank | simplest |
| div.fact, two ports of one sort, not commutative | MCAS-2024-12b step s3: div.fact on [step:s1#0, step:s1#1], result 7; the other order is a different division | content/grade4/procedure/bank |  |
| frac.decide_same, one carrier at two ports | NYSTP-2025-44 step s1: frac.decide_same on [given:d, given:d] | content/grade4/procedure/bank |  |
| pv.compose, a variadic port | a pv.compose step: number* port, digits composed into a numeral, with every number carrier on the display a legal operand | content/grade4/procedure/productions.py |  |
| grade 4's bank | every ports-law trace step of the 296 bank problems under the record at c4f4fbd5 | content/grade4/procedure/bank | operating point |

Every quantifier below ranges over the states reachable from the start states in these instances.

## What Claude derived

| Option | Value or bounds | Finite |
|---|---|---|
| Trace-commit fidelity first: the law must let every stored trace step be committed and keep every count finite without a limit read off the traces; among those, the law with the fewest acts (so H in grade 4) | H. Commits all 5,329 bank steps, the 147 repeated-input ones included; every count finite with no limit. At mul.fact (simplest) the swapped pick is a production-correct act on no alive method: wrong under rule 2 and an untraced method for the route search, at 1,248 of 2,637 enumerated steps. | yes |
| Acceptance fidelity first: an act is correct exactly when a careful teacher would accept it, so a pick of the same carriers in another order is correct where the production gives the same result (a multiset at those types' fixed ports, ordered with repetition at other fixed ports, distinct carriers within a '*' port as in H) | Commits all 5,329 steps; the swapped mul.fact pick is the same binding, so correct; div.fact stays ordered and decodes (7(a)); a '*' port takes distinct carriers, so every count is finite with no limit. | yes |
| One law across subjects: grade 4 publishes Book I's law (O, ordered with repetition) and a sourced limit on the group's length | O with a published limit. No limit has a source outside the traces (reviews 3 F1, 4 F3), and rule 1 excludes one read off them, so at the 45 '*' types m is infinite. | no |
| Evidence first: among the laws that commit every trace step, the one that gives the largest least ranking e (rule 11) for the build | Ranks pick laws by the build's least e. Rule 6 publishes the conventions before candidates and their evidence, so a law chosen by the evidence it produces reverses the order of work; it is not an admissible criterion. | yes |
| No criterion: the renderer's set pick (S) stays, matched by sameSet in ItemView.tsx, and rule 7(d) refuses the four types whose trace steps bind one carrier twice | S. Refuses add.fact, frac.decide_same, frac.cmp_like and frac.via_numerators by rule 7(d) (147 trace steps), which option 2 commits with the same verdict on every other act; dominated. | yes |

**Free guarantee:** Every admissible option implements the registered production on the act it accepts, computes offers from the display (rule 1) and keeps the counts finite at fixed ports.

Options 3 and 4 are excluded: 3 has no finite count at the 45 '*' types without a limit sourced outside the traces, and 4 chooses a convention by the evidence it produces, against rule 6's order (conventions before candidates). The status quo (S) is dominated by option 2: both accept the same acts wherever S commits, and option 2 also commits the 147 repeated-input steps S refuses. Options 1 and 2 differ on one act class only: a pick of the trace step's carriers in another order where the production gives the same result. Under option 1 it is a production-correct act on no alive method, so rule 2 marks it wrong and the route search reports an untraced method (§7.16 rule 11); under option 2 it is the step's own binding. The objective's T1 test ('the table of the player's alternatives implements exactly the registered production at its key, both directions') can be read either way: the production's key is ordered (PORTS), but the production accepts both orders. Nothing in note 38, note 69 or note 15 says whether a same-result reordering is the same step or another method.

Left unseparated: Trace-commit fidelity first: the law must let every stored trace step be committed and keep every count finite without a limit read off the traces; among those, the law with the fewest acts (so H in grade 4) against Acceptance fidelity first: an act is correct exactly when a careful teacher would accept it, so a pick of the same carriers in another order is correct where the production gives the same result (a multiset at those types' fixed ports, ordered with repetition at other fixed ports, distinct carriers within a '*' port as in H).

## Unknowns and cuts

| Unknown | Compares | Definition | Cut | Derivation of the cut |
|---|---|---|---|---|
| U1 | Trace-commit fidelity first: the law must let every stored trace step be committed and keep every count finite without a limit read off the traces; among those, the law with the fewest acts (so H in grade 4) against Acceptance fidelity first: an act is correct exactly when a careful teacher would accept it, so a pick of the same carriers in another order is correct where the production gives the same result (a multiset at those types' fixed ports, ordered with repetition at other fixed ports, distinct carriers within a '*' port as in H) | Under the fidelity objective's test T1 (the table of the player's alternatives implements exactly the registered production at its key, both directions), applied at A3's mul.fact instance: is a pick of the trace step's own carriers in another order, where the production gives the same result, the step's own act (1) or a different act that the item must treat as another method (0)? | 0.5 | The unknown is an indicator. At 1 the reordered pick is the step's own act, so a law that marks it wrong (option 1) fails T1's 'both directions' and option 2 is selected; at 0 it is another act, so accepting it as the step (option 2) implements a production the trace does not register at that binding, and option 1 is selected. Any value between the two indicator values separates them; 0.5 is the midpoint. (from input fidelity) |

## Outcomes

| Unknown | Answer | Action |
|---|---|---|
| U1 | the reordered pick is a different act (another method), so the law keeps order everywhere | Trace-commit fidelity first: the law must let every stored trace step be committed and keep every count finite without a limit read off the traces; among those, the law with the fewest acts (so H in grade 4) |
| U1 | the reordered pick is the step's own act, so the law is unordered where the production's result does not depend on the order | Acceptance fidelity first: an act is correct exactly when a careful teacher would accept it, so a pick of the same carriers in another order is correct where the production gives the same result (a multiset at those types' fixed ports, ordered with repetition at other fixed ports, distinct carriers within a '*' port as in H) |
| U1 | not determined (a bound that straddles the cut, or a partial answer) | No criterion: the renderer's set pick (S) stays, matched by sameSet in ItemView.tsx, and rule 7(d) refuses the four types whose trace steps bind one carrier twice (no-decision) |

## Questions

**Q1.** (U1) Determine Under the fidelity objective's test T1 (the table of the player's alternatives implements exactly the registered production at its key, both directions), applied at A3's mul.fact instance: is a pick of the trace step's own carriers in another order, where the production gives the same result, the step's own act (1) or a different act that the item must treat as another method (0)?, on the domain above (instances mul.fact, two ports of one sort, commutative, div.fact, two ports of one sort, not commutative, frac.decide_same, one carrier at two ports, pv.compose, a variadic port, grade 4's bank; states reachable from the start states), with the inputs of the input table (fidelity, evidence, offers, verdict, counts, conventions, player-commits, refusal-reported, check-accepts, renderer, book1-law, ports, bank). The cut is 0.5. Answer with a proof of which side of the cut it lies on. A partial answer is welcome and lands in the not-determined row. Fallbacks: the same on mul.fact, two ports of one sort, commutative, which decides the 'above' row.
