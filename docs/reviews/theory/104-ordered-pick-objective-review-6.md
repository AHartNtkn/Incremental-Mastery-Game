# Theory review 6 of note 104: what ranks the readings of an ordered pick (round 3, reader B)

- **Reviewer:** thread "Review note 104 round 3 (reviewer B)", reader B of round 3 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading. Numbered 6: reader A of a round takes the odd number and reader B the
  even one (round 1 was reviews 1 and 2, round 2 reviews 3 and 4), so reader A of this round takes 5.
- **Not read:** reader A's review of this round (review 5). I did not look for it before recording
  this.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at `39e78822`
  (round 3) with the side fix `fbd6eacb` (index rows), merged at `b5c1445e`; the same commit's
  drafts `docs/ask-drafts/pick-fixed-ports.json`, `pick-star-ports.json`, the new
  `pick-star-size-bound.json`, and the unchanged `pick-set-or-ordered.json` and `pick-reading.json`;
  its change to [note 100](../../theory/100-binding-counts-grade4-resolution.md) (status line, §2 item
  4 banner) and the theory index rows of notes 100 and 104.
- **Checked against:**
  - `docs/research-asks.md` A1 to A4 (A1's status quo, A2's rows and exit, A4's quotation rule and
    its three exits, the free guarantee) and `procedure/ask.py`;
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus) and note 25 C3 (a)–(c),
    with the question it answers (note 23 C3);
  - note 80 §3.1 and rule 6 as `content/grade4/TRANSLATE.md` §1 publishes it ("Drag against drag");
    note 78 §§2–4, 7.3; the durations box (`content/grade4/procedure/durations.json`,
    `procedure/durations.py`) that note 80 §3.1 prices by;
  - the resolution of problem 38 §§1, 3; note 99 (status); note 100 (parked state); note 102 res.
    §§9.2, 10; note 69 §4; note 15 §7.18 rules 6–11;
  - `interfaces/src/render/ItemView.tsx` (the running pick);
  - CLAUDE.md rules 1, 2, 3, 9–13 and "Never leave two live versions"; decision 2026-11-26 "Review
    findings are measured defects, and behaviour-preserving changes need no review round" (W1);
  - every finding of reviews 1 to 4 of note 104.
- **Method:**
  - In a scratch tree of `b5c1445e` with both `104-measurements` patches applied I reran
    `100-measurements/pick_orders.py` and `fallback_s.py`, `104-measurements/readings_eval.py` with
    and without the declared symmetries, review 4's check (`104-ordered-pick-objective-review-4-check.py`)
    and `theta_repeats.py 3000`.
  - I replayed every step of all five drafts through `procedure/ask.py new` and `set` and compared the
    result with the committed draft.
  - I measured what the drafts' A4 records and §5's free guarantee say with
    [`104-ordered-pick-objective-review-6-check.py`](104-ordered-pick-objective-review-6-check.py)
    (same directory; run as its docstring says).
  - I read the renderer's pick (`sameSet`, the toggle, `ordered`) against §6, and the durations
    box's `extra_options` term against the `price` row.

## Question

Does round 3 resolve every finding of reviews 1 to 4, follow `research-asks.md` exactly and apply
its exits correctly, and do its claims, figures and drafts hold? Round 3 claims:
- set or ordered is separated by fidelity (A4's second exit): ordered (§3);
- at single-input and bounded ports the menus rule, with the search price sourced from note 80 rule
  6 and note 78 as an A2 row, separates the options: every sort-respecting port function is legal;
  (H⁻ₓ) = (H⁻) and (H⁻_b) = (H) on grade 4, so the cross-reuse clause is dropped (§4);
- at `*` ports the menus rule has only a supremum (A4's first exit); A1's status quo there is (S);
  the size bound restarted at A1 has no source (A2's exit, draft committed); (H) runs meanwhile as an
  undecided interim with its stated cost (§5);
- the running state is described as it runs and the fix handed on; note 100 says "proposes" (§6).

## Verdict

Not accepted (F1 to F3 on the question; S1 to S4 are minor and side).

## Findings on the question

**F1. §5 gives two accounts of what runs at a `*` port once §§3–4 are entered. The restart's
status quo, in the note and in its committed A1, says (S) keeps running there because "the ordered
law cannot run at `*` ports" without a bound. The interim paragraph, §3's decision and §6's fix say
(H) runs there. The premise is false: (H), (H*) and (H_D) are finite grammars.**

- §5's restart: "**Options:** no bound (status quo: none is published, and the ordered law cannot run
  at `*` ports without one, so (S) keeps running there)". The draft
  `pick-star-size-bound.json` A1 stores the same status quo: "No bound: none is published, the ordered
  law cannot run at '*' ports, and (S) keeps running there (status quo)" (check, part 1).
- The same section, a paragraph later: "§§3–4 cannot take effect without some `*` clause … The
  interim is (H): distinct carriers, length at most n_s." §3: "The published law is then (H), with its
  `*` clause marked undecided." §6 step 2: "Publish (H) as the `ports` law … its `*` clause marked as
  §5's undecided interim".
- A1: the status quo is "the option that runs now and keeps running if nothing is learned". The note
  enters the interim with §§3–4, unconditionally. If nothing is learned about the bound, what keeps
  running at `*` ports is the interim (H), not (S). The restart's record therefore names an option
  that, by the note's own §3 and §6, does not keep running.
- "The ordered law cannot run at `*` ports without [a bound]" is false. §1 defines (H) with lists of
  "length at most n_s", (H*) "length at most n_s" and (H_D) "length at most the display's carriers",
  each a finite set at every context; `readings_eval.py` runs all three on the bank (rule 8 least e 0.5
  under each, reproduced). A bound is pending because the menus rule has no maximum over the family
  that includes (O_L) (§5's own derivation), not because the law cannot run. The interim is itself one
  of the restart's options (a repetition limit of 1 with a length limit of n_s).
- What this changes: the translate stage, to which §6 hands the fix, reads in §5 both that `*` ports
  keep the set pick and that they run (H). CLAUDE.md: "Never leave two live versions." The restart's
  A1, the one artefact the tool stored for the pending decision, records the version §§3 and 6
  contradict.
- **For a pass:** state the restart's status quo as what runs once §§3–4 are entered and keeps running
  if nothing is learned (the interim (H), which is one of its options), or say why A1's status quo is
  (S) given the interim; drop "the ordered law cannot run at `*` ports without one" and give the real
  reason a bound is pending; rebuild `pick-star-size-bound`'s A1 with the tool.

**F2. The note drops round 2's cross-reuse clause in §4 but publishes (H), whose definition in §1 and
in `pick-fixed-ports.json` contains that clause. Reviews 3 F1 and 4 F2 are resolved only in part.**

- §4's decision: "Round 2's clause on a multi-input port taking a carrier bound at a single-input port
  is dropped: no grade 4 signature allows it (§1), so the derivation does not decide it, and a subject
  whose productions mix the two would need its own derivation."
- §1: "(H) | (H⁻ₓ) and (H⁻_b)", where (H⁻ₓ) is "(H⁻), and a multi-input port may take a carrier bound at
  a single-input port". The draft's A1 option (H) still reads "every sort-respecting port function at
  single-input and bounded ports, a multi-input port may reuse a single-input port's carrier". §3:
  "The published law is then (H)". And "every sort-respecting port function" contains the cross reuse
  by its words, wherever the sorts allow it.
- So the clause the decision says it drops is in the reading the decision publishes. On grade 4 the
  two coincide (no signature mixes the sorts: review 4's check, reproduced, finds none), so nothing
  changes in what grade 4 offers. But the published convention is a rule 6 text, and as written it
  carries the undecided clause into any later production that mixes the sorts, which is what review
  4 F2 asked the round to avoid ("the published convention states a rule as derived when it is not").
- **For a pass:** publish a reading without the clause (for example (H⁻_b), which §1 shows equal to
  (H) on grade 4, or "every sort-respecting port function, with no carrier shared between a
  single-input and a multi-input port"), or say that the clause is published with no effect on grade 4
  and on what ground. Make §1, §3, §4 and the draft's (H) option say the same thing.

**F3. The committed A4 records do not give each option its own evaluation, which review 4 F2 asked
for, and cite evidence and sections that do not support them.**

- `pick-fixed-ports.json` A4: (H₂¹), (H₂), (H₃) and (H⁻) share one evaluation text, word for word
  (check, part 1), and it says each is below (H) "(readings-differ; (H2-1)/(H2) 7 types by review 2's
  check)". That pair is the evidence for (H₂¹) only. (H⁻) is below (H) at `cnt.decide_keep`, 4
  contexts; (H₃) at 9 types, 145 contexts; (H₂) at 18 types, 221 contexts (review 4's check,
  reproduced). The note's §4 step 5 cites these correctly; the tool's record does not.
- `pick-star-ports.json` A4: (H), (H*r), (H*) and (H_D) share one text: "Each wider grammar's menu
  contains this one's and is strictly larger at the 44 types where (H) and (H*) differ". For (H*) and
  (H_D) that pair is not the comparison with the wider grammar.
- The derivations point to sections the note does not have: "See note 104 §4.2" (fixed ports) and
  "See note 104 §4.3" (star ports); the note's sections are 1 to 6 (check, part 1). The fixed-ports
  derivation still says the menus rule "keeps the required detectors (every option keeps the correct
  binding and wrong alternatives)", the reasoning review 4 S4 asked to replace and the note's step 1
  replaced. The star-ports derivation has a doubled comma.
- `pick-set-or-ordered.json` keeps round 2's misquotation of C3(a) in its `menus` row ("may [be] only a
  supremum"), which review 3 S1 asked to quote as written; the other drafts were corrected.
- research-asks.md A4 asks for "Claude's derivation, one part per option", with "the option's
  objective value or bounds". The drafts are what the tool stored as that derivation and what the note
  cites as its construction.
- **For a pass:** give each option of both drafts its own evaluation with the comparison that
  supports it, cite the note's real sections, bring the fixed-ports derivation's first step into line
  with §4 step 1, and correct the C3(a) quotation in `pick-set-or-ordered`; replay through `ask.py`.

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Review 1 F1 (menus rule, error model, rubric not in A2) | Yes (rows entered; the price row now completes the menus rule's inputs) |
| Review 1 F2, review 2 F1 (rule 11's law; evidence tie under the wrong law) | Yes: rule 11's ranking e set aside as note 99's open input; the declared-law argument rests on `joint_best`'s order |
| Review 1 F3, review 2 F3, review 3 F3 (the running state's cost) | Yes. §6 now says what runs: the 147 repeat steps cannot be committed (the toggle cannot hold a carrier twice); at the 1,142 + 435 steps any order of the right carriers is credited as the trace's step (`sameSet`), at 679 of them crediting another result. I read `ItemView.tsx`: `ordered` is false for grade 4, a click toggles, the commit filter is `sameSet` |
| Review 1 F4, review 2 F5 ((H⁻) live in note 100 and `bindings.py`) | Yes |
| Review 1 F5 (restart's status quo; free guarantees) | Free guarantees yes. The restart's status quo is now written and stored, but contradicts §5's interim (F1) |
| Review 2 F2 ((S) among A4-tie options) | Yes |
| Review 2 F4 ((H₂¹); content-sized limit) | Yes |
| Review 3 F1, review 4 F2 ((H⁻ₓ) = (H⁻), (H⁻_b) = (H); cross clause not derived) | In part. The coincidences are stated with their structural reason, step 5 and the draft's (H⁻ₓ), (H⁻_b) and (H) evaluations are corrected, and the clause is said to be dropped; but the published (H) still contains it (F2), and the other options do not have their own evaluations (F3) |
| Review 3 F2, review 4 F1 (search price has no A2 row) | Yes. The `price` row is in §2 and in both drafts that use it, sourced to note 80 §3.1 and rule 6 and note 78 §§4, 7.3, and step 2 derives equal price from its text (counted on what is displayed and on the act's pointings). §5's "Next research" now states the premise as the project's model. See S1 and S2 for two omissions that do not change the result |
| Review 3 F4, review 4 F4 (note 100's status, banner and index row) | Yes for the three places named: they say "proposes". One more place keeps round 2's wording (S4) |
| Review 3 F5, review 2's process note (no draft for §5's restart) | Yes: `pick-star-size-bound.json` stores A1, and the A2 refusal is the tool's (`ask.py` refuses any row whose source does not resolve). Its content is F1 |
| Review 4 F3 (the `*` status quo; (H) entered as if decided) | Yes for the label: A1's status quo is (S) in `pick-star-ports`, and (H) is called an undecided interim with its cost (lowest of the ordered options, below (H*) at 1,040 contexts in 44 types). The restart contradicts it (F1) |
| Review 1 S1–S3, review 2 S1–S3, review 3 S1–S3, review 4 S1–S5 | Yes, except review 3 S1 in `pick-set-or-ordered.json` (F3) and review 4 S4's wording in the fixed-ports derivation (F3). Review 4 S5: (S) stays in §4's record with a stated reason (A1 names what runs) |

## Minor (side)

- **S1.** The `price` row quotes note 80 rule 6 and note 78 but not the model they price by. Note 80
  §3.1 is "priced by the durations box", and note 78 §3 calls the box's `extra_options` "its only search
  term": "at a decision, its number of options minus one" (`procedure/durations.py`), at "one M per
  extra option" at the high end. That is a per-option price, the shape of C3(c)'s example. It does not
  change step 2: the options it counts are a decision step's declared responses
  (`interfaces/src/engine/compile.ts`: "decisions are commits too, their options the responses"), not
  binding alternatives, so it is the same under every reading. Say so in the row, since A2 asks for
  the model the code where the decision lands runs.
- **S2.** §4 step 2 says C3(c)'s "linear price k per option" prices "a displayed menu". C3 does not use
  the word; the support is note 23 C3, the question C3 answers ("A menu that is too large costs search
  time, which mixes the decision with visual search"). Quote it, as A4 asks where a comparison turns
  on what a term is.
- **S3.** The status line's "round 3 (method (a))" names a method the note does not define (it is
  note 103's option (a), "patch the text the finding names"). Say so or drop it.
- **S4.** Note 100 §2's close still says "the ordered reading is note 104's §§3–5: every port function
  at single-input and bounded ports, and (H) at `*` lists pending a size bound", and
  `tools/bindings.py`'s docstring the same. The status line now says "proposes" and "(H) as an undecided
  interim". Bring both into line.

## Checked (holds)

- **Figures reproduce.** `pick_orders.py`: 5,329 steps; 1,142 `inv_fixed`, 435 `inv_variadic`, 679
  `inv_fixed_changes`, 147 `repeat_fixed`, 125 mixed. `fallback_s.py`: (S) refuses 119 families net,
  142.833 of 154 weight, beyond 1.917. `readings_eval.py` with and without symmetries matches
  `readings_eval.json` (least e 0.5 under all eight readings; 14, 7, 0, 0, 1, 1, 27, 35 types with
  another selected e than (H⁻); no other template). `theta_repeats.py 3000` reproduces
  `theta_repeats.json` exactly (301,698 instances, 7,531,996 steps, 22,302 draws with no instance,
  `fixed_max` 2 at 253,576 steps in four types). Review 4's check: no signature shares a sort
  between single- and multi-input ports; (H⁻_b) = (H) at all 5,329 contexts; (H⁻), (H⁻ₓ) below (H) at 1
  type, 4 contexts; (H*) above (H) at 1,040 of 1,086 populated `*` contexts.
- **§5's free guarantee for (O_L).** Under (H), (H*) and (H_D), 35 types sit at the least e 0.5, 29 of
  them with no `*` port; no type's selected e falls along (H), (H*), (H_D) (check, part 2). The six
  `*`-port types at 0.5 stay there, so "the others only rise" holds as non-decrease.
- **The drafts are the tool's.** All five replay through `ask.py new` and `set` to byte-identical
  drafts. A4's messages are the exits the note states: "the derivation decides" for
  `pick-set-or-ordered` and `pick-fixed-ports`, the first exit for `pick-star-ports` and
  `pick-reading`; `pick-star-size-bound` stores A1.
- **§3 and §4's direction.** §3 is A4's second exit, correctly applied (rule 7(a), note 38 §1). In §4,
  with the price row as sourced, the price is the same under every reading, (H) contains every other
  option and is above none at any bank context, so the menus rule's maximum is (H) = (H⁻_b) at these
  ports whatever is said about the cross clause on grade 4.
- **§6's account of the renderer** matches `ItemView.tsx` (see the table).
- **No decision entered early.** `decisions.md`, `TRANSLATE.md` and CLAUDE.md do not mention note
  104; its decisions are taken "when this note passes review".
- **Rules 9 and 10.** No ask is sent; nothing in the note is subject content.

## Handed on

- None beyond note 104 §6's own hand-on to the translate stage.
