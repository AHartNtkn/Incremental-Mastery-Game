# Theory review 3 of note 104: what ranks the readings of an ordered pick (round 2, reader A)

- **Reviewer:** thread "Review note 104 round 2 (reviewer A)", reader A of round 2 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading (note 97, GG). Numbered 3: reviews are numbered per note, and reader A
  takes the first number of a round (reviews 1 and 2 were round 1). Reader B of this round, working
  in parallel, takes 4.
- **Not read:** reader B's review of this round (review 4). None was on main when I started
  (`origin/main` at `a65a04ef`); it landed while this one was being committed, and I did not open it.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at `60ed8eef`
  (round 2) with the side fix `4a26cae1` (index row); that commit's drafts
  `docs/ask-drafts/pick-set-or-ordered.json`, `pick-fixed-ports.json`, `pick-star-ports.json` and
  `pick-reading.json`; its change to [note 100](../../theory/100-binding-counts-grade4-resolution.md)
  and to `content/grade4/procedure/tools/bindings.py`.
- **Checked against:**
  - `docs/research-asks.md` A1 to A4 (A2's exit, A4's three exits, the free guarantee) and
    `procedure/ask.py`;
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" and note 25 C3 (a) to (d);
  - the resolution of problem 38 §3 (the error model, "Use all eligible error slots" and its
    paragraph);
  - brainstorm 08 §5, rubric item 3;
  - note 78 §§6, 7.2, 7.3 and rules 4 and 5; note 80 rule 6 as published in `TRANSLATE.md` §1;
  - note 99 (status and options); note 100 (parked state); note 102 res. §§9.2, 10;
  - note 69 §4 rules 1 to 4; note 15 §7.18 rules 6 to 11;
  - `content/grade4/TRANSLATE.md` §1; `interfaces/src/render/ItemView.tsx` (the running pick);
  - CLAUDE.md rules 1, 2, 11, 12, 13 and "Repo conventions" (no two live versions);
  - decision 2026-11-26 "Review findings are measured defects, and behaviour-preserving changes need
    no review round" (W1);
  - reviews 1 and 2 of note 104, finding by finding.
- **Method:**
  - In a scratch tree of `4a26cae1` with both `104-measurements` patches applied, I reran
    `readings_eval.py` with and without the declared symmetries, `theta_repeats.py 3000`, and
    `100-measurements/pick_orders.py` with `fallback_s.py`.
  - I replayed each committed draft through the tool: `ask.py new`, then `ask.py set` of its stored
    A1 to A4 in order, and compared the result with the committed draft.
  - I measured what the note's §4 step 5 and §1 claim about the readings' legal-binding counts with
    [`104-ordered-pick-objective-review-3-check.py`](104-ordered-pick-objective-review-3-check.py)
    (same directory; run as its docstring says).
  - I read the renderer's pick (`ItemView.tsx`, `sameSet`, the click handler and the commit filter)
    against §6's account of what runs.

## Question

Does round 2 resolve every round-1 finding, follow the research-asks construction exactly, and
apply its exits correctly; do its claims and figures hold; and is note 100's parked state consistent?
Round 2 claims:
- set against ordered is separated by fidelity (A4's second exit): ordered (§3);
- at single-input and bounded ports, the adopted menus rule separates the readings (equal search
  price, information strictly increasing in the menu): every sort-respecting port function is legal,
  and a multi-input port may take a carrier bound at a single-input port (§4);
- at `*` ports the menus rule has only a supremum (A4's first exit); (H) is the status quo; the size
  bound has no source (A2's exit), so it is research (§5);
- the running state's cost is stated and its fix handed on; note 100's (H⁻) is struck (§6).

## Verdict

Not accepted (F1 to F5 on the question; S1 to S3 are minor and side).

## Findings on the question

**F1. §4's separation is false for one pair of its options: (H⁻ₓ) has the same legal bindings as
(H⁻), and (H⁻_b) the same as (H), at every display grade 4 can show. The clause "A multi-input port
may take a carrier bound at a single-input port" is not derived.**

- §4 step 5: "Every narrower reading is strictly below it at some bank context and above it
  nowhere." The draft's A4 says the same of each option, (H-b) included ("Its legal-binding count is
  below (H)'s at some context of the bank"), and its derivation ends "every narrower reading is
  strictly below it at some bank context".
- Check 1, over the 5,329 bank commit contexts of the 176 `ports` types: (H⁻_b) and (H) differ at
  **0** contexts, and (H⁻) and (H⁻ₓ) at **0**. (H⁻)/(H) differ at 1 type, 4 contexts
  (`cnt.decide_keep`), and that difference is all bounded repetition, the part (H⁻_b) already has.
  The other figures the note gives reproduce (17, 8, 44 types; 1,040 and 1,033 contexts).
- The reason is structural, not a property of the bank. Check 2: no port signature of grade 4's
  productions has a single-input port and a multi-input port of the same sort. A carrier bound at a
  single-input port can be taken by a multi-input port only if their sorts agree, and (H) admits only
  sort-respecting functions. So the cross-reuse clause adds no legal binding at any display, in the
  bank or in Θ. The bank row's "No step … reuses one across a single-input and a multi-input port"
  (and pick_orders' "125 mixed steps, 0 cross repeats") holds for the same reason, vacuously.
- What this changes: the menus rule ranks (H⁻_b) and (H) equal everywhere, so it does not decide
  the cross-reuse clause; on grade 4 the clause is moot, not "separated". The published reading at
  single-input and bounded ports is unaffected (the two options are the same set). But the stated
  derivation and the draft's A4 evaluations are false for this pair, and §1's table presents (H⁻ₓ)
  and (H⁻_b) as options that differ from their neighbours.
- **For a pass:** state that (H⁻ₓ) = (H⁻) and (H⁻_b) = (H) on grade 4 because no signature mixes
  single- and multi-input ports of one sort, correct step 5 and the draft's evaluations, and either
  drop the cross-reuse clause from §4's decision or say that it is published with no effect on grade
  4 and on what ground.

**F2. §4 step 2 ("Search price is the same under every reading") is a model input of the menus rule
with no A2 row and no source, and the source's own worked example prices per option.**

- The menus rule ranks by "information minus search price"; the decision depends on how C(M)
  varies across readings as much as on how I_T(M) does. research-asks.md A2: "one row per thing the
  decision depends on, each with its value and its source"; "a row with no source is itself a
  pending decision". The input table (§2 and all three drafts' A2) has no price row. Step 2 argues it
  in one sentence ("A pick searches the display's carriers. No reading changes what is shown").
- The argument is not the source's. Note 25 C3(c)'s computed example uses "a linear price k per
  option", and C3(a) subtracts λ·C(M) "for priced search cost" over the menu M. With legal bindings
  as the menu's options (§4 step 3 takes m = |B| × responses), a per-option price grows with |B|, and
  the comparison would depend on k against the information gain, as C3(c)'s "k > I_3 − I_2" shows.
- The project does have a sourced price model that would give step 2: note 80 rule 6 as published in
  `TRANSLATE.md` §1 ("Drag against drag": "the lower worst-case count of inspected items (carriers
  plus values)") and note 78 §4's locate time, both counted on what is displayed. Under them the
  price is the same for every reading. The A2 search terms (§2) do not include "price", "locate",
  "inspect" or "gesture", which is why neither was found.
- **For a pass:** enter the price as an A2 model row with its source (note 80 rule 6 / note 78 §4,
  as `TRANSLATE.md` §1 publishes them), quote what it counts, and derive step 2 from that text; or,
  if the per-option price of C3(c) is held to apply, take the exit that gives.

**F3. §6 describes the running cost wrongly: the 1,142 + 435 steps can be committed in the renderer
as it stands; what fails is that a reordered pick commits the trace's step.**

- §6: "the items of the 119 families whose steps (S) cannot decode are delivered as if covered.
  Their steps cannot be committed in the renderer as it stands: 1,142 + 435 bank steps".
- `ItemView.tsx`: grade 4 has no law that drops among operands (`translation.json`: none), so
  `ordered` is false, a click toggles a carrier in or out of `picked`, and the commit is the offer
  whose operands are `sameSet` as the pick ("The commit is the offer whose step's operands are
  exactly the picked carriers"). A pick of the right carriers in any order therefore commits the
  trace's step. Only a step that needs one carrier twice (the 147 `repeat_fixed` steps) cannot be
  committed, because the toggle cannot hold a carrier twice; note 100 §4 says exactly that.
- So at the 1,142 + 435 steps the defect of the running state is the other direction of rule 7(b):
  the item credits a reordered binding as the trace's step, and at 679 of them (`inv_fixed_changes`)
  that binding is, by the production, another result. That is a wrong act scored correct, which the
  statement "cannot be committed" hides. Review 1 F3 and review 2 F3 asked that the status quo be
  described as it runs; the description is now explicit but not accurate.
- **For a pass:** say what runs: at the 147 repeat steps the step cannot be committed; at the
  1,142 + 435 steps any order of the right carriers is accepted as the trace's step, and at 679 that
  credits an act the production reads as another result. Keep the weight figures.

**F4. Note 100's status line now states both the round-1 and the round-2 account of note 104.**

- The inserted parenthetical: "note 104 round 2 decides the pick ordered and every port function at
  single-input and bounded ports by the adopted menus rule, with (H) at `*` lists pending a size
  bound". The same line, live and unstruck, goes on: "The research-asks construction for the ordered
  reading stops at A4's first exit, so the reading waits on the objective note 104 researches". In
  round 2 the construction stops at A4's second exit for §§3–4, and at the first only for `*` lists;
  no objective is being researched.
- The theory index row of note 100 likewise says "the ordered reading waits on note 104's objective".
- CLAUDE.md, "Repo conventions": "Never leave two live versions." (Reviews 1 F4 and 2 F5 were about
  the (H⁻) declaration; those passages are struck, and that part is resolved.)
- **For a pass:** strike or rewrite the round-1 sentence of note 100's status line and its index row
  to say what note 104 round 2 does, and say "decides when it passes review", as note 104 §§3–4 do,
  not "decides".

**F5. The restart of §5 (the size bound) has no draft, so its A1 record and A2 exit were not built
by the tool. Review 2's process note asked for it.**

- Review 2: "§5's restart has no draft either. Commit the draft (rerun A1 to A4 if it is gone) and
  cite it." Round 2 commits drafts for the three parts and for round 1's single draft, and all four
  replay through `ask.py set` to the committed drafts and the verdicts the note states. The
  restarted decision of §5 ("the size bound on a `*` port's menu", its options and status quo) is
  written by hand in the note; no draft holds it.
- CLAUDE.md rule 13: research asks are built with `procedure/ask.py`; rule 11: "Build an ask by steps
  A1–A9, each producing the artefact the next one reads". `ask.py set <slug> A1` stores the record,
  and A2's refusal on the unsourced rows is the tool's own statement of the exit. Without it the
  record of the restart is the note's prose only (the same gap theory review 1 of note 105, F5, names
  for A2 exits).
- **For a pass:** build the restart's A1 with the tool, run A2 to its refusal, commit the draft and
  cite it, or say why an A2 exit keeps no draft.

## Round-1 findings, one by one

| Finding | Resolved? |
|---|---|
| Review 1 F1 (menus rule, error model, rubric missing from A2) | Yes. The rows are entered, quoted and used. F2 above is a further missing row of the same rule. |
| Review 1 F2 (rule 11's law, order and stand-in picker) | Yes. The evidence row states rule 11 as note 78 amends it; rule 11's ranking e is set aside with the reason (note 99 open); the selection claim rests on the joint selection's order. |
| Review 1 F3, review 2 F3 (status quo's cost not what runs) | In part. §6 now says the record counts no bindings and tests no pick decodability, and hands the fix on. Its account of the renderer is wrong (F3). |
| Review 1 F4, review 2 F5 ((H⁻) live in note 100 and `bindings.py`) | Yes for (H⁻): §2's close, §3, the landing list and the docstring are struck or rewritten, and `count` has no default. F4 is a new two-version line in the status. |
| Review 1 F5 (restart's status quo; §4's free guarantee) | Yes. §5's restart has a status quo; §§3, 4 and 5 state free guarantees. |
| Review 2 F1 (evidence tie under the wrong law; A2 stop) | Yes. Rule 11's ranking e is no longer the objective, and the note says why. |
| Review 2 F2 ((S) separated, A4 first exit misapplied) | Yes. The decision is split; set against ordered takes the second exit. |
| Review 2 F4 ((H₂¹) missing; content-sized does not select (H₂)) | Yes. (H₂¹) is an option; the content-sized limit is discussed in §5's A2 exit. |
| Review 2 process note (A4 drafts not committed) | In part: the three parts' drafts are committed and reproduce; the restart has none (F5). |
| Review 1 S1–S3, review 2 S1–S3 | Yes: the draft is committed; the 176/190 count is not restated; (H⁻ₓ) is no longer labelled "the production's domain"; "no largest finite member" replaces "unbounded"; the joint-selection argument is given by reference; the 22,302 dropped draws are explained. |

## Checked (holds)

- **The figures reproduce.**
  - `pick_orders.py` and `fallback_s.py`: 5,329 steps; 1,142 `inv_fixed` and 435 `inv_variadic`;
    679 `inv_fixed_changes`; 147 `repeat_fixed`; (S) refuses 119 families net, 142.833 of 154, beyond
    1.917.
  - `readings_eval.py`, with and without symmetries: build least (rule 8) e 0.5 under all eight
    readings; types with another selected e than (H⁻): 14, 7, 0, 0, 1, 1, 27, 35; no type selects
    another template.
  - `theta_repeats.py 3000` reproduces `theta_repeats.json` exactly (301,698 instances, 22,302 draws
    with no instance, `fixed_max` 2 at 253,576 steps in four types, no repeat in a `*` or bounded port).
  - `readings-differ`: 61 types and 1,278 contexts; (H)/(H*) 44 and 1,040; (H₂)/(H⁻) 17;
    (H⁻)/(H) 1 (check 1).
- **The drafts are the tool's.** Each of the four drafts replays through `ask.py set` A1 to A4 to an
  identical draft, and the tool's A4 messages are the exits the note states: second exit for
  `pick-set-or-ordered` and `pick-fixed-ports`, first exit for `pick-star-ports` (and round 1's
  `pick-reading`).
- **§3 is A4's second exit, correctly applied.** (S) fails rule 7(a) and note 38 §1 at 1,142 + 435
  steps; every ordered option meets them on the bank and on the Θ sample.
- **The menus rule's direction does not rest on note 99's open question.** Every option note 99
  lists counts binding alternatives multiplicatively (rule 8's law by note 69 §4 rule 4; rule 4's law
  "over (binding, response in R_T) pairs"), and a is the same under every ordered reading (review 2).
  So the guess rate a/m falls, and C3(c)'s information rises, wherever |B| rises, under either law.
  The note uses rule 6's declared laws; it could say that the ranking law gives the same direction.
- **Quotations** of the menus decision, C3(a) to (c), note 38 §3, brainstorm 08 §5 item 3, note 102
  §§9.2 and 10 and note 78 §7.2 are accurate, except S1.
- **§5's exits.** With no size or price constraint, C3(a)'s grammar of `*` lists has no attained
  maximum under the declared laws, so no option attains the objective; the restarted decision's
  inputs have no sourced value, and A2's exit sends it to research, not to Anthony (CLAUDE.md rule 2).
  Rule 1 of note 69 §4 does exclude a limit read off the traces.

## Minor (side)

- **S1.** §2's `menus` row quotes C3(a) as "may [be] only a supremum". The source reads "may have
  only a supremum without a size or price constraint". Quote it as written.
- **S2.** §5's free guarantee: "It holds for (O_L) because the 29 types that attain 0.5 have no `*`
  port." On the record 35 types attain 0.5, 29 of them with no `*` port (review 1). The argument
  needs the 29 (they stay at 0.5 while the others only rise); say "the 29 of the types at 0.5 that
  have no `*` port".
- **S3.** `bindings.py` now refuses a call with no reading, but the wiring it points to
  (`104-measurements/translate-bindings.patch`, and the project folder's
  `patches/grade4/translate-bindings.patch`) calls `BI.count(rule, ctx["bind"]["sorts"])` with none,
  so applying the kept wiring as it stands stops at the first `ports` context.
  `readings_eval.py` is unaffected (it passes the reading). Handed on with §6's fix.

## Handed on

- `translate` (grade 4): with §6's fix, the kept wiring must pass the published reading to
  `bindings.count` (S3); and the running set pick credits reordered picks at 1,142 + 435 bank steps,
  679 of them with another result by the production (F3).
