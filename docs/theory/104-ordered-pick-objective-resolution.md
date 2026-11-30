# 104. What ranks the readings of an ordered pick

**Status:** research (Claude, 2026-11-30); in progress. The research-asks construction for grade 4's ordered pick reading stops at A4's first exit (§4), so no ask is sent; restarted at A1, the decision is the objective itself, and its input table has no sourced objective (§5, A2's exit). Note 100 §2 item 4 is parked on this note. Governs: the objective that fixes grade 4's ordered ports pick reading (§7.18 rule 6, note 69 §4 rule 1); parks note 100 §2 item 4. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Grade 4's `ports` pick law must be published before candidates (note 15 §7.18 rule 6). Note 100 §2 item 4 measured that an ordered pick decodes every stored step and a set pick does not. It then declared one ordered reading, (H⁻), to take effect if five readings agreed on the record. Both round 9 reviews failed that ([review 15](../reviews/theory/100-binding-counts-grade4-review-15.md), [review 16](../reviews/theory/100-binding-counts-grade4-review-16.md)):

- the readings differ in what the build records and in the wrong acts a player can make, so agreement on the record's decisions is not an argument that the choice does not matter (F1);
- readings between the named ones exist at the bank (F2);
- A4 has no exit that adopts a tied option by declaration, and the cited texts do not source one (F3).

Which ordered reading should grade 4 publish, and by what objective? This note runs [`research-asks.md`](../research-asks.md) A1–A4 on that decision with `procedure/ask.py`, then restarts at A1 where A4's exit sends it.

## 1. Decision record (A1)

**Decided.** Which ordered reading of grade 4's `ports` pick law the instrument publishes: which port functions of visible carriers are legal bindings (note 69 §4 rule 1), and so what the counts of rule 4 take in.

**Lands in:** `content/grade4/TRANSLATE.md` §1; `content/grade4/procedure/tools/translate.py` (the laws); `content/grade4/procedure/tools/bindings.py` (`LAWS`); `interfaces/src/render/ItemView.tsx` (the pick); note 100 §2 item 4.

**Options.** Every reading is ordered unless marked. The family is finite at the bank except (O_L):

| Option | Legal bindings |
|---|---|
| (S) | the renderer's set pick, matched by `sameSet`; no binding alternatives counted |
| (H₂) | one carrier at most twice at single-input ports; otherwise each carrier once |
| (H₃) | one carrier at most three times at single-input ports; otherwise once |
| (H⁻) | one carrier at any number of single-input ports; otherwise once |
| (H⁻ₓ) | (H⁻), and a `*` or bounded port may also take a carrier used at a single-input port |
| (H⁻_b) | (H⁻), and a bounded multi-input port may repeat a carrier |
| (H) | (H⁻ₓ) and (H⁻_b) together |
| (H*_r) | (H), and one carrier at most r times within a `*` list of length at most n_s (r = 2 to 76) |
| (H*) | (H), and a `*` list may repeat carriers freely, length at most n_s |
| (H_D) | (H*), with a `*` list's length at most the display's carriers of every sort |
| (O_L) | ordered with repetition, a `*` list of length at most L, for each L beyond H_D's |

n_s is the number of the display's carriers of the port's sort. Grade 4's largest count of same-sort single-input ports is 4, so (H₃) is the only cap between (H₂) and (H⁻). The largest display count of a `*` port's sort is 77, so r runs from 2 to 76 (review 15 F2).

**Status quo: (S).** It is what the renderer and the translate stage run now, and it keeps running until a reading is published. It lies outside the ordered family, and note 100 §2 item 4 measured its cost (§2, `set-cost`). Any no-decision outcome of this decision lands there (A6). So the cost of leaving the decision open is stated, not hidden: 119 families and 142.833 of the bank's 154 weight refused beyond what every law refuses.

## 2. Inputs (A2)

| Input | Kind | Value | Source |
|---|---|---|---|
| fidelity | objective | Rule 7(a): the picked carriers decode to the step's input occurrences. Rule 7(b): "the table of the player's alternatives implements exactly the registered production at its key, both directions, and wrong acts set the product they express". Note 38 §1: the wiring, "including repeated uses of a value, must survive decoding"; "check the port equations on all legal bindings" | note 15 §7.18; note 38 §1 |
| evidence | objective | Rule 8: e_h = 1 − s_h − g_h > 0 at every required commit context under the declared laws. Rule 11 ranks builds by their least e. Rule 6's blind law is "uniform on distinct semantic responses" | note 15 §7.18 |
| functional-foils | constraint | For ranking, the blind responder guesses uniformly within the type's range R_T. Note 78 §7.2 declares this convention for responses, "a choice, stated as one". No rule restricts binding alternatives | decision 2026-11-26 "Template selection counts only functional foils and sizes number boards to the type" |
| choice-left-open | constraint | "Unless you have a clear argument that the choice doesn't matter, then the sense in which it does matter should dictate the decision" (Anthony, 2026-11-24 19:13) | `docs/vision/anthony-in-his-own-words.md` |
| model | model | Note 69 §4 as the compiler and renderer run it. Offers: every legal binding under the template's pick law (rule 1). Verdict: equality with an enabled step of an alive method (rule 2). A wrong act sets the product it expresses (rule 3). m, a, the guess rate and e count the binding alternatives (rule 4). Bindings are compared up to the production's declared port symmetries | note 69 §4 |
| counter | model | `bindings.count`: the legal groups at a display, counted by sort, under each reading, as classes under the declared port symmetries; checked against enumeration | `content/grade4/procedure/tools/bindings.py` |
| bank | operating point | 5,329 `ports`-law steps in 176 types; 45 types have an unbounded `*` port. 147 steps bind one carrier at two single-input ports (4 types). No step repeats a carrier inside a `*` or bounded port, or reuses one across a single-input and a multi-input port | `docs/theory/100-measurements/pick_orders.py` |
| set-cost | parameter | Under every decoder tried, (S) leaves 1,142 + 435 steps undecodable. It refuses 119 families, 142.833 of 154 weight, beyond the 1.917 every law refuses. Every ordered reading refuses nothing more | `docs/theory/100-measurements/fallback_s.py` |
| readings-differ | parameter | Legal-binding counts differ between named readings at 61 of 176 types, 1,278 contexts. Pairwise: (H₂)/(H⁻) 17 types, 217 contexts; (H⁻)/(H) 1, 4; (H)/(H*) 44, 1,040; (H*)/(H_D) 44, 1,033; (H₃)/(H⁻) 8, 141 | reviews 15 and 16 (their check scripts) |
| offers | constraint | No offer depends on the traces or on which method is alive (rule 1). Conventions are published before candidates, shared across families, and hold no list of types (rule 6) | note 69 §4; note 15 §7.18 |
| domain-clause | constraint | Note 102's answer: selecting a convention "requires an authoritative equality/domain clause", and the published convention must state the legal binding domain (§10). Finiteness alone does not choose a variadic restriction (§9.2). Evidence-first needs "an actual optimum or a tie rule" (§9.3) | `docs/theory/102-pick-law-resolution.md` |
| sourced-conventions | constraint | Inputs written by hand include "sourced conventions"; everything else is computed (rule 12) | `CLAUDE.md` |
| refusal-reported | constraint | A family refused under rule 7(d) is a reported obstruction, with its lost weight | decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction" |
| book1-law | parameter | Book I's operand group is ordered: a click appends, and clicking an entry removes it. A carrier may be appended more than once (O) | decision 2026-11-27 "A carrier shows its subject's words through the kit's face" |

**Constraint search.**
- Components: `TRANSLATE.md` §1, `translate.py`'s laws, `bindings.py`, `ItemView.tsx`, §7.18 rules 6–11, note 69 §4.
- Terms searched in `decisions.md` and `principles.md`: "pick law", "binding", "operand group", "padding", "functional foil", "sourced convention", "declared convention", "ItemView", "bindings.py", "wrong act", "port symmetr". The hits are the rows above. `principles.md` has none.

## 3. Domain (A3)

**Start states.** A compiled grade 4 item at its initial layout: the givens on their carriers, nothing committed. The states are those reachable by the player's acts under note 69 §4 rules 1–3, with the reading under evaluation as the pick law. The counts are taken at the trace steps' commit contexts, as rule 8 requires.

| Instance | What it is | |
|---|---|---|
| `add.fact` with one carrier at both ports | Two single-input number ports bound to one carrier. Every ordered reading admits it; (S) refuses it | simplest |
| `frac.cmp_like` | Four single-input ports of one sort: (H₂), (H₃) and (H⁻) give different counts here | |
| a `*` port (`pv.combine`, `card.largest_left`) | (H), (H*_r), (H*), (H_D) and (O_L) differ here | |
| grade 4's bank | Every `ports`-law commit context of the 296 bank problems' traces | operating point |

## 4. What Claude derived (A4)

**What the readings share.**
- **Every ordered reading decodes every stored step** (`bank`, `set-cost`).
- **The same holds over the generators**, as far as sampling shows. Over 3,000 seeded draws of each of the 108 families (301,698 solved instances, 7,531,996 `ports`-law steps; [`104-measurements/theta_repeats.py`](104-measurements/theta_repeats.py), output in `theta_repeats.json`), no step:
  - fills more than two single-input ports with one carrier (253,576 steps fill two, in the same four types as the bank);
  - repeats a carrier inside a `*` or bounded port;
  - reuses a carrier across a single-input port and a multi-input port.

  This is a sample of Θ, not its enumeration. It does not separate the readings either way.
- **a is the same under every reading.** The accepted bindings (rule 2) are the trace steps' bindings and their symmetry images, and these are legal under every ordered reading. Only m changes, through |B|.
- **e only rises along the nesting.** The nesting is (H₂) ⊂ (H₃) ⊂ (H⁻) ⊂ (H⁻ₓ), (H⁻_b) ⊂ (H) ⊂ (H*_r) ⊂ (H*) ⊂ (H_D) ⊂ (O_L). Along it, |B| is non-decreasing at every context. So each template's e = 1 − a/m is non-decreasing at every context, and so is its least over a type's contexts.

**Fidelity.**
- Rule 7(a) and note 38 §1's "repeated uses of a value ... survive decoding" hold for every ordered reading at every step, and fail for (S).
- Rule 7(b) asks that "the table of the player's alternatives implements exactly the registered production at its key, both directions". The compiler evaluates the production on each legal binding, and a wrong act sets the product it expresses. So the table implements the production on whatever domain the reading makes legal.
- Note 38 §1 checks "the port equations on all legal bindings". Legality is what is being decided, so these words do not fix the domain.
- Read instead as coverage of the production's whole input domain, 7(b) would require every port function, including unbounded lists at a `number*` port. Only (O) gives that, and its count is infinite. Note 102's answer says finiteness alone does not choose a variadic restriction (§9.2), and that the published convention must state the domain (§10).
- So under fidelity the ordered readings tie, or, under the coverage reading, none of them is admissible.

**Evidence, measured at the operating point.**
- **The measurement.** [`104-measurements/readings_eval.py`](104-measurements/readings_eval.py) runs `translate.py`'s candidates with binding alternatives counted (the wiring is `104-measurements/translate-bindings.patch`). It uses rule 8's declared law, and the counter extended to (H₃), (H⁻ₓ) and (H⁻_b). Results are in `readings_eval.json`. It covers eight readings: (H₂), (H₃), (H⁻), (H⁻ₓ), (H⁻_b), (H), (H*) and (H_D).
- **The selection ties.** Under all eight, the types stage selects the same template at every one of the 176 `ports` types.
- **The build's least e ties.** It is 0.5 under all eight. It is attained at 35 types. 29 of them have no `*` port (`add.decide_carry`, `ang.decide_inner`, …), and their e is 0.5 under all eight readings.
- **The result does not depend on the symmetries.** It is the same with the declared port symmetries (`104-measurements/port-symmetries.patch`, not yet on main) and without them, although the symmetries change 312 per-type values.
- **The readings not measured fall between measured ones or above the last.** (H*_r) lies between (H) and (H*) at every context, and (O_L) lies above (H_D). At the 29 types without a `*` port, (O_L) admits what (H) admits and (H*_r) lies between two readings that agree there, so their e stays 0.5, and the build's least e is 0.5 under every option.
- **So rule 11 ties across every ordered option.** Its later criteria (types given a drag, fewest carriers, the canonical code) read the selection, which is the same everywhere.
- **Per type, wider readings give higher e.** The selected e differs from (H⁻)'s at 14 types under (H₂), 7 under (H₃), 1 under (H⁻_b) and (H), 27 under (H*), and 35 under (H_D), and is never higher under a narrower reading. At the 45 `*` types it rises strictly with (O_L)'s L, without bound. As a per-type objective, evidence has no attained maximum.
- **Note 78's restriction would make them tie per type too.** Note 78 §7.2 restricts the ranking blind law to the type's range for responses, by a declared convention. Nothing restricts binding alternatives. If the same restriction were declared for them, the readings would tie per type as well, since no step uses a binding the narrowest reading lacks.

**The choice-left-open rule.** The readings differ in three things:
- |B| at 61 types, 1,278 contexts (`readings-differ`), and so the recorded per-type e, guess rate and `min_evidence`;
- the wrong acts a player can make, and the products they set (note 69 §4 rule 3);
- the space that G10's route search expands (note 69 §4 rule 5).

So there is no argument that the choice does not matter (reviews 15 and 16, F1). The senses in which it matters are these three. Neither sourced objective ranks the readings by them: fidelity ties, and evidence ties at the build and has no maximum per type. Note 102's answer had already said that evidence-first needs an optimum or a tie rule (§9.3), and there is neither.

**Verdict: A4's first exit.** Neither objective ranks the decision at the operating point. `procedure/ask.py set pick-reading A4` returns: "A4 exit: the objective does not rank this decision where the game runs. The pending decision is the objective for that regime: Claude's research note, restarted at A1. No ask." So no outside ask is built from this decision. A question about which ordered reading is "right" would hand the researchers a choice that no input ranks, which is note 102's failure (graded C).

## 5. Restarted at A1: the objective

**Decided.** By what objective a pick law's legal domain is fixed among domains that decode every step and tie on the build's evidence. Equivalently: how far an instrument's legal acts extend beyond the acts the content uses. The result lands in note 15 §7.18 rule 6 (what a published pick must state, and from what), then in §1's decision.

**Options, each with what the existing results give it.**

| Objective | Selects | What supports it | What it lacks |
|---|---|---|---|
| Content-sized: the fewest legal acts that decode every step over Θ | (H₂) | Grade 4's adopted conventions size the instrument to the content. A number board's detents are R_T (note 78 §7.3), and the number field's width is the bank's largest number (`TRANSLATE.md` §1). The multiple-choice literature that note 78 §7.2 cites finds that options nobody chooses add nothing | Note 78 §7.3 derives the board from locate time: padding adds search time and leaves the ranking e unchanged. For a pick the legal set does not change the gesture of the correct act, so that derivation does not transfer. The board and field are precedents, not a derivation here. Note 102's answer did not take up minimality ("It does not ... claim that H is uniquely optimal") |
| The production's domain, as far as finiteness allows | (H⁻ₓ) | Note 102's answer §10, exact-port clause: "Repeated IDs at different ports are permitted"; "each variadic port, if assigned the H convention, is an ordered list with pairwise distinct IDs" | The answer offers the clause as one of two "alternative amendments, not conclusions"; the H convention at variadic ports is conditional ("if assigned") |
| Largest evidence | none | Rule 8 and rule 11 | No maximum per type, and a tie at the build (§4) |
| One law across subjects | (O) | Book I's operand group (`book1-law`) | Infinite at the 45 `*` types without a length limit, and no limit has a source outside the traces (note 100 §2 item 4; note 102 res. §9.2) |

**A2 for this decision.** It has no objective input with a source. The vision line says what to do when a choice matters: let the sense in which it matters decide. The senses here are the wrong acts a player can make and the space the route search covers (§4). No governing text ranks a larger or a smaller set of either. Note 78 §7.2 settled the analogous question for responses by a declaration, adopted after six reviews. Note 100's declaration of (H⁻) failed review because nothing sourced it.

This is A2's exit: "a row with no source is itself a pending decision". By CLAUDE.md, "How to settle an open question", it is research, not a question for Anthony.

## 6. Where this leaves the work

- **Note 100 is parked on this note.** §2 item 3 (a binding is a port function up to the declared port symmetries) and §2 item 4's set-against-ordered measurement stand as evidence: reviews 15 and 16 found the figures reproduce and the direction holds. Its declaration of (H⁻) is withdrawn. The counter (`bindings.py`, all five named readings) stays off the pipeline's path.
- **The status quo keeps running.** (S) stays the pick, and the cost in §1 stays reported (`refusal-reported`). No decision about ordered is entered until a reading can be published with it, because an ordered pick with no reading cannot run.
- **What is still to do here:**
  1. A literature search for an objective that ranks how far a response format's legal acts extend beyond the acts the task uses. The candidates are constraint as error prevention against construct-irrelevant variance, and nonfunctional options in selected-response formats.
  2. Exhaustive decoding over Θ in place of the sample above. The certify stage enumerates Θ, and could record each type's largest carrier reuse beside `results`.

  If either one sources an objective, the decision of §1 is rebuilt from A1 with that objective as its input row. If the derivation then decides, the result is recorded here. If a comparison stays unseparated, a well-defined question goes to the researchers by `procedure/ask.py`.
