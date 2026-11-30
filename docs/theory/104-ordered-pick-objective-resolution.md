# 104. What ranks the readings of an ordered pick

**Status:** research (Claude, 2026-11-30); round 2, after [review 1](../reviews/theory/104-ordered-pick-objective-review-1.md) and [review 2](../reviews/theory/104-ordered-pick-objective-review-2.md) failed round 1. The decision is split three ways and each part is built by [`research-asks.md`](../research-asks.md) A1–A4 with `procedure/ask.py`. The tool's drafts are committed in `docs/ask-drafts/` (round 1's single draft is `pick-reading.json`).

- **Set or ordered:** A4's second exit; fidelity decides, ordered (§3).
- **Single-input and bounded ports:** A4's second exit; the adopted menus rule decides that every port function is legal (§4).
- **`*` lists:** A4's first exit. The menus rule has only a supremum there, so the pending decision is a size bound. Restarted at A1, that has no sourced value (A2's exit), so it is research (§5).

Until the decisions of §§3–4 are entered, (S) runs, at the cost §6 states. Note 100 is parked on this note.

Governs: grade 4's `ports` pick law (§7.18 rule 6, note 69 §4 rule 1): set or ordered, the legal port functions at single-input and bounded ports, and, pending §5, a `*` port's lists. It also parks note 100 §2 item 4.

**The question.** Grade 4's `ports` pick law must be published before candidates (note 15 §7.18 rule 6). Note 100 §2 item 4 measured that an ordered pick decodes every stored step and a set pick does not, then declared one ordered reading, (H⁻). Round 9's reviews failed that declaration ([review 15](../reviews/theory/100-binding-counts-grade4-review-15.md), [review 16](../reviews/theory/100-binding-counts-grade4-review-16.md)). Round 1 of this note then found that no sourced objective ranks the ordered readings. Its reviews showed two gaps in that finding:
- it left out the adopted rule on which wrong answers to offer, and the error model it governs (review 1 F1);
- it measured the tie on rule 8's law where rule 11 ranks by another (both F1/F2).

This round puts those rules in, splits the decision where the derivations separate it, and records what runs meanwhile.

## 1. The options

A binding is a port function from a type's input ports to the display's visible carriers, compared up to the production's declared port symmetries (note 100 §2 item 3). The readings differ in which port functions are legal.

| Reading | Legal bindings |
|---|---|
| (S) | a set of carriers, matched by `sameSet` (what the renderer runs now) |
| (H₂¹) | ordered; one carrier at most at two single-input ports; every other carrier once |
| (H₂) | ordered; one carrier at most twice at single-input ports; otherwise each carrier once |
| (H₃) | as (H₂), at most three times |
| (H⁻) | ordered; one carrier at any number of single-input ports; otherwise once |
| (H⁻ₓ) | (H⁻), and a multi-input port may take a carrier bound at a single-input port |
| (H⁻_b) | (H⁻), and a bounded multi-input port may repeat a carrier |
| (H) | (H⁻ₓ) and (H⁻_b): every sort-respecting port function at single-input and bounded ports, with a `*` list of pairwise distinct carriers, length at most n_s |
| (H*_r) | (H), and one carrier at most r times within a `*` list of length at most n_s (r = 2 to 76) |
| (H*) | (H), and a `*` list may repeat carriers, length at most n_s |
| (H_D) | (H*), with a `*` list's length at most the display's carriers of every sort |
| (O_L) | (H*), with a `*` list's length at most L, for each L beyond (H_D)'s |

n_s is the number of the display's carriers of the port's sort. Grade 4's largest count of same-sort single-input ports is 4, so the only caps at single-input ports are 2, 3 and none. (H₂¹) differs from (H₂) at 7 types (review 2, check 2). The largest display count of a `*` port's sort is 77, so r runs from 2 to 76. Each reading's legal set contains the one above it, except that (H₂¹) and (H₂) both sit inside (H₃). |B| is non-decreasing down the table at every context.

## 2. Inputs (A2), shared by the three parts

Each draft's A2 holds these rows. The rows added in this round are marked *new*.

| Input | Kind | Value | Source |
|---|---|---|---|
| fidelity | objective | Rule 7(a): the picked carriers decode to the step's input occurrences. Rule 7(b): "the table of the player's alternatives implements exactly the registered production at its key, both directions". Note 38 §1: the wiring, "including repeated uses of a value, must survive decoding"; "check the port equations on all legal bindings" | note 15 §7.18; note 38 §1 |
| menus *(new)* | objective | Adopted build rule: "**Menus:** keep one option per required detector (or both ends of each required confusable pair), then pick among feasible menus by information minus search price." Note 25 C3(c): for a competent responder always correct against a blind one uniform on m options, the information "strictly increases" with m for m ≥ 2. C3(a): with an infinite grammar there "may [be] only a supremum without a size or price constraint" | decision 2026-11-24 "Rules for composed skill tests (theory/25)"; note 25 C3 |
| error-model *(new)* | constraint | Resolution of problem 38 §3: publish the "error model … before generating candidates"; "Enumerate legitimate response values or action witnesses, including modelled mistakes"; "An offer that restricts required alternatives … fails"; "Use all eligible error slots". Grade 4 publishes "Any legal response of the template" | note 38 §3; `content/grade4/TRANSLATE.md` §1 |
| rubric *(new)* | constraint | Reviewer rubric item 3: "Every plausible error can be made" | brainstorm 08 §5 |
| laws *(new)* | model | Rule 6's declared laws for grade 4: the able responder always gives a legal correct response; the blind responder is uniform on the distinct responses the template can produce at the commit | `TRANSLATE.md` §1 |
| bound-N *(new)* | parameter | Rule 9's bound N on m is a convention that rule 6 publishes ("any bounds ε, N, d"). Grade 4 declares none | `TRANSLATE.md` §1 |
| evidence | constraint | Rule 8: e_h = 1 − s_h − g_h > 0 at every required context under the declared laws (feasibility). Rule 11, amended by note 78 rule 4, ranks by the largest least e under the blind law uniform on the template's responses in R_T. How that ranking law counts binding alternatives is note 99's open question | note 15 §7.18; note 99 |
| functional-foils | constraint | Note 78 §7.2 restricts the ranking blind law to R_T for responses, "a choice, stated as one". Nothing restricts binding alternatives | decision 2026-11-26 "Template selection counts only functional foils and sizes number boards to the type" |
| choice-left-open | constraint | "Unless you have a clear argument that the choice doesn't matter, then the sense in which it does matter should dictate the decision" | `docs/vision/anthony-in-his-own-words.md` (2026-11-24 19:13) |
| model | model | Note 69 §4 rules 1–5 as the compiler and renderer run them, with bindings compared up to the declared port symmetries | note 69 §4 |
| counter | model | `bindings.count`: the legal groups at a display under each reading | `tools/bindings.py` |
| bank | operating point | 5,329 `ports`-law steps in 176 types; 45 types have a `*` port. 147 steps bind one carrier at two single-input ports (4 types). No step repeats a carrier in a multi-input port, or reuses one across a single-input and a multi-input port | `100-measurements/pick_orders.py` |
| set-cost | parameter | (S) leaves 1,142 + 435 steps undecodable under every decoder tried. It refuses 119 families, 142.833 of 154 weight, beyond the 1.917 every law refuses | `100-measurements/fallback_s.py` |
| readings-differ | parameter | Legal-binding counts differ between named readings at 61 types, 1,278 contexts. For (H)/(H*): 44 types, 1,040 contexts | reviews 15 and 16 of note 100 |
| variadic-clause *(new)* | parameter | Note 102's answer, both clauses of §10: "Each variadic port, if assigned the H convention, is an ordered list with pairwise distinct IDs". The exact-port clause also says "Repeated IDs at different ports are permitted" | note 102 res. §10 |
| offers, domain-clause, sourced-conventions, refusal-reported, book1-law | constraint, parameter | as in round 1 | note 69 §4; note 102 res.; CLAUDE.md rule 12; decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction"; decision 2026-11-27 "A carrier shows its subject's words through the kit's face" |

**Constraint search.** The components are `TRANSLATE.md` §1, `translate.py`'s laws, `bindings.py`, `ItemView.tsx`, §7.18 rules 6–11, and note 69 §4. The terms searched in `decisions.md` and `principles.md` were round 1's, plus "menu", "error model", "mistake", "plausible", "detector" and "bound". Round 1's search missed the menus rule because the decision text uses none of round 1's terms (review 1 F1). The interface rows of CLAUDE.md's task table (note 25, brainstorm 08 §5) were read as well.

**The domain (A3)** is round 1's: a compiled grade 4 item at its initial layout, with the states reachable under note 69 §4 rules 1–3. The instances are `add.fact` with one carrier at both ports (the simplest), `frac.cmp_like`, a `*` port, and the bank (the operating point).

**Not used as the objective: rule 11's ranking e.** Rule 11 selects templates under published conventions, and its ranking law's count of binding alternatives is note 99's open question (review 2 F1). Evidence-first would need it as an input. A2 says no ask is built on an open input, so it is not one here. The menus rule is the adopted rule on which wrong answers an item offers, so it is the objective used. Rule 8's declared-law feasibility enters as a constraint only. Under it every ordered reading leaves the feasible templates the same at every type, and leaves the build's least e at 0.5. Review 1 checked this through `construct.joint_best`'s order (feasibility, the most types given a drag, the bottleneck e, carriers, code). So no reading here changes a selection under the declared law.

## 3. Set or ordered: decided by fidelity (A4's second exit)

**Record (A1).**
- **Decided:** whether the pick is a set or ordered.
- **Options:** (S), or an ordered pick (any reading of §1 other than (S)).
- **Status quo:** (S).
- **Lands in:** `TRANSLATE.md` §1, `translate.py`, `bindings.py`, `ItemView.tsx`, note 100.
- **Draft:** `docs/ask-drafts/pick-set-or-ordered.json`.

**Derivation.** Rule 7(a) requires the picked carriers to decode to the step's input occurrences, and note 38 §1 requires repeated uses of a value to survive decoding. Every ordered reading meets both at every one of the 5,329 stored steps. They also meet them at every step of 301,698 sampled Θ instances (`104-measurements/theta_repeats.py`; its 22,302 dropped draws are draws that returned no instance, review 2 S3). The set pick fails at 1,142 + 435 steps under every decoder tried (display, value and reverse order). Of those, 679 decode to another result. By rule 7(d) the set pick refuses 119 more families.

**Free guarantee.** Neither option refuses less than the 1.917 every law refuses.

**Decision (taken when this note passes review).** The pick is ordered. A pick needs a full reading to run, so the decision is entered together with §4's and with §5's status quo for `*` lists. The three together publish (H). Note 100 §2 item 4's "decided … ordered" is this decision.

## 4. Single-input and bounded ports: decided by the menus rule (A4's second exit)

**Record (A1).**
- **Decided:** under an ordered pick, which port functions are legal at single-input and bounded multi-input ports, and whether a multi-input port may take a carrier bound at a single-input port.
- **Options:** (S), (H₂¹), (H₂), (H₃), (H⁻), (H⁻ₓ), (H⁻_b) and (H), restricted to these ports.
- **Status quo:** (S).
- **Draft:** `docs/ask-drafts/pick-fixed-ports.json`.

**Derivation.**
1. **Feasibility.** The menus rule first keeps "one option per required detector". Every option keeps the trace step's binding and wrong alternatives at every context, so none drops a required option (C3(b)). The only exception is (S), which fails §3.
2. **Search price is the same under every reading.** A pick searches the display's carriers. No reading changes what is shown; a reading changes only which sequences of picks are legal.
3. **Information strictly increases with the menu.** Under rule 6's declared laws (able always correct, blind uniform), C3(c)'s computation gives information strictly increasing in the menu's size m. At a commit, m is the legal bindings times the template's responses.
4. **The nesting.** Along §1's nesting, |B| never shrinks at any context. So information never falls, and it rises strictly wherever |B| rises.
5. **The maximum is attained.** At single-input and bounded ports, (H) admits every sort-respecting port function. That is a finite set, the largest of the options at every context. Every narrower reading is strictly below it at some bank context and above it nowhere. The pairs (H₂¹)/(H₂), (H₂)/(H⁻) and (H⁻)/(H) differ at 7, 17 and 1 types (review 2 check 2; `readings-differ`).

The error model's "Use all eligible error slots" and the rubric's "Every plausible error can be made" point the same way. A carrier at three ports, or at a single-input port and in a list, is a legal act of the production, with a product it expresses (note 69 §4 rule 3). Note 102's exact-port clause says the same: "Repeated IDs at different ports are permitted".

**Free guarantee.** Every ordered option:
- decodes every step;
- refuses nothing beyond the shared 1.917;
- keeps rule 8's build least e at 0.5 and the feasible templates.

**Decision (taken when this note passes review).** At single-input and bounded ports, every sort-respecting port function is legal. A multi-input port may take a carrier bound at a single-input port.

## 5. `*` lists: only a supremum (A4's first exit), then the size bound (A2's exit)

**Record (A1).**
- **Decided:** under an ordered pick, which lists are legal at a `*` port.
- **Options:** (H) (distinct carriers, length at most n_s), (H*_r), (H*), (H_D) and (O_L).
- **Status quo:** (H).
- **Draft:** `docs/ask-drafts/pick-star-ports.json`.

Why (H) is the status quo:
- It is what runs once §§3–4 are entered and nothing more is learned.
- Note 102's answer writes it out in both of its clauses, "if assigned". It is the only `*` grammar a governing text states.
- It is not the optimum: under the menus rule it is the bottom of this family.

**Derivation.**
- The same argument as §4 applies: equal search price, and information strictly increasing wherever the menu grows. So information rises strictly along (H) ⊂ (H*_r) ⊂ (H*) ⊂ (H_D) ⊂ (O_L) at every context with a populated `*` port. (H) and (H*) differ at 44 types.
- The grammar of `*` lists has no largest finite member. As C3(a) says, there is "only a supremum without a size or price constraint".
- Rule 9's N is the bound a subject publishes for this (rule 6), and grade 4 declares none (`bound-N`).
- So no option attains the objective. The tool's draft records the first exit.

**Free guarantee.** Every option:
- decodes every step (no step repeats a carrier in a list);
- refuses nothing beyond 1.917;
- keeps rule 8's build least e at 0.5 and the feasible templates. This was measured for (H), (H*) and (H_D) (`104-measurements/readings_eval.json`). It holds for (H*_r) by the nesting. It holds for (O_L) because the 29 types that attain 0.5 have no `*` port.

**Restarted at A1.**
- **Decided:** the size bound on a `*` port's menu. That is either rule 9's N, or a finite grammar of lists (a length or repetition limit) published under rule 6.
- **Options:** no bound, keeping (H) (status quo); a declared N; a length limit; a repetition limit.
- **A2 has no sourced value for any of them.**
  - C3 names the bound's place but not its value.
  - Note 102's answer (§9.2) says "Finiteness alone does not choose the restriction".
  - A content-sized limit (the longest list a step uses, 12; review 2 F4) would be read off the traces. Note 69 §4 rule 1 forbids an offer that depends on them.
- That is A2's exit: "a row with no source is itself a pending decision". By CLAUDE.md it is research, not a question for Anthony.
- **Next research:** what bounds a selected-response menu's size when the response channel is blind-uniform and the search price does not depend on the menu. C3(c) prices the size through search cost, which does not move here. If a sourced bound or price is found, this part is rebuilt from A1 with it as an input row. If a comparison then stays unseparated, a question goes to the researchers by `ask.py`.

**The choice-left-open rule.** The readings matter in three senses: |B| and with it e, the wrong acts a player can make, and the space the route search expands (round 1 §4; reviews 15 and 16 F1). The menus rule is the governing text on the second sense, and it dictates the decisions of §§3–4. At `*` lists it orders the options but has no maximum. So the open part is a bound, not a ranking.

## 6. What runs meanwhile, and what is handed on

**What runs now (review 1 F3, review 2 F3).**
- The record (`translation.json`) counts no bindings and tests no rule 7(a) decodability under any pick law.
- The renderer picks a set.
- So the items of the 119 families whose steps (S) cannot decode are delivered as if covered. Their steps cannot be committed in the renderer as it stands: 1,142 + 435 bank steps, 142.833 of 154 weight.
- The record's `refused` shows only the 1.917 of `cnt.choose` and `fac.pick_side`.

This is a known defect of the parked state. It is not a reported obstruction in the sense of decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction". That decision would need the record itself to report it.

**The fix, handed on to the translate stage (the grade 4 thread).**
1. Once §§3–4 pass review, enter them with `decide.py`.
2. Publish (H) as the `ports` law in `TRANSLATE.md` §1 and `translate.py`, and in `ItemView.tsx`'s pick (an ordered group; a click appends; a second click on a carrier adds it again at the next port).
3. Have the record test rule 7(a) under the published law at every trace step. Under (H) no family fails it.
4. A family that fails is refused under rule 7(d), with its lost weight in `refused`.

`translate.py` is an input of the certify run in progress, so the change waits until that run lands.

**Note 100** stays parked. Its §2 item 3 (bindings up to the declared port symmetries) and §2 item 4's set-against-ordered measurement are carried here as §3. Its declaration of (H⁻) is withdrawn wherever it was stated: §2 item 4, §2's close, §3 and §5. Binding counts (its §3) wait on note 99 for the ranking law.

**`tools/bindings.py`** no longer names a declared reading. Its `count` takes the reading as a required argument, and the docstring points here.
