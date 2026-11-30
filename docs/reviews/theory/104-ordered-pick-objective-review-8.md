# Theory review 8 of note 104: what ranks the readings of an ordered pick (round 4, reader B)

- **Reviewer:** thread "Review note 104 round 4 (reviewer B)", reader B of round 4 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading. Numbered 8: reader A of a round takes the odd number and reader B the
  even one, so reader A of this round takes 7.
- **Not read:** reader A's review of this round (review 7). It was not on main when I started and landed while I worked; I
  did not open it before recording this.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at `46d937fb`
  (round 4, rederived) with the side fix `f707d342` (index row), merged at `f53ead4e`; the drafts
  `docs/ask-drafts/pick-set-or-ordered.json`, `pick-fixed-ports.json`, `pick-star-ports.json`,
  `pick-star-size-bound.json` and the unchanged `pick-reading.json`; the new
  `104-measurements/per_option.py` and `per_option.json`; the same commit's changes to
  [note 100](../../theory/100-binding-counts-grade4-resolution.md) §2 and
  `content/grade4/procedure/tools/bindings.py`'s docstring; the theory index row.
- **Checked against:**
  - `docs/research-asks.md` A1 to A4 (A1's status quo, A2's model and search rules and its exit, A4's
    quotation rule and its three exits, the free guarantee) and `procedure/ask.py`;
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus) and note 25 C3 (a)–(c),
    with the question it answers (note 23 C3);
  - the durations box (`procedure/durations.py`), note 78 §3, note 80 §3.1 and rule 6 as
    `content/grade4/TRANSLATE.md` §1 publishes it; `interfaces/src/engine/compile.ts`;
  - the resolution of problem 38 §§1, 3; note 99 (status); note 100; note 102 res. §§9.2, 9.3, 10;
    note 103 R2; note 69 §4; note 15 §7.18 rules 6–11; brainstorm 08 §5;
  - decisions 2026-11-30 "Note 91 adopted" and "Ranking e: the range exception for |R_T| ≥ 2 …
    (note 98)", found by rerunning the note's own A2 search;
  - CLAUDE.md rules 1–3, 9–13 and "Never leave two live versions";
  - every finding of reviews 1 to 6 of note 104.
- **Method:**
  - In a scratch tree of `f53ead4e` with both `104-measurements` patches applied I reran
    `100-measurements/pick_orders.py` and `fallback_s.py`, `104-measurements/per_option.py` with and
    without the declared symmetries, `readings_eval.py` with and without them (summarised as
    `readings_eval.json` summarises), and `theta_repeats.py 3000`.
  - I replayed every stored step of all five drafts through `procedure/ask.py new` and `set` and
    compared the result with the committed draft. For `pick-star-size-bound` I then set an A2 table of
    the shared rows plus an unsourced `size-bound` row.
  - I reran the note's A2 search (its recorded terms over `decisions.md` headings and bodies) and read
    each hit that names a binding.
  - I measured the counter's readings against the note's definitions, and note 91's required-commit
    rule against `readings_eval.py`'s e, with
    [`104-ordered-pick-objective-review-8-check.py`](104-ordered-pick-objective-review-8-check.py)
    (same directory; run as its docstring says).

## Question

Does round 4 resolve every finding of reviews 1 to 6, follow `research-asks.md` exactly and apply
its exits correctly, and do its claims, figures and drafts hold? Round 4 claims:
- set or ordered is separated by fidelity (A4's second exit): ordered (§3);
- at single-input and bounded ports the menus rule, priced by the project's model, separates the
  options: (H), every sort-respecting port function, now defined without the cross-reuse clause (§§1,
  4);
- at `*` ports no option attains the objective's supremum; the size bound restarted at A1 (status
  quo: the interim) has no source (A2's exit); distinct lists run as an undecided interim with a
  stated cost (§5);
- every draft has one evaluation per option with the comparison that supports it; the price row
  quotes the durations box and note 23; note 100 and `bindings.py` say "proposes" (§6).

## Verdict

Not accepted (F1 on the question; S1 to S6 are minor and side).

## Findings on the question

**F1. (H) still carries the cross-reuse clause, in its own words at bounded ports and in the counter
the note hands on, while §1 says the clause is in none of the readings. Reviews 5 F2 and 6 F2 are
resolved in the note's labels but not in what (H) is.**

- §1: "A reading could also let a multi-input port take a carrier bound at a single-input port. …
  It is in none of the readings above, and nothing here decides it." The same table defines (H) at
  single-input and bounded ports as "every sort-respecting port function", and the draft's A1 option
  reads "(H) every sort-respecting port function at single-input and bounded multi-input ports".
  `cnt.decide_keep`'s `word{1,2}` is a multi-input port. A port function that gives one of its entries
  the carrier of a same-sort single-input port is sort-respecting, so "every" such function includes
  the clause. Review 6 F2 named exactly this ("'every sort-respecting port function' contains the
  cross reuse by its words, wherever the sorts allow it") and offered a wording that excludes it ("with
  no carrier shared between a single-input and a multi-input port"). Round 4 kept the words and added
  the sentence that contradicts them. At `*` ports the column "as (H₂¹)" (distinct carriers, length at
  most n_s) does not say either way.
- The counter is the `counter` model row ("`bindings.count`: the legal groups at a display under a
  named reading"), and §6 step 4 hands on "Have the kept wiring pass the published reading to
  `bindings.count`". `bindings.LAWS` as committed (check, `clause`) has `"H": (None, False, (False,
  True), "sort")`, and the same `False` for `"H*"` and `"H_D"`. The second field is "the run avoids
  carriers the single-input ports use" (the comment above `LAWS`). False is the cross-reuse clause.
  So the reading named "H" that §6 tells the translate stage to pass is round 1–3's (H), with the
  clause, and so are "H*" and "H_D".
- The round's own measurements use both versions. `per_option.py` redefines `"H"` with the clause off
  (`(None, True, (False, True), "sort")`, which is `readings_eval.py`'s `"H-b"`), but takes "H*" and
  "H_D" from `bindings.py` with it on. `readings_eval.json`'s "H", which §5's free guarantee cites as
  "measured for (H), (H*) and (H_D)", is the version with the clause.
- What it changes on grade 4: nothing. With the clause on or off, the count is the same at all 5,329
  bank contexts under (H), (H*) and (H_D) (check, `clause`), as reviews 3 to 6 found for (H⁻ₓ). The
  defect is that two versions of the published reading stay live (CLAUDE.md, "Never leave two live
  versions"): the note's sentence and the counter that would run it say different things, and a later
  production that mixes the two kinds of port in one sort gets the clause from the counter and the text
  of (H), not the note's "in none of the readings".
- **For a pass:** define (H) in words that exclude the clause at bounded and `*` ports (§1, §§3–4, the
  `pick-fixed-ports` and `pick-star-ports` options, the index row and note 100's banner where they
  quote it). Either bring `bindings.LAWS`' "H", "H*" and "H_D" into line with that definition (a
  change to the counter, with whatever its owner and blessing rules require), or say in the `counter`
  row and in §6 step 4 that the counter's names still carry the clause and hand the change on with the
  wiring. Say which `LAWS` entry each measurement used.

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Review 1 F1–F5, review 2 F1–F5 and process note | Yes, as reviews 3 to 6 found; not reopened by round 4 |
| Review 3 F1, review 4 F2, review 5 F2, review 6 F2 (the cross-reuse clause; two live versions of (H)) | In part. (H⁻ₓ) and (H⁻_b) are gone, §1 states the clause and why grade 4 cannot use it, and §4 no longer decides it. But (H)'s words and the counter's "H", "H*", "H_D" still contain it (F1) |
| Review 3 F2, review 4 F1 (search price has no A2 row) | Yes, as reviews 5 and 6 found; the row now quotes the durations box (S4 on one paraphrase) |
| Review 3 F3 (§6 misdescribes the renderer) | Yes; §6 is unchanged in substance and matches `ItemView.tsx` as review 6 read it |
| Review 3 F4, review 4 F4, review 6 S4 (note 100's wording) | Yes: note 100's status line, §2 item 4 banner, §2's close and `bindings.py`'s docstring say "proposes", "in review" and "undecided interim" |
| Review 3 F5, review 4 S5 (restart has no draft) | Yes |
| Review 4 F3 (the `*` status quo; (H) entered as if decided) | Yes: `pick-star-ports`' status quo is (S); the interim is undecided with its cost (1,040 contexts in 44 types, reproduced) |
| Review 5 F1, review 6 F1 (the restart's status quo; "the ordered law cannot run at `*` ports") | Yes. The phrase is gone from the note and every draft; the restart's A1 status quo is "No bound: the interim (H) keeps running at '*' ports", rebuilt by `ask.py`, and A2's refusal reproduces exactly as §5 quotes it. See S3 on the label |
| Review 6 F3 (shared A4 evaluations, nonexistent sections, step 1 wording, C3(a) misquote) | Yes. Each option of `pick-fixed-ports` and `pick-star-ports` has its own evaluation with its own pair from `per_option.py` (reproduced); derivations cite §§3, 4, 5; step (1) is §4 step 1's feasibility argument; every draft quotes C3(a) as written; no doubled comma |
| Review 5 S1 (A2 rows per draft) | Yes in substance: the three drafts that reach A4 hold the same 22 rows as §2 (checked row by row). S2 on the sentence |
| Review 5 S2, review 6 S3 (stale section refs; "method (a)") | Yes |
| Review 5 S4 (the interim's reason) | Yes: the note now says no derivation chooses it and states its cost |
| Review 5 S5 (A4's exits do not name an unattained supremum) | Handed on, as §5 says, to the research-asks construction (note 105). Not a defect of note 104 |
| Review 6 S1 (`extra_options` not quoted) | Yes |
| Review 6 S2 (note 23 not quoted) | Yes, quoted; the paraphrase that follows it is S4 |
| Reviews 1–4 minor items | Yes, as reviews 5 and 6 found |

## Minor (side)

- **S1. (H₂¹) and (H₂) are defined in words that say the same thing.** §1: (H₂¹) "one carrier at
  most at two single-input ports; every other carrier once"; (H₂) "one carrier at most twice;
  otherwise each carrier once" (the drafts' options likewise). The counter's "H2" caps each carrier at
  two ports with any number of carriers doubled, and `per_option.py`'s "H2-1" allows one doubled
  carrier only; they differ at 141 contexts. Write (H₂) as "each carrier at most twice", and (H₃) as
  "each carrier at most three times", so the A1 options are distinct as written.
- **S2.** §2: "Every draft except round 1's holds these rows". `pick-star-size-bound.json` holds only
  A1: `ask.py` does not save a draft at A2's exit (note 105 §1 says so). Say that its rows are the
  shared ones plus `size-bound`, as the refused table, not as stored.
- **S3. The interim is called "not A1's status quo" a few lines after the restart's A1 makes it the
  status quo, and the restart's "No bound" is itself a bound.** §5's interim paragraph: "It is not
  derived, and it is not A1's status quo." The restart's table above it: "No bound | the interim
  below keeps running at `*` ports (status quo)". The first means §5's record ((S)); say so. And the
  interim is distinct carriers with length at most n_s, which is a repetition limit with a length
  limit, so "No bound" names an instance of the table's own fourth option. Label it as what it is
  (no declared bound; the interim's limits, which nothing sources, run). Neither changes the A6 row a
  later ask would map to.
- **S4.** §4 step 2 and the `price` row: "There, M is a menu of responses the player searches among."
  Note 23 C3 defines M as "a subset M ⊆ Ω containing the correct response; responses outside M can't
  be made". By those words a legal binding alternative is in M, and §4 step 3 counts it there ("m is
  the legal bindings times the template's responses"). The step's conclusion does not need the
  paraphrase: A2 takes "the model … the code where the decision lands runs", and that model (the
  durations box's `extra_options` over declared responses, note 80's inspected items and pointings)
  counts no binding. Say that, and keep note 23's words for M.
- **S5. A2 search hit not entered.** The recorded term "binding" hits decision 2026-11-30 "Note 91
  adopted", whose text depends on the reading ("A commit with a second legal binding … stays
  required"; e is taken over required commits). `readings_eval.py` counts a commit where every legal
  act is correct as e = 0, the rule before note 91. Measured (check, `free`): under every reading no
  bank candidate context has every legal act correct, and the selection and least e (0.5) are those of
  `readings_eval.py`, so nothing changes. Enter the row, or set it aside with that measurement. The
  same search hits "Ranking e: the range exception … (note 98)", which amends rule 11 again; the
  `evidence` row cites only note 78 rule 4's amendment (rule 11 is set aside as note 99's open input,
  so this too changes nothing).
- **S6.** `pick-star-size-bound`'s A1 `lands` omit `content/grade4/procedure/tools/bindings.py` (whose
  `LAWS` would carry a bound) and note 100, which the other drafts list. `per_option.py`'s docstring
  lists "(H*2)" as a measured reading and its `cnt` has an `H*2` branch returning None, but no pair
  uses it; the (H*_r) evaluation is derived, not measured. Drop the dead branch or the docstring line.

## Checked (holds)

- **Figures reproduce.** `pick_orders.py`: 5,329 steps; 1,142 `inv_fixed`, 435 `inv_variadic`, 679
  `inv_fixed_changes`, 147 `repeat_fixed`, 125 mixed. `fallback_s.py`: (S) refuses 119 families net,
  142.833 of 154 weight, beyond 1.917. `per_option.py`, with and without symmetries, reproduces
  `per_option.json` exactly (every pair narrower below wider, none above). `readings_eval.py` with and
  without symmetries matches both blocks of `readings_eval.json` (least e 0.5 under all eight; no type
  selects another template; 14, 7, 0, 0, 1, 1, 27, 35 types with another selected e than (H⁻)); under
  every reading the feasible templates are the same at all 190 types. `theta_repeats.py 3000`
  reproduces `theta_repeats.json` exactly (301,698 instances, 7,531,996 steps, 22,302 draws with no
  instance, `fixed_max` 2 at 253,576 steps in four types). The bank row's counts reproduce: 176 ports
  types, 45 with a `*` port, 1,086 contexts whose display holds a carrier of a `*` port's sort (check,
  `clause`).
- **The drafts are the tool's.** All five replay through `ask.py new` and `set` to byte-identical
  drafts; A4's messages are the exits §§3–5 state (the derivation decides for `pick-set-or-ordered`
  and `pick-fixed-ports`; the first exit for `pick-star-ports`). `pick-star-size-bound` stores A1, and
  setting A2 with an unsourced `size-bound` row is refused with "A2 exit: ['size-bound'] have no source
  that resolves. Each is a pending decision", as §5 quotes, leaving the draft unchanged.
- **Quotations.** The `price` row's durations box text (`durations.py`), note 78 §3's "only search
  term", `compile.ts`'s "decisions are commits too, their options the responses", note 80 rule 6 as
  `TRANSLATE.md` §1 publishes it, note 23 C3's "search cost growing with |M|", note 25 C3(a) and (c),
  note 102 res. §§9.2, 9.3, 10, note 103 R2's "rederiving the affected step", brainstorm 08 §5 item 3
  and Anthony's 2026-11-24 line are quoted as written.
- **§3 and §4's direction.** §3 is A4's second exit, correctly applied. In §4, with the price the
  project's model gives, (H) at single-input and bounded ports contains every other option at every
  context and is above each where §1 says, so the menus rule's maximum there is (H), with or without
  the clause on grade 4 (F1 is about what is published, not about this ranking).
- **§5's free guarantee for (O_L)** holds as non-decrease, as review 6 measured, and nothing in round
  4 changes it.
- **No decision entered early.** `decisions.md`, `TRANSLATE.md` and CLAUDE.md do not enter note 104;
  its decisions take effect "when this note passes review".
- **Rules 9 and 10.** No ask is sent; nothing in the note is subject content.

## Handed on

- None beyond note 104 §6's own hand-on to the translate stage, and review 5 S5's to the research-asks
  construction (note 105), which the note records.
