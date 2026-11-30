# Theory review 9 of note 104: what ranks the readings of an ordered pick (round 5, reader A)

- **Reviewer:** thread "Review note 104 round 5 (reviewer A)", reader A of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading. Numbered 9: reader A takes the odd number of a round (rounds 1 to 4 were
  reviews 1–2, 3–4, 5–6 and 7–8), so reader B of this round takes 10.
- **Not read:** reader B's review of this round. None was on main when I started (`origin/main` at
  `176cb10e`), and I did not look for it before recording this.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at `d264058c`
  (round 5, patched: the defect fix) and `5dc0de40` (side fixes), merged at `176cb10e`; that tree's
  drafts `docs/ask-drafts/pick-set-or-ordered.json`, `pick-fixed-ports.json`, `pick-star-ports.json`,
  `pick-star-size-bound.json` (and the unchanged `pick-reading.json`); the changed
  `content/grade4/procedure/tools/bindings.py`; the new `104-measurements/counter_check.py` and
  `counter_check.json`; the regenerated `per_option.py`/`.json` and `readings_eval.py`/`.json`;
  the round's changes to [note 100](../../theory/100-binding-counts-grade4-resolution.md) (status
  line, §2 item 4 banner) and the theory index row.
- **Checked against:**
  - `docs/research-asks.md` A1 to A4 (A1's record, A2's model and search rules and its exit, A3's
    simplest instance, A4's "one part per option", "on the simplest instance and at the operating
    point", its quotation rule and its three exits) and `procedure/ask.py`;
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus), note 25 C3 (a)–(c) and
    note 23 C3, the question C3 answers;
  - the resolution of problem 38 §§1, 3; note 78 §§3, 4, 7.2, 7.3; note 80 §3.1 and rule 6 as
    `content/grade4/TRANSLATE.md` §1 publishes it; `procedure/durations.py`;
    `interfaces/src/engine/compile.ts`;
  - note 99 (status: in progress), note 100 (parked state, §2 item 4, §§3, 5), note 102 res. §§9.2,
    9.3, 10 (both clauses), note 103 R2 and R3, note 69 §4, note 15 §7.18 rules 6–11;
  - decisions 2026-11-30 "Note 91 adopted …", "Ranking e: the range exception … (note 98)", "Reviews
    run until clean", "Any thread may change a tool (note 92 C4)"; `procedure/owners.json`
    (`grade4-tools` holds `tools/*.py`) and `procedure/kernel.json` (`bindings.py` is not a kernel
    file);
  - CLAUDE.md rules 1–3, 9–14, "Never leave two live versions";
  - every finding of reviews 1 to 8 of note 104.
- **Method:**
  - In a scratch tree of `176cb10e` with both `104-measurements` patches applied I reran
    `100-measurements/pick_orders.py` and `fallback_s.py`, `104-measurements/counter_check.py`,
    `per_option.py` with and without the declared symmetries, `readings_eval.py`, and
    `theta_repeats.py 3000`, and compared each with its committed output.
  - I replayed all five drafts through `ask.py new` and `set` with review 5's check (byte-identical
    comparison), and ran the size-bound restart to its A2 refusal.
  - I checked the counter against the readings' words with an oracle that does not read
    `bindings.LAWS`, reran review 8's `free` check on round 5's `LAWS`, and looked for a mixed-sort
    signature in every grade 4 production, with
    [`104-ordered-pick-objective-review-9-check.py`](104-ordered-pick-objective-review-9-check.py)
    (same directory; run as its docstring says).
  - I checked the round's new and changed quotations against their sources.

## Question

Does round 5 resolve every finding of reviews 1 to 8, follow `research-asks.md` exactly and apply
its exits correctly, and do its claims, figures and drafts hold? Round 5 claims:
- (H) is "every sort-respecting port function with no carrier shared between a single-input and a
  multi-input port" wherever it is defined or published, and no `LAWS` entry has the cross-reuse
  clause; `count` refuses a signature with a single-input and a multi-input port of one sort (reviews
  7 and 8 F1);
- (H₂), (H₃), (H⁻) are stated as the counter implements them, (H₂¹) and (H₃) are `LAWS` entries, and
  every measurement takes its readings from `LAWS` alone (review 7 F2, review 8 S1);
- `counter_check.py` checks the counter against the legal groups listed from the words: 10,080
  comparisons, no disagreement;
- every minor item of reviews 7 and 8 is fixed in the side commit; every figure is unchanged.

## Verdict

Not accepted: no blocking finding, and three editorial items (E1 to E3). Nothing here changes a
decision §§3–4 would enter or the reading §6 hands on: on every grade 4 production the published
(H) and its counter agree with the words, and every figure, the Θ sample and every draft reproduce.
By decision 2026-11-30 "Reviews run until clean", the round is not clean while E1 to E3 stand.

## Blocking findings (would change a decision or the published reading)

None.

## Editorial findings

**E1. §1 says nothing here decides the cross-reuse clause, while §4's decision and §6 step 2
publish its exclusion in (H)'s words.**

- §1: "It is in none of the readings above, by their words, and nothing here decides it. So that a
  later production cannot receive it, or its exclusion, without a derivation, `bindings.count`
  refuses …". The counter's refusal says the clause "is undecided (note 104 §1)".
- §4's decision: "(H): every sort-respecting port function with no carrier shared between a
  single-input and a multi-input port is legal." §6 step 2: publish (H) "in §1's words (… with no
  carrier shared between a single-input and a multi-input port), with its `*` clause marked as §5's
  undecided interim". A published law states the legal set, so the published text excludes the
  clause, and step 2 marks only the `*` clause as undecided.
- Effect: none on grade 4. The exclusion is vacuous on every grade 4 production: no signature of
  the 195 productions (233 signatures) has a single-input and a multi-input port of one sort (check,
  `words`; the counter's `dd` term is 0 on every `ports` signature). On a later production that
  mixes the sorts the counter refuses, so no item is built and nothing runs the exclusion. What is
  left is wording: the decision text excludes what §1 and the counter's message call undecided.
- **For a pass:** say what the round actually does, for example in §1: "(H)'s words exclude it. On
  grade 4 the exclusion is vacuous (no signature mixes the sorts), and it is not derived:
  `bindings.count` refuses a signature where it would bite, so a production that mixes the sorts
  needs its own derivation before anything is built for it." Either mark the exclusion in §6 step 2
  the same way, or say there why it needs no mark. This changes no legal set on grade 4.

**E2. `counter_check.py` is described as listing the legal groups "from the words above"; it lists
them from `LAWS`' parameters.**

- §1: "`104-measurements/counter_check.py` checks the counter against the legal groups listed one by
  one from the words above". Its `groups()` begins `cap, repeaters, (rep_star, rep_bounded), reach =
  B.LAWS[law]` and filters by those parameters. It is an independent count (enumeration against
  Burnside), but it shares the counter's encoding of each reading's words. A wrong `LAWS` tuple (the
  defect review 7 F2 found) would pass it.
- Measured (check, `words`): an oracle that writes each reading as a predicate from §1's table words
  and never reads `LAWS` agrees with `bindings.count` at all 10,906 comparisons (counter_check's
  cases plus every `*`-port signature at three carriers of its sort; all seven readings; with and
  without symmetries). So the claim the sentence supports is true.
- **For a pass:** say that the oracle takes each reading's parameters from `LAWS` and checks the
  count, or write the readings as predicates from the words, as the review's check does.

**E3. Stale accounts of the counter.**

- Note 100 §3: "`tools/bindings.py`, under (H⁻) or (H); checked against enumeration on 399 random
  displays, both readings". Round 5 changed the counter's readings (seven entries, (H) without the
  clause, the refusal) and its check (`counter_check.py`). Round 5 edited note 100's status line and
  §2 item 4 banner but not this line.
- `bindings.count`'s docstring: "under an ordered reading of note 100 §2 item 4 (LAWS …)", while the
  comment above `LAWS` now says "The ordered readings note 104 §1 names", whose (H) differs from note
  100's table's (H) (note 100's banner says the names there are note 100's).
- `bindings.count` keeps `dd = k if srt == rs else 0`, which the refusal makes 0 on every signature it
  counts (its docstring says so). Harmless, but it is the cross-reuse clause's old arithmetic left in
  the counter.
- **For a pass:** point note 100 §3's line and `count`'s docstring at note 104 §1's readings and
  `counter_check.py`; drop the dead term or say why it stays.

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Reviews 1–2 (all findings and the process note) | Yes, as reviews 3 to 8 found; not reopened by round 5 |
| Review 3 F1, review 4 F2, review 5 F2, review 6 F2, review 7 F1, review 8 F1 (the cross-reuse clause in (H); two live versions) | Yes. (H)'s words exclude it in §1, §4's decision, §6 steps 2 and 4, the `pick-fixed-ports` and `pick-star-ports` options, note 100's status line and banner, and the index row. `LAWS` has no clause field; on a mixed signature `count` refuses under every reading (`counter_check.json`, reproduced). `per_option.py` and `readings_eval.py` take every reading from `LAWS` alone, and `LAWS["H"]` is the (H) the figures report. One wording residue: E1 |
| Review 7 F2, review 8 S1 (the readings' words against the counter) | Yes. (H₂) "each carrier at most twice", (H₃) "at most three times", (H⁻) "any number of times", (H₂¹) "at most one carrier at two single-input ports; every other carrier at one at most", in §1 and the drafts' options. A words-only oracle agrees with the counter everywhere (E2's measurement) |
| Review 3 F2, review 4 F1 (search price row) | Yes |
| Review 3 F3 (§6 and the renderer) | Yes; §6 unchanged in substance |
| Review 3 F4, review 4 F4, review 5 S3, review 6 S4 (note 100 and `bindings.py` wording) | Yes: "proposes", "in review", "undecided interim" |
| Review 3 F5, review 4 S5, review 5 F1, review 6 F1 (the restart, its draft and its status quo) | Yes |
| Review 4 F3 (the `*` status quo; (H) as if decided) | Yes |
| Review 5 S1, review 7 S1, review 8 S2 (which drafts hold which rows) | Yes: §2 says the three drafts that reach A4 hold the rows (23 each, the same names as §2's table) and the size-bound draft holds A1 only |
| Review 5 S4 (the interim's reason) | Yes |
| Review 5 S5 (A4's exits and an unattained supremum) | Handed on to the research-asks construction (note 105), as §5 says |
| Review 6 F3, S1–S3 | Yes, as reviews 7 and 8 found |
| Review 7 S2 (largest count of same-sort single-input ports) | Yes: "in a `ports` type (`card.put` has a signature with 5 …)" |
| Review 7 S3, review 8 S3 (the restart's "No bound"; "not A1's status quo") | Yes: "No declared bound: the interim (H) keeps running at '*' ports with its own limits …, which nothing sources (status quo)"; §5: "not the status quo of this section's record, which is (S)" |
| Review 7 S4 (1,086 without a source in `per_option.py`) | Yes: `per_option.py` counts it ("populated star contexts": 1,086, reproduced) |
| Review 7 S5 (the simplest instance) | Yes: §§3–5 and each draft's derivation evaluate `add.fact` (every ordered option ties there; (S) cannot express the step), and take the exit at the operating point |
| Review 8 S4 (note 23's M) | Yes: §4 step 2 and the `price` row quote note 23 C3's definition and rest the equal price on the model A2 takes |
| Review 8 S5 (A2 search hits not entered) | Yes: rows `free-commits` (quoted as decision 2026-11-30 "Note 91 adopted" writes it) and `evidence` (note 98's amendment). The row cites review 8's measurement, taken on round 4's `LAWS`; rerun on round 5's seven entries it holds: 0 contexts with every legal act correct, least e 0.5 and no type selecting otherwise under each (check, `free`) |
| Review 8 S6 (size-bound lands; dead `H*2`) | Yes: lands add `bindings.py` and note 100; the branch is gone |
| Reviews 1–6 minor items | Yes, as reviews 7 and 8 found |

## Checked (holds)

- **Figures reproduce.** `pick_orders.py`: 5,329 steps; 1,142 `inv_fixed`, 435 `inv_variadic`, 679
  `inv_fixed_changes`, 147 `repeat_fixed` (four types: `add.fact` 52, `frac.decide_same` 52,
  `frac.cmp_like` 35, `frac.via_numerators` 8), 125 mixed. `fallback_s.py`: (S) refuses 119
  families net, 142.833 of 154, beyond 1.917. `per_option.py` reproduces `per_option.json` exactly,
  with and without symmetries (every pair of §1's table and §4 step 5's 221, 145, 4; none above;
  1,086 populated `*` contexts). `readings_eval.py` reproduces `readings_eval.json` exactly (least e
  0.5 under all seven readings, 35 types at it, no type selects another template, feasible templates
  as (H⁻)'s). `counter_check.py` reproduces `counter_check.json` (176 rules, 10,080 comparisons,
  none disagreeing, both made-up signatures refused under every reading). `theta_repeats.py 3000`
  reproduces `theta_repeats.json` exactly (301,698 instances, 7,531,996 steps, 22,302 draws with no
  instance, `fixed_max` 2 at 253,576 steps in four types; no repeat in a multi-input port).
- **The counter is (H) as worded.** `LAWS` has exactly §1's measured readings (`H2-1`, `H2`, `H3`,
  `H-`, `H`, `H*`, `H_D`); each tuple matches its row of §1's table; no grade 4 production can reach
  the refusal.
- **The drafts are the tool's.** All five replay through `ask.py new` and `set` byte for byte; A4's
  messages are the exits §§3–5 state (the derivation decides for `pick-set-or-ordered` and
  `pick-fixed-ports`; the first exit for `pick-star-ports` and `pick-reading`). `pick-star-size-bound`
  stores A1 (its status quo as quoted above), and setting A2 with an unsourced `size-bound` row is
  refused with "A2 exit: ['size-bound'] have no source that resolves. Each is a pending decision",
  leaving the draft unchanged.
- **Quotations.** The new and changed ones hold: note 23 C3's "A menu is a subset M ⊆ Ω containing
  the correct response; responses outside M can't be made" and "a bound on |M| or on search cost
  growing with |M|"; note 25 C3(c)'s "strictly increases" and "a linear price k per option", C3(a)'s
  "may have only a supremum without a size or price constraint"; decision "Note 91 adopted" (both
  quoted sentences); decision "Ranking e … (note 98)" ("Note 78 rule 4 is amended by note 98 §5");
  note 102 res. §10's exact-port clause ("Repeated IDs at different ports are permitted") and "Each
  variadic port, if assigned the H convention, is an ordered list with pairwise distinct IDs".
- **§3, §4's maximum and §5's exit.** Unchanged in substance from round 4 and correctly applied, as
  reviews 7 and 8 found. Each part now evaluates the simplest instance as A4 asks and takes its exit
  at the operating point.
- **Process.** Round 5 patches after round 4's rederivation (note 103 R2) and commits the defect fix
  and the side fixes separately (R3). `bindings.py` is a `grade4-tools` file, not a kernel file,
  and off the pipeline's path; the change was made by that tool's last builder (`owners.json`), and
  this review is from another thread. `procedure/verify.py` on `176cb10e`: 0 errors. No decision
  mentioning note 104 is in `decisions.md`, `TRANSLATE.md` or CLAUDE.md.
- **Rules 9 and 10.** No ask is sent; nothing in the note is subject content.

## Handed on

- None beyond note 104 §6's own hand-on to the translate stage (which includes passing the reading
  to `bindings.count`: the kept `translate-bindings.patch` still calls it without one, which now
  stops with "count needs the reading") and review 5 S5's to the research-asks construction
  (note 105).
