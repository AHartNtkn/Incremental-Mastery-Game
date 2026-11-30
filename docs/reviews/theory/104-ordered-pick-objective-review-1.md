# Theory review 1 of note 104: what ranks the readings of an ordered pick (round 1, reader A)

- **Reviewer:** thread "Review note 104 round 1 (reviewer A)", reader A of round 1 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading (note 97, GG). Numbered 1, the first review of note 104 (reviews are
  numbered per note; reader A takes the odd number, as in note 100's rounds 7 to 9). Reader B of this
  round, working in parallel, takes 2.
- **Not read:** reader B's review. None was on main when I started (`origin/main` at `df70db8d`).
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at `df70db8d`, its
  measurements (`104-measurements/`), and the same commit's change to
  [note 100](../../theory/100-binding-counts-grade4-resolution.md) (parked) and the theory index rows.
- **Checked against:**
  - `docs/research-asks.md` A1 to A4 (and A2's and A4's exits), `procedure/ask.py`;
  - note 15 §7.18 rules 6 to 11, with note 78's amendment (ii) to rule 11;
  - the resolution of problem 38 §3 (T3) and §5;
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" and note 25 C3;
  - brainstorm 08 §5 (governing for interfaces by CLAUDE.md's task table);
  - note 102 res. §§9.2, 9.3, 10;
  - decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction";
  - `content/grade4/TRANSLATE.md` §1; `procedure/construct.py` (`joint_best`, `select`);
  - CLAUDE.md rules 1, 2, 12 and "Repo conventions" (no two live versions);
  - reviews 15 and 16 of note 100, whose findings note 104 answers.
- **Method:**
  - I reran [`104-measurements/readings_eval.py`](../../theory/104-measurements/readings_eval.py)
    (with and without the declared symmetries) and
    [`104-measurements/theta_repeats.py`](../../theory/104-measurements/theta_repeats.py) at 3,000
    draws, in a scratch tree of `df70db8d` with both patches applied.
  - I checked the evidence claims against the selection function and the stored record with
    [`104-ordered-pick-objective-review-1-check.py`](104-ordered-pick-objective-review-1-check.py)
    (same directory; run as its docstring says). It adds (O_L) at L = 100 and 1,000.
  - I searched `decisions.md`, note 15 §7.18, note 38 and the interface rows of CLAUDE.md's task
    table for "menu", "foil", "error", "mistake", "wrong", "plausible".

## Question

Does note 104 follow `docs/research-asks.md` exactly and take the exits its text gives, do its
claims and figures hold, and is note 100's parked state consistent with the governing documents?
The note claims:
- the construction for the ordered reading stops at A4's first exit: fidelity ties, and evidence
  ties at the build and has no maximum per type (§4);
- restarted at A1, the decision is the objective, and A2 exits because no objective input has a
  source, so it is Claude's research, not an ask (§5);
- note 100 is parked: (H⁻) withdrawn, the set-against-ordered measurement kept, and (S) runs with
  its cost reported (§6).

## Verdict

Not accepted (F1 to F5 on the question; S1 to S3 are minor and side).

## Findings on the question

**F1. The A2 exit of §5 rests on "no objective input with a source" and "No governing text ranks a
larger or a smaller set of either". Adopted text that bears directly on which wrong acts to offer
is not in the input table, not quoted, and not argued away.**

- **Decision 2026-11-24 "Rules for composed skill tests (theory/25)"**, adopted as build rules:
  "**Menus:** keep one option per required detector (or both ends of each required confusable
  pair), then pick among feasible menus by information minus search price." Note 25 C3 is its
  source: (a) rank menus by expected information I_T(M) under a menu-conditioned response channel,
  minus λ·C(M) for search; (b) "Keep at least one active representative per required detector." The
  legal bindings are the player's alternatives at a choice site (rule 7(b)'s "table of the player's
  alternatives"; note 69 §3 makes the binding a skill), so the readings are menus of wrong acts.
  `audit-research-vs-workflow.md` lists C3 as adopted and not built; nothing supersedes it.
- **The resolution of problem 38 §3 (T3)**, the text §7.18 rule 6 is taken from: "Publish the
  canvas bounds, option vocabulary, **error model**, response law … before generating candidates";
  "Enumerate legitimate response values or action witnesses, **including modelled mistakes**"; and,
  among the checks, "An offer that restricts required alternatives … fails". Grade 4 publishes an
  error model (`TRANSLATE.md` §1: "Any legal response of the template"), which says nothing on
  bindings. So which wrong bindings are legal is, by the resolution's own words, the error model's
  extent, a published convention with a named slot. The note's `offers` row cites rule 6 but not its
  error-model clause.
- **Brainstorm 08 §5**, rubric item 3: "Every plausible error can be made". CLAUDE.md's task table
  names brainstorm 08 §§2–5 as governing for interfaces.
- These are about exactly the senses §4 finds the choice matters in ("the wrong acts a player can
  make"). A4 says: "Writing 'nothing says whether' needs that quotation and the reason it does not
  decide." §5 writes "No governing text ranks …" with no quotation. The search terms (§2) did not
  include "menu", "error" or "mistake", and C3's decision contains none of the searched terms, which
  is why the search missed it.
- What they give is not obvious, so the A2 exit is not established either way:
  - C3(a) with no search price has, by its own text, "only a supremum without a size or price
    constraint". That would agree with §4's "no attained maximum". With a price it has a maximum, and
    the price and channel become the open input rows.
  - C3(b) could separate readings. If one carrier used twice in a `*` list (a tile counted twice) is
    a required confusable pair, readings without repetition in `*` lists drop one end. Which detectors
    are required is an input the note would have to source.
  - The resolution's "modelled mistakes" moves the question from "what objective" to "what error
    model grade 4 publishes", which has a slot and a source requirement (rule 12, sourced conventions).
- So the restarted decision's A2 has a sourced objective (C3) whose parameters may be the open rows,
  a narrower and differently aimed research item than §6's literature search for an objective. The
  project already adopted an answer to "nonfunctional options in selected-response formats".
- **For a pass:** enter these rows in A2 (for §1's decision and for §5's), quote each, and derive
  what it gives each option at the operating point. Then take the exit that derivation gives: an A2
  exit on C3's unsourced parameters or on the error model, a separation, or a tie with the reason the
  texts do not decide.

**F2. §4's evidence derivation states rule 11 and its measurement wrongly. The tie it reports
holds, but not for the reasons given.**

- **The law.** "Rule 11 ranks builds by their least e" with "rule 8's declared law" (§2 `evidence`
  row, §4). Rule 11 as amended by note 78 (ii) counts "largest minimum of e_h" under the blind law
  uniform on the template's responses in R_T where |R_T| ≥ 2. `joint_best` reads that ranking e
  (`_e(c)`, key `e`), and the declared law only for feasibility. In the stored record the build's
  least ranking e is **0**, at `card.largest_left` and `card.smallest_left` (card-drop, a `one`
  law), not 0.5. 0.5 is the least of rule 8's e (`min_evidence`).
- **The order.** "Its later criteria (types given a drag, fewest carriers, the canonical code)". In
  rule 11, "most distinct original target types assigned a drag" comes *before* the least e.
- **The selection.** "Under all eight, the types stage selects the same template". `readings_eval.py`
  does not run the types stage (`record.py` → `construct.select`). It picks per type the drag of
  largest declared e, else the largest e, with no carrier or code criterion and no note 80 rule 6.
  CLAUDE.md rule 12 has the selected template computed by the one function that implements its rule.
- **What does hold (my check).** Over the bank's contexts, rule 8's feasible set is identical at
  every type under all eight readings, and under (O_100) and (O_1000). Per template, e never falls
  along the nesting, so (H*_r) is sandwiched between (H) and (H*), which agree. `joint_best` filters
  drags by feasibility, then by the bottleneck e*. e* is fixed by non-`ports` types: 0 on the ranking
  law in the record, 0.5 on the declared law, where the tied sets also agree. Then come carriers and
  code. So the selection, and both least e's, are the same under every ordered option. The A4 tie
  stands. The text that derives it does not.
- **For a pass:** state the evidence objective as rule 11 states it (ranking law, its place in the
  order), and derive the tie from the selection function, or from the feasibility and bottleneck
  argument above, not from a stand-in picker.

**F3. The status quo's cost is not reported where `refusal-reported` puts it, and the translate
stage does not run (S).**

- §1: "(S) … is what the renderer and the translate stage run now", and "the cost of leaving the
  decision open is stated, not hidden: 119 families and 142.833 of the bank's 154 weight refused".
  §6: "the cost in §1 stays reported (`refusal-reported`)".
- The decision cited for `refusal-reported` is about the record. check.py's translate stage
  reproduces `refused: {types, families, lost_mass}` in `translation.json`. The stored record
  refuses **5 families, lost mass 1.917** (`cnt.choose`, `fac.pick_side`). None of the 119 is there.
- That is because the translate stage does not test rule 7(a) decodability under any pick law. Note
  100 §4: "The record counts responses only, no bindings." So the running build delivers those
  families as covered, and the renderer cannot commit their steps (note 100 §4: (S) cannot commit
  the 147 repeated-carrier steps, and 1,142 + 435 are undecodable under every decoder tried). The
  cost is stated in a theory note. The build does not report it, and note 102 res. §10's "Any actual
  rule-7(d) refusal must be reported with its lost weight" is not met by the running pipeline.
- **For a pass:** describe the status quo as it runs: the record counts no bindings and tests no
  pick decodability, and the renderer picks a set. Either state that the 119 families' items are
  delivered uncommittable, as a known defect of the parked state with its weight, or say where the
  record will report them, and hand that on to the translate stage.

**F4. Note 100's parked text still declares (H⁻) outside the withdrawn paragraph. Two live versions
remain.**

- The banner withdraws "this paragraph" of §2 item 4. Live text elsewhere still states the
  declaration:
  - §2's closing paragraph: "Item 4 … declares (H⁻) as grade 4's ordered reading, a convention that
    takes effect only if the five readings agree";
  - §3: "B the legal bindings under §2 item 4's declared reading (H⁻)";
  - §5: "the conventions publish (H⁻) in the law's text"; "`tools/bindings.py` counts (H⁻) …".
- `tools/bindings.py` still documents `"H-"` as "the declared one", and it is the default `law`.
- CLAUDE.md, "Repo conventions": "strike or banner the old text with a pointer in the same commit.
  Never leave two live versions."
- **For a pass:** banner or strike each of these passages with the pointer to note 104 (and hand the
  docstring and default on to the counter's tool).

**F5. The restart at A1 (§5) is not a complete decision record, and §4 omits a required part.**

- A1's output states "the **status quo**, the option that runs now and keeps running if nothing is
  learned". §5's record has what is decided, where it lands and the options, but no status quo. Its
  no-decision outcome is the one §6 describes ((S) keeps running, no objective adopted), so the gap is
  in the record, not in the plan. But A2's exit sends the work back to "return only when it has a
  source", and a later A6 maps "not determined" to A1's status quo. It must be written down.
- A4's output includes "the **free guarantee**, meaning what every option attains by these
  derivations alone". §4 has the material ("What the readings share") but does not state the
  guarantee. Every ordered option decodes every stored step, refuses nothing beyond the shared 1.917,
  and has build least e 0.5 under rule 8's law.
- **For a pass:** add the status quo to §5's record and state §4's free guarantee.

## Checked (holds)

- **The exit sequence is the procedure's.** A4's first exit is "The objective is infinite, or ties,
  for every option at the operating point … restarted at A1, and no ask is sent from here". Fidelity
  ties under rule 7(a)/(b) as read, and is infinite (only (O)) under the coverage reading. Evidence
  ties at the build (F2's corrected argument). So the first exit, not the third, is right *on the
  inputs §2 lists*. F1 is about the inputs. A2's exit for the restart ("a row with no source is itself
  a pending decision … Settle it first, by 'How to settle an open question'") correctly sends an
  unsourced objective to research and not to Anthony.
- **The figures reproduce.**
  - `readings_eval.py`, with and without symmetries: build least (declared) e 0.5 under all eight
    readings; attained at 35 types, 29 with no `*` port; selected e differs from (H⁻)'s at 14, 7, 0,
    0, 1, 1, 27 and 35 types for (H₂), (H₃), (H⁻), (H⁻ₓ), (H⁻_b), (H), (H*) and (H_D); 312 selected
    values change with the symmetries. All as §4 and `readings_eval.json` say.
  - `theta_repeats.py` at 3,000 draws reproduces `theta_repeats.json` exactly: 301,698 instances,
    7,531,996 steps, 22,302 draws not solved (in a spot check of 300 draws per family, every
    failure is a `NoneType` TypeError, a draw with no instance), `fixed_max` 2 at 253,576 steps in the four bank
    types, and no `repeat_star`, `repeat_bounded` or `repeat_cross`.
  - "e only rises along the nesting": no template value falls along any link, including (H_D) to
    (O_100) and (O_1000).
- **Note 102's quotations** (§9.2 "Finiteness alone does not choose the restriction"; §9.3 "an
  actual optimum or a tie rule"; §10 "alternative amendments, not conclusions"; "Repeated IDs at
  different ports are permitted"; "if assigned the H convention"; "It does not … claim that H is
  uniquely optimal") are accurate.
- **Reviews 15 and 16 are answered** as far as note 100's ordered declaration goes: it is withdrawn,
  the readings between are in the option set and evaluated or bounded by the nesting (review 15 F2,
  review 16 F2), and the A4 exit replaces the declaration (review 15 F3). The senses in which the
  choice matters are now named (review 15 F1, review 16 F1). F1 above is about what then ranks them.
- **Parking is the right state for note 100.** Its index row, status line and the withdrawn
  paragraph point at note 104, and the set-against-ordered measurement stands on reviews 15 and 16's
  reproductions (subject to F3 and F4).

## Minor (side)

- **S1.** "`procedure/ask.py set pick-reading A4` returns …": no `docs/ask-drafts/pick-reading.json`
  is committed, so A1 to A4's trail can't be reproduced. The tool saves the draft even at A4's exit,
  and other A4-exit notes kept theirs (`carrier-per-act`, `lesson-refusal-cap`,
  `regime-l-terminal-value`). The returned message echoes the verdict the author set, so it is not
  evidence that the exit applies.
- **S2.** "the types stage selects the same template at every one of the 176 `ports` types":
  `readings_eval.py` covers all 190 types (189 have a `ports`-law candidate). The 176 is note 100's
  count of types with `ports`-law steps. Say which set the statement is about.
- **S3.** §5's table labels (H⁻ₓ) "The production's domain, as far as finiteness allows". Note 102's
  exact-port clause is offered as one of two amendments, not derived from finiteness, and §9.2 says
  finiteness alone does not choose a variadic restriction. The label should say "note 102's
  exact-port clause".

## Handed on

- `translate` (grade 4): the record does not test rule 7(a) decodability under the published pick
  law, so families the set pick cannot commit are delivered and not refused (F3). Separately,
  `tools/bindings.py` names (H⁻) "the declared one" and defaults to it (F4).
