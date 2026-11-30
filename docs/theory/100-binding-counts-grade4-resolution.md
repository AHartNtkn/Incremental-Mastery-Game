# 100. Counting binding alternatives in grade 4's evidence

**Status:** research (Claude, grade 4 thread, 2026-11-30); round 3, after reviews 1 to 4 failed rounds 1 and 2. Waits on note 102, the ask for the objective that ranks pick laws (§2 item 4). Governs: note 69 §4 rule 4 at grade 4's translate, certify, rank and record stages; grade 4's `ports` pick law (§7.18 rule 6); note 99 §4 step 1. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 69 §4 rule 4 says the m and a of G14, the guess rate and e (§7.18 rules
8, 9, 11) count the binding alternatives as well as the responses. Grade 4's evidence counts
responses only (note 99 §2). What is a binding under grade 4's `ports` law, what is the count at one
context, and how large is the change?

## 1. How large it is (bounds, measured at the trace step's arity on one trace)

The figures below are measured on every bank trace step whose selected template's law picks
`ports` (option-drop, number-board and every field), at record c4f4fbd5. The display at a step is
the givens, the earlier steps' results on that trace, and the components of either that some step
of the problem reads (§2 item 1). The binding's length is fixed at the trace step's own number of
inputs, and the accepted bindings are those of the same trace's enabled steps of the type. §§2–3
count every length the law allows and the enabled steps of every alive method, so the b below is a
lower bound on §3's. The a is a lower bound too (one trace's enabled steps are a subset of the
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
3. **What a binding is, and how long a group may be: a pending decision.** The pick law is an
   instrument convention, published under §7.18 rule 6. Its recorded text, "one visible carrier per
   input port ... picked as one group", does not say whether the group carries order, whether it may
   hold a carrier twice, or how long it may be. Round 2 argued that rule 7(a) admits only an ordered
   group and that a limit of 12 could be published. Reviews 3 and 4 refuted both: rule 7 tests a
   candidate commit, so a reading that fails 7(a) at a type makes that template infeasible there, not
   the convention inadmissible (70 of the 176 types have no two ports of one sort, and every reading
   decodes there as (O) does); and a limit read off the traces' input lists is what rule 1 excludes
   ("No offer depends on the traces"). The options, with what is measured of each:
   - **(O)** ordered, a carrier allowed more than once (Book I's published law, its TRANSLATE.md §1).
     Unbounded at the 45 `*` types unless a limit is published, and no limit has a source outside
     the traces. At 1,248 of 2,637 `ports` steps (36 types, `add.fact` 258, `mul.fact` 236, ...) the
     same carriers in another order give the same result, and rule 2 makes that pick a wrong act
     (review 4 F2).
   - **(O′)** ordered, distinct carriers. Finite. Cannot commit the 147 repeated-input steps, so rule
     7(d) refuses `add.fact`, `frac.decide_same`, `frac.cmp_like` and `frac.via_numerators`.
   - **(H)** ordered, a carrier allowed more than once at fixed ports and distinct within a `*` port
     (review 3 F3). Finite, commits every trace step (the 147 are all at fixed ports), needs no limit.
     Shares (O)'s swapped-order consequence.
   - **(M)**, **(S)**, **(S′)** unordered: a group of two carriers of one sort at two ports of that
     sort decodes to two assignments, so 7(a) makes their templates infeasible at those types; (S)
     also refuses the four types above. They accept the swapped order.
   The status quo is (S), what the renderer does today (§4).
4. **No sourced objective ranks these options.** A search of `docs/decisions.md`,
   `docs/principles.md`, note 38's resolution and note 69 for "pick", "operand group", "gesture",
   "instrument" and "binding" finds the conventions' place in the order of work (rule 6, published
   before candidates) and Book I's choice, but no criterion by which one pick law is preferred to
   another. By research-asks.md A2's exit, that objective is itself the pending decision, and an ask
   is constructed for it from A1: [note 102](102-open-problem-pick-law-objective.md).

Items 1 and 2 are the rules' text. Items 3 and 4 wait on that ask.

## 3. The count

At one context, with B the legal bindings under item 3's option and L the template's language:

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

- `tools/translate.py`: the conventions publish item 3's option in the law's text; the contexts
  carry the display and the alive methods' enabled steps; `candidates` multiplies m by |B| and
  counts a over the accepted bindings for every `ports` template.
- `tools/certify.py`, `tools/rank.py` (the copy proof is slot-fill's, a `one` law, so unchanged),
  `tools/record.py`: read the counts through `candidates`; certify is rerun.
- `procedure/check.py` reproduces m and a; procedure-p changes it to count bindings the same way.
- The item compiler: the renderer's pick follows item 3's option.

Then note 99 §4 step 2: evaluate its options 1 to 3 on that record.
