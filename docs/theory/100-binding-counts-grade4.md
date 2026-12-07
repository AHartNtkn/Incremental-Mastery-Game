# 100. Counting binding alternatives in grade 4's evidence

**Status:** parked on [note 104](104-ordered-pick-objective.md) (2026-11-30). Note 104 is adopted (decision 2026-11-30 "Grade 4's ports pick is ordered, with (H) on unmixed signatures (note 104)"): the pick is ordered (by fidelity), every sort-respecting port function is legal at single-input and bounded ports of an unmixed signature (no two ports of one sort of which one takes a list; no law is stated on a mixed one) (by the adopted menus rule), and `*` lists run (H) as an undecided interim while their size bound is researched. §2 item 4's declaration of (H⁻) is withdrawn; its set-against-ordered measurement stands as evidence. Earlier rounds: research (Claude, grade 4 thread, 2026-11-30); round 9, after reviews 13 and 14 failed round 8 (reviews 11 and 12 round 7, 9 and 10 round 6, 7 and 8 round 5, 5 and 6 round 4, 1 to 4 rounds 1 and 2; note 102's answer was not determined). §2: a binding is a port function up to the productions' declared port symmetries; the pick is ordered, decided by what the set pick would refuse; grade 4 declares the ordered reading (H⁻) as a convention, which takes effect only if the five ordered readings agree on the record (§2 item 4). Governs: note 69 §4 rule 4 at grade 4's translate, certify, rank and record stages; grade 4's `ports` pick law (§7.18 rule 6); note 99 §4 step 1. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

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
length, (O′)'s groups are among those of every ordered reading §2 item 4 leaves ((H₂) to (H_D)) and
theirs among (O)'s, and §3 counts the ordered law at every length it allows and the enabled steps of
every alive method, so the per-context b measured for the "distinct carriers, ordered" row (not
shown; the row counts the contexts where a < b) is a lower bound on §3's where no symmetry is
declared; the other rows count (O) or a quotient of it and bound nothing about those readings. The a is a lower bound too (one trace's enabled steps are a subset of the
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
4. **The pick law.** A pick law says which port functions are legal at a display and how a gesture
   decodes to one. Rule 1 makes a binding legal "when the template's pick and drop law and the
   ports' declared sorts allow it": the law is a condition of its own, beside the sorts, and note 69
   §1 places the legitimacy of an offer set at its being computable "from the public display and
   the instrument conventions alone" (review 7 F1). The law is a convention published before
   candidates (§7.18 rule 6). What bears on it: a candidate commit must decode to the step's input
   occurrences (rule 7(a); the fidelity objective's T1, note 38 §1); a type whose every template
   fails is refused under rule 7(d), a reported obstruction with its lost weight (decision
   2026-11-30), which no text forbids (reviews 10 F1, 11 F2, 12 F2); and rule 4 needs a finite count.
   Measured on the 5,329 `ports`-law trace steps
   ([`100-measurements/pick_orders.py`](100-measurements/pick_orders.py), the display in the
   compiler's order):

   | reading | steps it cannot decode | finite |
   |---|---|---|
   | (O) ordered, repetition allowed | none | no: the 45 types with a `<sort>*` port, unless a limit is published, and none has a source outside the traces (note 102 res. §9.2) |
   | (O′) ordered, distinct carriers | 147 (a carrier at two single-input ports; 4 types) | yes |
   | (M), (S), (S′) a set or multiset, decoded in display order | 1,142 at single-input ports of one sort (52 types; at 679 of them, in 35 types, the swap changes the result, so no symmetry helps) and 435 within a `*` port (20 types); (S), (S′) also those of the 147 where a set cannot say which carrier repeats (note 102 res. §9.1) | yes |
   | (H₂) ordered; a carrier at most twice, at single-input ports; otherwise at most once | none (each of the 147 uses one carrier exactly twice, review 11 F1) | yes |
   | (H⁻) ordered; a carrier at any number of single-input ports; otherwise at most once | none | yes |
   | (H) as (H⁻), and a carrier may also be in a `*` port or repeat within a bounded port | none (125 steps in 14 types bind both a single-input and a `*` port; none uses one carrier in both) | yes: a `*` list is no longer than the display's carriers of its sort (note 102 res. §8.2) |
   | (H*), (H_D) as (H), and a `*` list may repeat a carrier, up to the display's carriers of its sort (H*) or of all sorts (H_D) | none (no step repeats a carrier within a `*` port) | yes |

   A set decodes to a port function only by a rule that orders its carriers (note 102 res. §9.1).
   The decoders measured fail at the steps above (display order), at 34 types whose steps take
   same-sort carriers both ways (value order), and at 1,346 single-input-port steps (58 types) and
   381 `*`-port steps (35 types) in reverse display order (review 10 F2; `pick_orders.py` `rev_fixed`,
   `rev_variadic`). These are the decoders
   tried, not every decoder that does not read the traces; one that read the traces is excluded by
   rule 1.

   **Set or ordered: settled by what the choice costs.** No text forbids a law that refuses types,
   and none ranks the laws (rounds 4 to 7; reviews 5 to 12; note 102's answer). The project lead's statement
   of how an open choice is decided governs here: "Unless you have a clear argument that the choice
   doesn't matter, then the sense in which it does matter should dictate the decision"
   (the project lead's words (file removed 2026-12-07; see git history), 2026-11-24 19:13). Measured
   ([`100-measurements/fallback_s.py`](100-measurements/fallback_s.py)): under (S), decoded in
   display order, 68 types have steps it cannot decode; 58 of them have only `ports` templates, so
   they are refused, and with them 119 families and 142.833 of grade 4's 154.0 in-scope weight
   beyond the 1.917 the record already refuses under every law (123 families, 144.75, counting
   those). (O′) refuses the 4 types of the 147 steps: 47 families and 70.5 of the weight net (50 and
   72.166 gross). Every ordered reading below decodes every step and refuses nothing. The choice
   matters in whether grade 4's sampled problems can be played at all, so it is decided that way:
   **the pick is ordered, with a carrier allowed at several single-input ports.**

   Rule 6 publishes the conventions before candidates, so that a convention is not adapted while
   candidates are evaluated under it. It does not forbid comparing conventions by their
   consequences before one is fixed (note 102 res. §9.3: "This chronological requirement does not
   by itself prohibit comparing prospective conventions at an earlier design stage, fixing one, and
   then evaluating candidates"). The refusals above are such a comparison: they come from whether
   each trace step can be decoded and from which laws the types' declared templates use, and the
   convention is fixed before the record is computed under it. The same rule is applied to the
   ordered readings next (review 14 F3).

   *Withdrawn (2026-11-30): this paragraph's declaration failed round 9 (reviews 15 and 16, F1 to F3). The ordered reading is what [note 104](104-ordered-pick-objective.md) decides (§§3–5, adopted); the text below is kept as the reviewed round.*

   ~~**Which ordered reading: a declared convention.**~~ The ordered readings that decode every step,
   refuse nothing and are finite are (H₂), (H⁻), (H), (H*) and (H_D), with readings between them.
   They differ only in which wrong groups are legal, so in |B| and through it in m and e, never in
   which trace step can be committed. No governing text derives one of them: "least restriction"
   (round 5), "least extension" (round 7) and the evidence ordering (e grows with |B| and the family
   has no largest member) each depend on how the readings are cut or have no optimum (reviews 7, 8,
   11 to 14). The texts do say what such a choice is. §7.18 rule 6 lists the pick among the
   instrument conventions a subject declares and publishes before candidates; note 38 §5 calls its
   own build priorities "declared design conventions"; and CLAUDE.md rule 12 counts "sourced
   conventions" among the chosen inputs that are written, not computed. So grade 4 declares its
   ordered reading as a convention, and declares **(H⁻)**: ordered, a carrier at several
   single-input ports, otherwise each carrier at most once. It is chosen because it is the ordered
   pick the measured steps use, and that is the reason, not a criterion that derives it: (H₂) also
   decodes every step, and nothing here ranks the two. Once the decision is adopted, (H⁻) is the
   default that runs (review 14 F2); until then the record runs as now, counting no bindings (§4).

   The vision rule is applied to this choice too, before the decision takes effect (research-asks.md
   A4): the record is computed under each of the five readings and compared on the selected
   templates, the certified families and the refusals. If they agree on all three, the choice
   changes no decision the record takes, and (H⁻) stands as declared. If any differs, the choice
   matters in that sense, so it is not fixed by declaration: it becomes an open problem built from
   that record (research-asks.md), and (H⁻) does not take effect.

Items 1 and 2 are the rules' text. Item 3 is the rules' text with one owed input, the productions'
port symmetries. Item 4 decides, by the measured cost, that the pick is ordered ~~, and declares (H⁻)
as grade 4's ordered reading, a convention that takes effect only if the five readings agree on
the record~~. *(Withdrawn 2026-11-30: note 104 (adopted) decides the ordered reading in its §§3–5: (H), every
sort-respecting port function at single-input and bounded ports of an unmixed signature (no two ports
of one sort of which one takes a list; no law is stated on a mixed one), and at `*` lists an undecided
interim, (H)'s distinct lists, while their size bound is researched. The readings' names in this
item's table are this note's; note 104 §1 defines the ones it ranks, and its (H) is not stated where
cross reuse could arise.)*

## 3. The count

At one context, with B the legal bindings under ~~§2 item 4's declared reading (H⁻)~~ the published reading (note 104; (H) once its §§3–4 are entered) (and under each ordered reading for its evaluation), taken as classes under the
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

Grade 4's sorts are disjoint, so |B| is counted by sort without enumerating groups, for each word
of sorts a signature parses: Burnside's lemma over the single-input ports' declared permutation
group, the variadic run's ordered selections or, where the run is declared symmetric, its subsets
(`tools/bindings.py`, ~~under (H⁻) or (H); checked against enumeration on 399 random displays, both
readings,~~ under each reading of note 104 §1, checked against an enumeration from those readings'
words (`104-measurements/counter_check.py`), with and without the declared symmetries; not yet on the pipeline's path).

## 4. The status quo, from the code (reviews 1 F1, 2 F1)

- **The record** counts responses only, no bindings (`tools/translate.py` `candidates`).
- **The renderer** picks grade 4's operand group as a set: `ItemView.tsx` orders the pick only
  where a law drops among `operands` (Book I's), and grade 4 has none, so the selection toggles and
  a commit is matched by `sameSet`. That is (S): grade 4's items cannot commit the 147 `ports` steps
  that bind one carrier twice today.
- **Book I's** operand group is ordered, (O).

## 5. Where it lands

- `tools/translate.py`: the conventions publish ~~(H⁻)~~ the reading of note 104 (§6) in the law's text; the contexts
  carry the display and the alive methods' enabled steps; `candidates` multiplies m by |B| and
  counts a over the accepted bindings for every `ports` template.
- `tools/certify.py`, `tools/rank.py` (the copy proof is slot-fill's, a `one` law, so unchanged),
  `tools/record.py`: read the counts through `candidates`; certify is rerun.
- `procedure/check.py` reproduces m and a; procedure-p changes it to count bindings the same way.
- The port grammar gains a symmetry field, and grade 4's productions declare their
  verified port symmetries (§2 item 3); the counter is switched on only after that.
- `tools/bindings.py` counts ~~(H⁻), and the other four readings for §2 item 4's evaluation,~~ each named reading, the published one passed by its caller (note 104), as classes
  under the declared symmetries.
- The item compiler: the renderer's pick is an ordered group (today it is (S), §4).

Then note 99 §4 step 2: evaluate its options 1 to 3 on that record.
