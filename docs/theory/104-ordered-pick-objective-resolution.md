# 104. What ranks the readings of an ordered pick

**Status:** adopted rule (Claude, 2026-11-30; decision 2026-11-30 "Grade 4's ports pick is ordered, with (H) on unmixed signatures (note 104)"), after round 9 passed reviews [17](../reviews/theory/104-ordered-pick-objective-review-17.md) and [18](../reviews/theory/104-ordered-pick-objective-review-18.md).

**Earlier rounds and their reviews.**

| Round | Failed by | How this round was made |
|---|---|---|
| 1 | reviews 1 and 2 | — |
| 2 | reviews 3 and 4 | — |
| 3 | reviews [5](../reviews/theory/104-ordered-pick-objective-review-5.md) and [6](../reviews/theory/104-ordered-pick-objective-review-6.md) | — |
| 4 | reviews [7](../reviews/theory/104-ordered-pick-objective-review-7.md) and [8](../reviews/theory/104-ordered-pick-objective-review-8.md) | Rederived from the steps (note 103 R2's "rederiving the affected step"). Round 3 was patched |
| 5 | reviews [9](../reviews/theory/104-ordered-pick-objective-review-9.md) and [10](../reviews/theory/104-ordered-pick-objective-review-10.md) | Patched: the texts reviews 7 and 8 name. Round 4 was rederived |
| 6 | reviews [11](../reviews/theory/104-ordered-pick-objective-review-11.md) and [12](../reviews/theory/104-ordered-pick-objective-review-12.md) | Rederived (note 103 R2): the step that settles the cross-reuse clause. Round 5 was patched |
| 7 | reviews [13](../reviews/theory/104-ordered-pick-objective-review-13.md) and [14](../reviews/theory/104-ordered-pick-objective-review-14.md) (editorial only) | Patched: the texts reviews 11 and 12 name. Round 6 was rederived |
| 8 | reviews [15](../reviews/theory/104-ordered-pick-objective-review-15.md) and [16](../reviews/theory/104-ordered-pick-objective-review-16.md) (editorial only) | Rederived (note 103 R2): the step that says what a mixed signature does to a type's candidates, and the clause's A1 record. Round 7 was patched |
| 9 | passed: reviews 17 and 18 | Patched: the texts reviews 15 and 16 name. Round 8 was rederived |

**Each part is built by [`research-asks.md`](../research-asks.md) A1–A4 with `procedure/ask.py`.** The drafts are committed in `docs/ask-drafts/`.

| Part | Draft | Where the construction stops | Result |
|---|---|---|---|
| Set or ordered (§3) | `pick-set-or-ordered` | A4's second exit | ordered |
| Single-input and bounded ports (§4) | `pick-fixed-ports` | A4's second exit | (H): every sort-respecting port function is legal on an unmixed signature (every grade 4 signature) |
| `*` lists (§5) | `pick-star-ports` | A4's first exit: the objective has a supremum no option attains | none |
| The size bound (§5) | `pick-star-size-bound` | A2's exit: its value has no source | research |
| Mixed signatures (§1) | `pick-mixed-signatures` | A1's exit: no grade 4 build needs it | no law stated; a type whose production has a mixed signature has no eligible `ports` candidate |

Round 1's single draft is `pick-reading`.

**Adopted** (decision 2026-11-30 "Grade 4's ports pick is ordered, with (H) on unmixed signatures (note 104)"). The decisions of §§3–4 are in force. The published law is (H) of §1, and its `*` clause is an undecided interim with a stated cost (§5). Until the translate stage carries out §6's fix, (S) still runs, and §6 says what that costs. Note 100 is parked on this note.

Governs: grade 4's `ports` pick law (§7.18 rule 6, note 69 §4 rule 1): set or ordered, the legal port functions at single-input and bounded ports, and, pending §5, a `*` port's lists. It also parks note 100 §2 item 4.

**The question.** Grade 4's `ports` pick law must be published before candidates (note 15 §7.18 rule 6). Note 100 §2 item 4 measured that an ordered pick decodes every stored step and a set pick does not. It declared one ordered reading, (H⁻), but its round 9 reviews failed that declaration (reviews 15 and 16 of note 100).

So: which pick should grade 4 publish, and what decides it?

## 1. The options

A binding is a port function from a type's input ports to the display's visible carriers, compared up to the production's declared port symmetries (note 100 §2 item 3). The readings differ in which port functions they make legal. n_s is the number of the display's carriers of the port's sort. A signature is **mixed** if it has two ports of one sort of which at least one takes a list (a bounded or `*` port), and **unmixed** otherwise. Every ordered reading below is stated on unmixed signatures only, and no grade 4 signature is mixed (0 of the 233 signatures of its productions; `counter_check.json`); the closing paragraph of this section derives why no reading is stated on a mixed one.

| Reading | At single-input and bounded ports | At a `*` port |
|---|---|---|
| (S) | a set of carriers, matched by `sameSet` (what the renderer runs now) | the same set |
| (H₂¹) | at most one carrier at two single-input ports; every other carrier at one at most; within a bounded port, each carrier once | distinct carriers, length ≤ n_s |
| (H₂) | each carrier at most twice at single-input ports; within a bounded port, each carrier once | as (H₂¹) |
| (H₃) | each carrier at most three times at single-input ports; within a bounded port, each carrier once | as (H₂¹) |
| (H⁻) | each carrier any number of times at single-input ports; within a bounded port, each carrier once | as (H₂¹) |
| **(H)** | every sort-respecting port function (so a carrier may repeat within a bounded port) | as (H₂¹) |
| (H*_r) | as (H) | each carrier at most r times, length ≤ n_s (r = 2 to 76) |
| (H*) | as (H) | carriers may repeat, length ≤ n_s |
| (H_D) | as (H) | carriers may repeat, length ≤ the display's carriers of every sort |
| (O_L) | as (H) | carriers may repeat, length ≤ L, for each L beyond (H_D)'s |

Some limits of the family on grade 4:
- The largest count of same-sort single-input ports in a `ports` type is 4 (`card.put` has a signature with 5, and its type's template binds one carrier, not ports), so the only caps at those ports are 2, 3 and none.
- The only bounded multi-input port is `cnt.decide_keep`'s `word{1,2}`.
- The largest display count of a `*` port's sort is 77, so r runs from 2 to 76.

Each measured reading, (H₂¹) to (H⁻), (H), (H*) and (H_D), is one entry of `tools/bindings.py`'s `LAWS` (named `H2-1`, `H2`, `H3`, `H-`, `H`, `H*`, `H_D`), which `bindings.count` counts, and every measured figure here and in §§2–5 is taken from those entries alone. (H*_r) and (O_L) are placed by the nesting, not measured. `104-measurements/counter_check.py` checks the counter against an enumeration that writes each reading as a predicate from the words above and does not read `LAWS` or the counter's symmetry closure, with and without the declared symmetries: 10,906 comparisons over the 176 `ports` types' signatures and every `*` port at three carriers of its sort, no disagreement (`counter_check.json`). So it checks both that each `LAWS` entry is its reading's words and that the counting is right.

The ordered readings are nested: each contains the one above it. So |B| never shrinks down the table at any context. Measured at the 5,329 bank contexts (`104-measurements/per_option.py`, `per_option.json`), each pair has the narrower reading below the wider one at the contexts below, and above it at none:

| Pair | Types | Contexts |
|---|---|---|
| (H₂¹)/(H₂) | 8 | 141 |
| (H₂)/(H₃) | 17 | 217 |
| (H₃)/(H⁻) | 8 | 141 |
| (H⁻)/(H) | 1 | 4 |
| (H)/(H*) | 44 | 1,040 |
| (H*)/(H_D) | 44 | 1,033 |

Against (H): (H₂¹) and (H₂) are below at 18 types and 221 contexts, (H₃) at 9 and 145.

**A clause grade 4 cannot use: no reading is stated on a mixed signature.** On a mixed signature a reading could let one carrier sit at two ports of one sort where one takes a list (the cross-reuse clause), or forbid it.

**Record (A1)** (draft `pick-mixed-signatures`, A1 only). Decided: whether, on a mixed signature, one carrier may be bound at both such ports. Options: no law on a mixed signature, so a type whose production has one has no eligible `ports` candidate; include the clause; exclude it. Status quo: no law, which is what runs on a mixed signature once §§3–4 are entered (until then (S) runs on every signature, and §3 separates it). It lands in `TRANSLATE.md` §1, `translate.py`, `bindings.py`, `ItemView.tsx` and this note.

**A1's exit.** A pending decision is "a rule that a build needs and nothing supplies". No grade 4 build needs this one: no grade 4 signature is mixed (`counter_check.json`: 0 of 233), and a binding is sort-respecting, so the clause adds and removes no legal binding at any display of any family (reviews 3 F1, 4 F2). With no pending decision there is no ask, and nothing here decides the clause.

So neither the clause nor its exclusion is published. Every reading here, (H) included, is stated on unmixed signatures only. On a mixed signature the law is not stated: `bindings.count` refuses it under every reading (three made-up signatures in `counter_check.json`: a single-input port with a `*` port, with a bounded port, and a `*` port with a bounded port, each pair of one sort), and the record makes every `ports` candidate of a type whose production has a mixed signature ineligible (§6 step 5). If a production with a mixed signature is added, the decision becomes pending and is built from this record.

## 2. Inputs (A2)

The three drafts that reach A4 (`pick-set-or-ordered`, `pick-fixed-ports`, `pick-star-ports`) hold these rows. `pick-star-size-bound` was rebuilt under note 105's amended A1 and A2 (2026-11-30, after this note's adoption): its A1 names its row of CLAUDE.md's table and its component, and its A2 table, stored at the exit (note 105 R7), quotes its own rows from their sources, disposes of every governing unit, and holds the unsourced row `size-bound` (§5).

| Input | Kind | Value | Source |
|---|---|---|---|
| fidelity | objective | Rule 7(a): the picked carriers decode to the step's input occurrences. Rule 7(b): "the table of the player's alternatives implements exactly the registered production at its key, both directions". Note 38 §1: the wiring, "including repeated uses of a value, must survive decoding"; "check the port equations on all legal bindings" | note 15 §7.18; note 38 §1 |
| menus | objective | The adopted build rule: "**Menus:** keep one option per required detector (or both ends of each required confusable pair), then pick among feasible menus by information minus search price." Note 25 C3(c): for a competent responder always correct against a blind one uniform on m options, the information "strictly increases" with m for m ≥ 2. C3(a): with an infinite grammar the objective "may have only a supremum without a size or price constraint" | decision 2026-11-24 "Rules for composed skill tests (theory/25)"; note 25 C3 |
| price | model | The search price as the project's code and adopted rules model it. **The durations box** (`procedure/durations.py`), which note 80 §3.1 prices by: "`extra_options`: at a decision, its number of options minus one". Note 78 §3 calls it the box's only search term. A decision's options are its declared responses (`compile.ts`: "decisions are commits too, their options the responses"). **Note 80 rule 6** (`TRANSLATE.md` §1, "Drag against drag"): "the lower worst-case count of inspected items (carriers plus values)". Note 80 §3.1: the locate term is finding the carrier among the item's response carriers and the value on it, at a positive serial-search slope; P is one operator per pointing. **Note 78 §§4, 7.3:** locate time over the displayed targets. **Note 23 C3**, the question C3 answers: "A menu is a subset M ⊆ Ω containing the correct response; responses outside M can't be made"; it bounds the menu by "a bound on \|M\| or … search cost growing with \|M\|" | `procedure/durations.py`; notes 78, 80, 23 |
| laws | model | Rule 6's declared laws for grade 4: the able responder always gives a legal correct response; the blind responder is uniform on the distinct responses the template can produce at the commit | `TRANSLATE.md` §1 |
| error-model | constraint | Resolution of problem 38 §3: publish the "error model … before generating candidates"; "Enumerate legitimate response values or action witnesses, including modelled mistakes"; "An offer that restricts required alternatives … fails"; "Use all eligible error slots". Grade 4 publishes "Any legal response of the template" | note 38 §3; `TRANSLATE.md` §1 |
| rubric | constraint | Reviewer rubric item 3: "Every plausible error can be made" | brainstorm 08 §5 |
| bound-N | parameter | Rule 9's bound N on m is a convention that rule 6 publishes ("any bounds ε, N, d"). Grade 4 declares none | `TRANSLATE.md` §1 |
| evidence | constraint | Rule 8: e_h = 1 − s_h − g_h > 0 at every required context under the declared laws (feasibility). Rule 11, as amended by note 78 rule 4 and again by note 98 §5, ranks templates by their least e under the ranking law. How that law counts binding alternatives is note 99's open question | note 15 §7.18; note 99; decision 2026-11-30 "Ranking e: the range exception for \|R_T\| ≥ 2 needs both §7.2's reason and its consequence (note 98)" |
| free-commits | constraint | "A free commit (every legal response, at every θ of the certified Θ, is a correct act by the item's verdict and continues a stored route) is not a required commit"; "A commit with a second legal binding … stays required". e is taken over the required commits. Measured: under every reading, no bank candidate context has every legal act correct, so e over required commits is the e `readings_eval.py` reports (review 10's check, `free`, on the current `LAWS` entries, which round 6 does not change) | decision 2026-11-30 "Note 91 adopted: a commit where every legal response is a correct act that continues a route is free, not a required commit" |
| functional-foils | constraint | Note 78 §7.2 restricts the ranking blind law to R_T for responses, "a choice, stated as one". Nothing restricts binding alternatives | decision 2026-11-26 "Template selection counts only functional foils and sizes number boards to the type" |
| choice-left-open | constraint | "Unless you have a clear argument that the choice doesn't matter, then the sense in which it does matter should dictate the decision" | `docs/vision/anthony-in-his-own-words.md` (2026-11-24 19:13) |
| model | model | Note 69 §4 rules 1–5 as the compiler and renderer run them, with bindings compared up to the declared port symmetries | note 69 §4 |
| counter | model | `bindings.count`: the legal groups at a display under a named reading, one `LAWS` entry per measured ordered reading of §1, each stated on unmixed signatures; it refuses a mixed signature. Checked against an enumeration that writes each reading as a predicate from §1's words (`104-measurements/counter_check.py`) | `tools/bindings.py` |
| bank | operating point | 5,329 `ports`-law steps in 176 types; 45 types have a `*` port, and 1,086 contexts have a populated `*` port (a display carrier of its sort; `104-measurements/per_option.json`). 147 steps bind one carrier at two single-input ports (4 types). No step repeats a carrier in a multi-input port | `100-measurements/pick_orders.py` |
| set-cost | parameter | (S) leaves 1,142 + 435 steps undecodable under every decoder tried. It refuses 119 families, 142.833 of 154 weight, beyond the 1.917 every law refuses | `100-measurements/fallback_s.py` |
| readings-differ | parameter | The pairwise figures of §1 | `104-measurements/per_option.py` |
| variadic-clause | parameter | Note 102's answer, both clauses of §10: "Each variadic port, if assigned the H convention, is an ordered list with pairwise distinct IDs" | note 102 res. §10 |
| offers | constraint | No offer depends on the traces or on which method is alive (rule 1). Conventions are published before candidates (rule 6) | note 69 §4; note 15 §7.18 |
| domain-clause | constraint | Note 102's answer: the published convention must state the legal binding domain (§10). "Finiteness alone does not choose the restriction" (§9.2). Evidence-first needs "an actual optimum or a tie rule" (§9.3) | note 102 res. |
| sourced-conventions | constraint | Inputs written by hand include "sourced conventions" | CLAUDE.md rule 12 |
| refusal-reported | constraint | A family refused under rule 7(d) is a reported obstruction, with its lost weight | decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction" |
| player-commits | constraint | The interface never performs a step that is a skill; the player commits every step | decision 2026-11-24 "Interfaces never perform a step that is a skill" |
| book1-law | parameter | Book I's operand group is ordered; a carrier may be appended more than once | decision 2026-11-27 "A carrier shows its subject's words through the kit's face" |

**Constraint search.** The components are `TRANSLATE.md` §1, `translate.py`'s laws, `bindings.py`, `ItemView.tsx`, §7.18 rules 6–11 and note 69 §4. These terms were searched in `decisions.md` and `principles.md`: "pick law", "binding", "operand group", "padding", "functional foil", "sourced convention", "declared convention", "ItemView", "bindings.py", "wrong act", "port symmetr", "menu", "error model", "mistake", "plausible", "detector", "bound", "price", "locate", "inspect" and "gesture". The interface rows of CLAUDE.md's task table (note 25, brainstorm 08 §5) were read as well.

**Domain (A3).** A compiled grade 4 item at its initial layout, with the states reachable under note 69 §4 rules 1–3. The instances:
- `add.fact` with one carrier at both ports (the simplest);
- `frac.cmp_like`, with four single-input ports of one sort;
- a `*` port (`pv.combine`, `card.largest_left`);
- the bank (the operating point).

**Why rule 11's ranking e is not the objective.** Rule 11 selects templates under published conventions, and how its ranking law counts binding alternatives is open (note 99). A2 builds nothing on an open input. The menus rule is the adopted rule on which wrong answers an item offers, so it is the objective §§4–5 use.

The ranking law points the same way where it is defined. Under any option note 99 lists, bindings count multiplicatively, and a is the same under every ordered reading, so the guess rate falls wherever |B| rises (review 3).

Rule 8's declared-law feasibility enters only as a constraint. Under every ordered reading the feasible templates are the same at every type, and the build's least e is 0.5, attained at 35 types (`104-measurements/readings_eval.json`, from `bindings.LAWS` alone, with and without the declared symmetries). Review 1 checked this through `construct.joint_best`'s order. So no reading here changes a selection.

## 3. Set or ordered: decided by fidelity (A4's second exit)

**Record (A1).** Decided: whether the pick is a set or ordered. Options: (S), or an ordered pick. Status quo: (S). It lands in `TRANSLATE.md` §1, `translate.py`, `bindings.py`, `ItemView.tsx` and note 100.

**Derivation, one part per option.**
- **(S)** fails rule 7(a) at 1,142 + 435 bank steps under every decoder tried (display, value and reverse order). At 679 of them it decodes to another result. By rule 7(d) it refuses 119 families more.
- **An ordered pick** meets rule 7(a), and note 38 §1's "repeated uses of a value … survive decoding", at every one of the 5,329 stored steps. It meets them at every step of 301,698 sampled Θ instances too (`104-measurements/theta_repeats.py`; the 22,302 dropped draws are draws that returned no instance).

The fidelity objective separates them. At the simplest instance (`add.fact` with one carrier at both ports) the same holds: a set holds the carrier once, so (S) cannot express the step's binding, and an ordered pick can.

**Free guarantee.** Neither option refuses less than the 1.917 every law refuses.

**Decision (adopted, decision 2026-11-30 "Grade 4's ports pick is ordered, with (H) on unmixed signatures (note 104)").** The pick is ordered. A pick needs a full reading to run, so this is entered together with §4's decision and §5's interim. Note 100 §2 item 4's "decided … ordered" is this decision.

## 4. Single-input and bounded ports: decided by the menus rule (A4's second exit)

**Record (A1).** Decided: under an ordered pick, which port functions are legal at single-input and bounded multi-input ports of an unmixed signature (none is stated on a mixed one, §1). Options: (S), (H₂¹), (H₂), (H₃), (H⁻) and (H), at these ports. Status quo: (S), which is what runs; §3 separates it.

**Derivation.**
0. **The simplest instance.** At `add.fact` (two single-input ports of one sort) every ordered option makes the same port functions legal, the same carrier at both ports included, so the options tie there. The exit is taken at the operating point, as A4 does.
1. **Feasibility.** The menus rule first keeps "one option per required detector". (H) admits every port function at these ports that any other option admits. So it keeps every option any reading keeps, whatever the required detectors are.
2. **Price is the same under every option** (the `price` row).
   - **What the project's model counts.** The durations box's one search term counts a decision step's declared responses, minus one. Note 80 rule 6 and note 78 count inspected items (carriers plus values) and pointings, at a serial-search slope.
   - **None of these changes with the reading.**
     - No reading adds a declared response.
     - No reading displays a carrier or value that another does not.
     - The correct act points at the same carriers under every reading that admits it.
   - **Why a per-option price does not apply here.** Note 23 C3 defines a menu as "a subset M ⊆ Ω containing the correct response; responses outside M can't be made", and bounds it by "search cost growing with |M|"; C3(c)'s worked example prices "a linear price k per option". By those words a legal binding alternative is in M, and step 3 counts it there. But A2 takes the model the code where the decision lands runs, and that model (the durations box's `extra_options` over declared responses; note 80's inspected items and pointings) counts no binding: a wider reading adds no declared response, no displayed item and no pointing. So the price is the same under every option.
3. **Information strictly increases with the menu.** Under rule 6's declared laws (able always correct, blind uniform), C3(c)'s computation gives information strictly increasing in the menu's size m. At a commit, m is the legal bindings times the template's responses.
4. **The options are nested** (§1), and |B| never shrinks along the nesting.
5. **(H) is the maximum.** It is a finite set, containing every other option's at every context. Each narrower option is strictly below it at the contexts §1 gives (for (H₂¹) and (H₂) 221 contexts, for (H₃) 145, for (H⁻) 4) and above it nowhere. So its information is the greatest everywhere. (S) fails §3.

The error model's "Use all eligible error slots" and the rubric's "Every plausible error can be made" point the same way. A carrier at three single-input ports, or twice in a bounded port, is a legal act of the production with a product it expresses (note 69 §4 rule 3). Note 102's exact-port clause says "Repeated IDs at different ports are permitted".

**Free guarantee.** Every ordered option decodes every step, refuses nothing beyond 1.917, and keeps rule 8's build least e at 0.5 and the feasible templates.

**Decision (adopted, decision 2026-11-30 "Grade 4's ports pick is ordered, with (H) on unmixed signatures (note 104)").** At single-input and bounded ports of an unmixed signature, (H): every sort-respecting port function is legal. On a mixed signature no law is stated (§1).

## 5. `*` lists: a supremum no option attains, then a size bound with no source

**Record (A1).** Decided: under an ordered pick, which lists are legal at a `*` port of an unmixed signature (none is stated on a mixed one, §1). Options: (S), (H), (H*_r), (H*), (H_D) and (O_L), at `*` ports. Status quo: (S), which is what runs; §3 separates it, so the comparison is among the ordered options.

**Derivation.**
- The price is the same under every option, as in §4 step 2.
- Information rises strictly wherever the menu grows, along (H) ⊂ (H*_r) ⊂ (H*) ⊂ (H_D) ⊂ (O_L):
  - (H) is below (H*) at 44 types, 1,040 of the 1,086 bank contexts with a populated `*` port.
  - (H*_r) (each carrier at most r times) equals (H*) wherever r ≥ n_s, since no carrier can appear more than n_s times in a list of length at most n_s. It is above (H) exactly where (H*) is, since one repeat is already more than (H) allows.
  - (H*) is below (H_D) at 44 types, 1,033 contexts.
  - (H_D) is below (O_L) for every L beyond its length.
  - (O_L) rises strictly with L at every populated context.
- The grammar of `*` lists has no largest finite member, so the objective "may have only a supremum without a size or price constraint" (C3(a)).
- Rule 9's N would be that constraint, and grade 4 declares none.
- At the simplest instance (`add.fact`) there is no `*` port, so the options tie there; the exit is taken at the operating point.

So no ordered option attains the objective's supremum.

**Which exit.** A4's first exit names an objective that "is infinite, or ties, for every option". Here every option's information is finite and the options are strictly ordered. What fails is that the supremum is not attained. That is C3(a)'s case, and it has the first exit's consequence: the objective does not select an option, so the pending decision becomes what would make it select one, a bound. `research-asks.md` does not name this case. It is handed on to the research-asks construction (review 5 S5), whose A4 exits [note 111](111-a4-comparison-exits-resolution.md) amends (moved there from note 105 R6); it is note 111's first exit with an unbounded part.

**Free guarantee.** Every ordered option decodes every step (no step repeats a carrier in a list) and refuses nothing beyond 1.917. Every one keeps rule 8's build least e at 0.5 and the feasible templates:
- measured for (H), (H*) and (H_D);
- for (H*_r) by the nesting;
- for (O_L) because 29 of the 35 types at 0.5 have no `*` port and stay at 0.5, while the others do not fall.

**Restarted at A1: the size bound** (draft `pick-star-size-bound`: A1, and A2 stored at its exit).

Decided: the size bound on a `*` port's menu, on an unmixed signature. That is either rule 9's N, or a finite grammar of lists (a length or repetition limit) published under rule 6.

| Option | |
|---|---|
| No declared bound | the interim below keeps running at `*` ports, with its own limits (distinct carriers, length ≤ n_s, on an unmixed signature), which nothing sources (status quo) |
| A declared N | rule 9's bound |
| A length limit | on `*` lists |
| A repetition limit | within `*` lists |

A2 has no sourced value for any of them:
- C3 names the bound's place, not its value.
- Note 102's answer says "Finiteness alone does not choose the restriction".
- What the bank uses (the longest list is 12 carriers) says what the steps need, not what the instrument should bound.

The tool refuses the input table at its unsourced row: "A2 exit: ['size-bound'] have no source that resolves. Each is a pending decision". By CLAUDE.md that is research, not a question for Anthony.

The next research: what bounds a selected-response menu's size when the response channel is blind-uniform and the price, as the project models it, counts only declared responses, displayed items and pointings. If a sourced bound is found, this part is rebuilt from A1 with it as an input row. If a comparison then stays unseparated, a question goes to the researchers by `ask.py`.

**The interim: what the published law runs at `*` ports meanwhile.** §§3–4 cannot run without some `*` clause, and no derivation here chooses one.

The interim is (H)'s clause: distinct carriers, length at most n_s, on an unmixed signature. It is not derived, and it is not the status quo of this section's record, which is (S); the size bound's restart takes it as its status quo. The only thing said for it is that note 102's answer writes it out in both clauses ("if assigned"). That carries no weight against the objective.

Its cost is stated. Under the menus rule it is the lowest ordered option, below (H*) at 1,040 bank contexts in 44 types. So at those contexts the recorded e and the player's possible wrong acts are those of the smallest menu. The free guarantee holds for it. When the size bound is found, the interim is replaced by the reading the bound selects.

**The choice-left-open rule.** The readings matter in three senses:
- |B|, and with it e;
- the wrong acts a player can make;
- the space the route search expands.

The menus rule is the governing text on the second, and it dictates §§3–4. At `*` lists it orders the options but has no maximum. So what stays open is a bound, and the interim carries its stated cost until the bound is found.

## 6. What runs now, and what is handed on

**What runs now.**
- The record (`translation.json`) counts no bindings, and tests no rule 7(a) decodability under any pick law.
- The renderer toggles carriers in a set, and commits the offer whose operands are `sameSet` as the pick.
- So the items of the 119 families (142.833 of 154 weight) are delivered as if covered:
  - **147 steps cannot be committed.** These are the steps that bind one carrier twice; the toggle cannot hold a carrier twice.
  - **Any order is credited at 1,142 + 435 steps.** These are the steps that need an order: any order of the right carriers is credited as the trace's step.
  - **679 of those credit a wrong act.** The credited orders include one the production reads as another result.
- The record's `refused` shows only the 1.917 of `cnt.choose` and `fac.pick_side`.

This is a known defect of the parked state. It is not yet a reported obstruction in the sense of decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction", which would need the record itself to report it.

**The fix, handed on to the translate stage (the grade 4 thread).**
1. When this note passes review, enter §§3–4 with `decide.py`.
2. Publish (H) as the `ports` law in `TRANSLATE.md` §1 and `translate.py`, in §1's words (every sort-respecting port function, on an unmixed signature), with its `*` clause marked as §5's undecided interim, and with no law stated on a mixed signature (§1).
3. Make `ItemView.tsx`'s pick an ordered group: a click appends, and a click on a carrier already picked adds it again at the next port where the law allows.
4. Have the kept wiring pass the published reading to `bindings.count`: `LAWS["H"]`, which counts (H) in §1's words and refuses a mixed signature (`counter_check.py`).
5. Have the record test rule 7(a) under the published law at every trace step, refusing a family that fails under rule 7(d), with its lost weight. No `ports` law is published on a mixed signature, and a candidate is eligible or not as a whole, so every `ports` candidate of a type whose production has a mixed signature (any one of its signatures) is ineligible, as `bindings.count` refuses the whole production; its other candidates (a template whose pick binds one carrier, for example) are untouched. The type is refused only as rule 7(d) refuses any type, when no candidate is left feasible and eligible, with a reason starting "rule 7(d):", reported with its lost weight, as decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction" requires. Under (H) none fails, and no grade 4 signature is mixed.

`translate.py` is an input of the certify run in progress, so this waits until that run lands.

**Landed in the tools (2026-12-01).** Steps 2–5 are in `tools/translate.py` (the law grammar's (H) text and `pick.order`, `PORTS_LAW = "H"`, and `candidates`, which counts the bindings and makes a `ports` candidate ineligible on a mixed signature or where a step's own binding is not a legal ordered group), `tools/bindings.py` (`mixed`, `decodes`), `tools/certify.py` (the certificates' `ineligible`, so the test covers every enumerated instance of Θ), `tools/record.py` (reads it), `interfaces/src/render/ItemView.tsx` (the ordered group for a law with `pick.order`) and `TRANSLATE.md` §1. On the bank, every step of a type whose selected template picks by ports decodes under every reading of `LAWS` (5,329 steps), and evidence only rises with the binding counts (213 candidates up, 123 equal, none down). One step type, `pv.all_zero` (`number*`), binds one carrier twice in its run at MCAS-2024-12c s11 and s14, so its number-board and number-field are ineligible under the interim; its selected template, tile-to-cell, picks one tile, so no type or family is refused. "What runs now" above holds until the certify chain runs on these tools; no declared port symmetries exist on main, so groups are counted as port functions.

**Note 100** stays parked.
- Its §2 item 3 (bindings up to the declared port symmetries) and §2 item 4's set-against-ordered measurement are carried here as §3.
- Its declaration of (H⁻) is withdrawn wherever it was stated.
- Its binding counts (§3) wait on note 99 for the ranking law.

**`tools/bindings.py`** names no default reading. `count` takes the reading from its caller. Its `LAWS` has one entry per measured ordered reading of §1, each stated on unmixed signatures, and `count` refuses a mixed signature. `per_option.py` and `readings_eval.py` take every reading from it and from nothing else.
