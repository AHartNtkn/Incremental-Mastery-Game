# 100. Counting binding alternatives in grade 4's evidence

**Status:** research (Claude, grade 4 thread, 2026-11-30); round 7, after reviews 9 and 10 failed round 6 (reviews 7 and 8 round 5, 5 and 6 round 4, 1 to 4 rounds 1 and 2; note 102's answer was not determined). §2: a binding is a port function up to the productions' declared port symmetries; grade 4's `ports` law is (H⁻), the pick note 38 §3's rule for growing the vocabulary gives on the measured steps (§2 item 4).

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
length, (O′)'s groups are among those of every law §2 item 4 leaves ((H), (H⁻), (H*), (H_D)), and
theirs among (O)'s, and §3 counts the chosen law at every length it allows and the enabled steps of
every alive method, so the per-context b measured for the "distinct carriers, ordered" row (not
shown; the row counts the contexts where a < b) is a lower bound on §3's where no symmetry is
declared; the other rows count (O) or a quotient of it and bound nothing about those laws. The a is a lower bound too (one trace's enabled steps are a subset of the
alive methods'), so the "a < b" rows bound nothing in either direction; they show the order of the
change, not its size (review 3 F2).

| | contexts |
|---|---|
| contexts of the 176 types with a `ports` law | 5,329 |
| a < b, a carrier allowed in several ports (ordered, or as multisets) | 4,945 |
| a < b, distinct carriers, ordered | 4,948 |
| a < b, distinct carriers, as sets | 4,736 |
| too many assignments to enumerate (more than 400,000) | 98 to 105 |

13 types have a = b at every bank context under these bounds, with bindings counted as multisets. They include `ang.full_turn`,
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
   functions are equal when they agree at every port, up to the production's declared port
   symmetries: note 15 §7.10 rule 3 gives each production "a typed local template with ports, guard
   and symmetries", and note 38 §3, enumerating "carrier bindings to typed input ports", says "Use
   the declared port symmetries only". Grade 4's port grammar has no symmetry field
   (`productions.py`, `procedure/construct.py` `parse_token`), so that input is owed; it is not the
   identity group (reviews 5 F2, 6 F2; the grammar's field is procedure-p's, and review 5 handed it
   on). A declared symmetry must be verified: it maps the production's legal inputs onto legal
   inputs with the same response (note 102 res. §7). At 679 of the 1,142 fixed-port steps whose
   same-sort carriers lie against display order (35 types) the swapped assignment does not give
   the step's result, so no symmetry swaps those ports; at the other 463 the swap keeps the result
   at that instance, which a declaration would have to verify over the production's domain. Where
   no symmetry is declared, a pick of a trace step's distinct carriers at two ports of one sort in
   the other assignment is another binding (note 102 res. §10, first clause; U_bind = 0, its
   Theorem 1); where a swap is declared, it is the same binding (its second clause; U_bind = 1,
   Theorem 3). Another binding is wrong by rule 2 unless an alive method enables it, and the route
   search reports it; by §7.16 rule 11 such a route is refused or its method is traced and checked.
   So whether the 1,248 same-result reorderings of review 4 F2 are correct acts is settled by the
   productions' declarations and the traces, not by the pick law, and item 4 finds the same pick
   law under either.
4. **The pick law: what is excluded, and what is left to decide.** A pick law says which port
   functions are legal at a display and how a gesture decodes to one. Rule 1 makes a binding legal
   "when the template's pick and drop law and the ports' declared sorts allow it": the law is a
   condition of its own, beside the sorts, and note 69 §1 places the legitimacy of an offer set at
   its being computable "from the public display and the instrument conventions alone" (review 7
   F1). The law is a convention published before candidates (§7.18 rule 6). Two requirements bear
   on it: a candidate commit must decode to the step's input occurrences (rule 7(a); the fidelity
   objective's T1, note 38 §1), and a type whose every template fails is refused, a reported
   obstruction with its lost weight (decision 2026-11-30); and rule 4 needs a finite count. Measured
   on the 5,329 `ports`-law trace steps
   ([`100-measurements/pick_orders.py`](100-measurements/pick_orders.py), the display in the
   compiler's order):

   | reading | steps it cannot decode | finite |
   |---|---|---|
   | (O) ordered, repetition allowed | none | no: the 45 types with a `<sort>*` port, unless a limit is published, and none has a source outside the traces (note 102 res. §9.2) |
   | (O′) ordered, distinct carriers | 147 (a carrier at two fixed ports; 4 types) | yes |
   | (M), (S), (S′) a set or multiset, decoded in display order | 1,142 at fixed ports of one sort (52 types; at 679 of them, in 35 types, the swap changes the result, so no symmetry helps) and 435 within a `*` port (20 types); (S), (S′) also those of the 147 where a set cannot say which carrier repeats (note 102 res. §9.1) | yes |
   | (H) ordered; a carrier at several ports, and several times within a bounded port, at most once within a `*` port | none | yes: a `*` list is no longer than the display's carriers of its sort (note 102 res. §8.2) |
   | (H⁻) ordered; one carrier may fill several single-input ports; otherwise each carrier at most once | none (125 steps in 14 types bind both kinds of port; none uses one carrier in both) | yes |
   | (H*) as (H), but a `*` list may repeat a carrier, up to as many entries as the display has carriers of its sort | none (no trace step repeats a carrier within a `*` port) | yes |
   | (H_D) as (H*), with the length bounded by the whole display's carriers | none | yes |

   A set of two distinct carriers of one sort decodes to one port function only by a rule that
   orders them (note 102 res. §9.1). Display order fails at the steps above, value order at 34 types
   whose trace steps take such carriers both ways, and no set is bound in two orders at one display,
   so only a decoder that reads the traces could decode every step, which rule 1 forbids. The mixed
   readings (an ordered fixed part with a set `*` part, or distinct fixed carriers with repetition
   in a `*` part) fail at the 435 or the 147 steps, or are unbounded. (O) is excluded by rule 4. The others leave
   trace steps undecoded, so under rule 7(d) their types' `ports` templates fail and the types are
   refused, a reported obstruction with its lost weight, which no text forbids (review 10 F1). What
   the texts say to do at such a step is next.

   **How the vocabulary grows (note 38 §3).** Note 38 §3 fixes the instrument vocabulary before
   candidates and says how it grows: "The least expressive vocabulary can consist of individual
   value tokens, neutral slots and fields. A domain requiring richer objects then returns a missing
   realization. Extend a vocabulary by an explicit, reusable carrier or gesture law and re-certify
   it." A trace step the pick cannot decode is a missing realization, and the remedy the text names
   is an explicit extension of the gesture law, not a refusal; note 38 §5 puts feasibility first
   ("Feasibility comes first. Enforce the source coverage and fidelity", ahead of evidence). The
   extension is what the missing realizations require. So the law starts from the least expressive
   pick, a set of carriers, one per port ((S′)), and takes each extension only where measured steps
   require it:

   | extension of the pick | required by | taken |
   |---|---|---|
   | order: the pick's sequence fills the ports in turn | 1,142 fixed-port and 435 `*`-port steps that no tried decoder of a set realizes (display order, value order; reverse display order, review 10 F2) | yes |
   | one carrier at several single-input ports | the 147 steps (4 types) | yes |
   | one carrier at a single-input port and in a `*` port | no step (0 of the 125 steps, 14 types, that bind both) | no |
   | one carrier twice within a `*` port, up to a bound by the display | no step | no |
   | one carrier twice within a bounded port | no step (`cnt.decide_keep`'s `word{1,2}`, the one bounded token) | no |

   The law this gives is **(H⁻)**: ordered; one carrier may fill several single-input ports;
   otherwise each carrier is used at most once in the group. It decodes every trace step, it is
   finite with no parameter (outside the single-input ports a group holds each display carrier at
   most once), and each of (H), (H*) and (H_D) adds an extension no step requires. Each row is
   decided by the steps alone, so the order in which the extensions are considered does not
   matter. Round 6's pending decision is settled here; it does not need note 102's objective, and
   the status quo (S) is the unextended vocabulary whose missing realizations note 38 §3 says to
   repair by extension. One limit: the order row rests on the decoders tried; a trace-independent
   decoder of a set that realized all 1,577 steps would make order an extension no step requires,
   and none is known (review 10 F2).

Items 1 and 2 are the rules' text. Item 3 is the rules' text with one owed input, the productions'
port symmetries. Item 4 is note 38 §3's rule for growing the vocabulary, applied to the measured steps:
grade 4's `ports` law is (H⁻).

## 3. The count

At one context, with B the legal bindings under §2 item 4's law (H⁻), taken as classes under the
production's declared port symmetries (§2 item 3; note 102 res. §8.4), and L the template's language:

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

Grade 4's sorts are disjoint, so |B| is counted by sort without enumerating groups: for each word
of sorts a signature parses, the fixed ports' carriers times the ordered selections for the
variadic run (`tools/bindings.py`, checked against enumeration on 300 random displays; not yet on
the pipeline's path). It counts port functions, so it gives |B| as it stands only where no
symmetry is declared; it counts classes once the declarations exist (§5).

## 4. The status quo, from the code (reviews 1 F1, 2 F1)

- **The record** counts responses only, no bindings (`tools/translate.py` `candidates`).
- **The renderer** picks grade 4's operand group as a set: `ItemView.tsx` orders the pick only
  where a law drops among `operands` (Book I's), and grade 4 has none, so the selection toggles and
  a commit is matched by `sameSet`. That is (S): grade 4's items cannot commit the 147 `ports` steps
  that bind one carrier twice today.
- **Book I's** operand group is ordered, (O).

## 5. Where it lands

- `tools/translate.py`: the conventions publish (H⁻) in the law's text; the contexts
  carry the display and the alive methods' enabled steps; `candidates` multiplies m by |B| and
  counts a over the accepted bindings for every `ports` template.
- `tools/certify.py`, `tools/rank.py` (the copy proof is slot-fill's, a `one` law, so unchanged),
  `tools/record.py`: read the counts through `candidates`; certify is rerun.
- `procedure/check.py` reproduces m and a; procedure-p changes it to count bindings the same way.
- The port grammar gains a symmetry field (procedure-p), and grade 4's productions declare their
  verified port symmetries (§2 item 3); the counter is switched on only after that.
- `tools/bindings.py` counts (H⁻) (it counts (H) today), as classes
  under the declared symmetries.
- The item compiler: the renderer's pick follows (H⁻), an ordered group (today it is (S), §4).

Then note 99 §4 step 2: evaluate its options 1 to 3 on that record.
