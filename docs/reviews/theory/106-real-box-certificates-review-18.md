# Theory review 18 of note 106: certifying real parameter boxes (round 9, reader B)

- **Reviewer:** thread "Review note 106 round 9 (reviewer B)", reader B of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 18 on the pairs' pattern (round 8: reader A 15, reader B 16); reader A works in
  parallel.
- **Not read:** reader A's review of round 9. None was on main when I started or when I committed.
- **Reviewed:** [note 106](../../theory/106-real-box-certificates-resolution.md) §11 at `c5ed8a08`
  (round 9, method (b), one commit), with its draft
  [`docs/ask-drafts/real-box-certificates-9.json`](../../ask-drafts/real-box-certificates-9.json)
  and its A2 exit record.
- **Checked against:**
  - `docs/research-asks.md` A1 and A2 (rows are the source's own text, every governing unit
    accounted for, the recorded search, the exit); CLAUDE.md rules 2, 11, 12 and 14;
    `procedure/ask.py`;
  - note 105 (R1, R2, R7, R8); note 103 (R2, R3); note 96; note 91 §5; resolution of problem 38 §6
    and its Result line; P §7.2 and §7.18 (rules 11, 12), `procedure/P.md`;
  - decisions 2026-11-30 "Book I: the box reads a stated bound with the stored figure's rounding
    error", "Note 15 §7 moves to procedure/P.md" and 2026-12-01 "Revert the Nov 30 framing changes;
    note 15 §7 stays in procedure/P.md"; the Book I translate decisions of 2026-11-26, 11-29, 11-30
    and 12-01 named in B2; the decisions the draft's new rows cite;
  - Book I's `DOMAIN.md`, `productions.py`, `tools/solve.py`, `tools/trace.py`,
    `tools/translate.py`, `tools/record.py`, `sweep.json`; `procedure/env-setup.sh`;
  - reviews 15 and 16 in full, every finding.
- **Method:** [`106-real-box-certificates-review-18-check.py`](106-real-box-certificates-review-18-check.py)
  (run from the repository root; writes nothing; about 1 minute, or `--quick` without item 6)
  re-runs A1 and A2 through ask.py with save and stage replaced in memory; runs A2's remaining
  checks past the exit, with the two pending rows given a resolving stand-in; tests row
  `float_path` against its source; re-runs the A2 search on the new landing file; and re-runs
  review 16's edge measurement on the current box.

## Verdict

**Fail.** Blocking B1 and B2; editorial E1–E5.

## What holds

- **ask.py.** A1 parses; it differs from `-8` only in `lands` (adds `tools/translate.py`). A2
  takes its exit on exactly `proof_reach` and `float_bound`, and the steps and exit it writes equal
  the committed ones, date aside. 67 rows: 9 added, `libm` and `edge_rounding` removed, `code`,
  `float_bound` and `interval_cost` changed, as §11.2 says.
- **Review 15 B2 is answered.** The split decision is a precondition of landing component 1
  (§11.1, §11.3 items 3 and 4), and the state it governs (a family kept with a refuted support)
  cannot arise while O0 runs, since O0 decides no cell.
- **Reviews 15 B3 and 16 B3 are answered.** The realization-independent case is split by whether
  the fix keeps the declared Θ, from DOMAIN.md and §6, and the narrowing case is left to the split
  decision as the "mandatory" question. The home is the translate stage's certification (rows
  `box_to_translate`, `sweep_input`), which the box-fix decision also names. That decision states
  its rule (§7.18 rule 12 with §6's P(θ)) and calls `numeric_guard` only the nearest precedent.
- **The box fix holds (item 6).** At every declared parameter edge (168, 40 draws each), no draw
  is refused with the rounding and passed without it. This reproduces row `edge_fixed`'s 0 of 168.
- **Review 16 B1's scope is taken.** The certified path now names translate's evidence and places,
  the 12-place rounding, `radians`, `degrees`, `pi` and the complex arithmetic. `float_bound` lands
  in all four files. The typed counts are withdrawn. The inventory becomes the first artefact of
  `float_bound`'s own construction, made by a script, which is review 15 B1's remedy in the place
  where that inventory is used.
- **Review 16 B2 is answered.** Both `select` hits are rows (`joint_feasibility`,
  `evidence_decision`), with note 91 §5 rule 5 as `freeness_over_theta`.
- **Review 15 E5 is answered.** Rows `record_refuses`, `obstruction` and `common_assignment` give
  the split decision's fourth point its three texts.
- **Nothing pins the interpreter** (item 5): `env-setup.sh`, README and CLAUDE.md name no Python
  version, so §11.2 is right to claim no bound, `hypot`'s included.
- **Every quote added this round lies in its source** (`box_to_translate`, `common_assignment`,
  `evidence_decision`, `freeness_over_theta`, `joint_feasibility`, `obstruction`,
  `record_refuses`).

## Blocking

**B1. Past the exit, the A2 table fails research-asks.md's own row and unit rules 11 times
(item 2). §11.2's "every row but two is quoted or valued from a source that resolves" is true only
in the sense that the source path exists.**

ask.py stops at the A2 exit before it reads quotes, summaries or the disposal (see "Handed on"), so
none of this was checked when the draft was saved. The draft is A2's artefact, and the next round
starts from it (note 105 R7). Run past the exit, ask.py refuses:

- *Three quotes are not in their sources (R2).* Rows `rule12`, `feasibility_first` and `domain_D`
  cite note 15 §7.18 and §7.2. Since decision 2026-11-30 "Note 15 §7 moves to procedure/P.md",
  kept by the 2026-12-01 revert, those sections of note 15 hold only "Moved to [P 7.N]". All three
  quotes lie in `procedure/P.md`. A rederivation from A1 made after the move should have sourced
  them there.
- *Units (R1).* For the same reason, two disposal entries name note 15 anchors that are not units
  of the rows A1 names, and the units they stood for are unaccounted:
  - `procedure/P.md#718-from-a-sampled-family-to-a-hands-on-item-rules-from-note-38`;
  - `procedure/P.md#72-what-is-given-the-domain-as-a-problem-distribution`.

  A1's `lands` also names `docs/theory/15-skill-structure-formulation.md`, which now holds a
  pointer heading, not §7.18.
- *Four summary rows are sourced to a decision or a data file, not to the code that computes them
  (five refusals; R2: "their source is then the script or code that computes them, not the data it
  writes"):*
  - `edge_fixed` (new this round, sourced to the box-fix decision);
  - `grade4_rank` (a decision);
  - `sweep` (`sweep.json`, the data the sweep stage writes);
  - `platform_pin`, a model row sourced to a decision, which must quote it.
- *Row `float_path` states more than its source computes (item 3).* It is a model row sourced to
  review 16's check script. That script names neither the compensated `sum`, nor the orders taken
  by float keys (`sorted`, `min`, `max`), nor the sign tests, nor the tolerance values. Those came
  from review 15. Row `code` likewise summarises `solve.py`, `trace.py` and `translate.py` with
  `productions.py` alone as its source.

*Why it blocks.* A1–A2 is the whole of what this round delivers. These rows are the input table
the next round, and `float_bound`'s and the split decision's constructions, will read as sourced.

*For a pass:*
- re-source `rule12`, `feasibility_first` and `domain_D` to P.md, and point the disposal and
  `lands` at P.md's units;
- give each summary row the script that computes it, or quote its source;
- source `float_path` to something that computes or states each class it lists, or cut it to what
  its source shows;
- run A2's checks past the exit before committing, or say in §11.2 which checks did not run.

**B2. A1 adds `tools/translate.py` to where the decision lands, but the A2 search was not redone
for it. The search record is identical to `-8`'s (item 4), and none of the hits is entered or
disposed of (research-asks.md A2: "List the components where the decision lands … Enter every hit
as a constraint row").**

Six entries of `decisions.md` name Book I's `translate.py`:
- 2026-11-26 "Book I: the translate stage's first part, the step types";
- 2026-11-29 "Book I types stage: tool review 1 answered";
- 2026-11-29 "… tool review 2 answered";
- 2026-11-30 "… a point taken anywhere is placed on free places over the frame";
- 2026-12-01 "Compiled items take an act on every legal binding (note 69 §4)";
- 2026-12-01 "Book I's ports pick is ordered, read as TRANSLATE.md §1's every ordered tuple".

At least three of them fix the evidence counts that round 9 has just added to the certified
object, because a certificate "must bound the evidence counts m and a over Θ" (§11.1):
- tool review 2's entry makes the frame at a commit "the box of the points visible at that commit,
  widened on each side by a quarter of its larger extent (PAD = 0.25 …); place-on offers only
  places inside it". So m depends on θ through the frame.
- the "free places" entry withdraws the grid and makes that commit ineligible, "an obstruction
  under note 69 §5 until the production evaluator exists";
- the ordered-ports entry makes "m … the reading's count".

These are constraints on what component 1 certifies, and on `float_bound`'s path (the frame and
places are float computations from θ).

*For a pass:* add `tools/translate.py` (Book I) to the search components, and enter each hit as a
row or dispose of it with its reason.

## Editorial

- **E1. A superseded section is still the live text.** §10 is bannered "Superseded by §11", but
  §11.2 says `proof_reach`'s texts "are quoted in §10.2" and gives "What runs, and the sweep" "as in
  §10.2". Carry the texts into §11, or word the banner so it excepts them (CLAUDE.md: "Never leave
  two live versions").
- **E2. The code-fault class names one direction only.** §11.1's first point classes a computed
  test that *rejects* a declared θ as a fault of the code. The box's margin readings are also
  computed on the rounded figure, and the box-fix decision leaves them unchanged (its residual). So
  the reverse can happen: the computed box *admits* a θ that the exact predicate leaves out. Such a
  θ is played without being in Θ, so no certificate of Θ covers it. Name it among the split
  decision's subjects, or under `float_bound`.
- **E3. Note 103 R3: one commit carries both kinds of fix.** Round 9 is the single commit
  `c5ed8a08`, and it holds side fixes beside defect fixes: review 16 E2's wording, review 15 E1's
  row `code`, and review 15 E3's `interval_cost`. The history cannot be split now. For M14's
  counts, list in §11 (or in the next round's commit) which items were side fixes.
- **E4. "the first and third values"** (§11.1) reads as the first and third of the four excluded
  values, and the first of those, "the stored instances as Θ", is excluded by §7.18, not by
  CLAUDE.md. Write "the first and third of these three".
- **E5. The draft's exit date is 2026-11-30.** The commit is 2026-12-01 10:53 UTC, and a rerun
  writes 2026-12-01. If the exit was taken on 11-30, then §11.2's later rows were added after the
  exit was recorded. Re-run the exit, so that the record dates the table it stopped on.

## Handed on

- **To ask.py (ask-builder):** `parse` takes the A2 exit (`exit_at`) before it checks quotes
  (R2), summaries' sources and the unit disposal (R1). So a draft saved at A2's exit carries rows
  that no check has read, and B1's eleven refusals were invisible to the round's author. Measured
  here (item 2). This review does not change the tool. That is a workflow change under CLAUDE.md
  rule 14.

## Reviews 15 and 16, every finding

| Finding | Status at round 9 |
|---|---|
| R15 B1 (inventory misses calls, slacks, tests; produce it by script) | Counts withdrawn; the inventory becomes `float_bound`'s first, script-made artefact. Row `float_path`'s value exceeds its source: B1 |
| R15 B2 (no interim for a refuted cell; split decision triggered too late) | Resolved: the split decision is a precondition of landing |
| R15 B3 (home of realization-independent refutations; split by whether the fix keeps Θ) | Resolved: translate's certification; split as asked (one direction only: E2) |
| R15 E1 (row `code` stale) | Resolved; its source covers one of four files: B1 |
| R15 E2 (hypot and IEEE as rows) | Resolved by withdrawal: no bound is claimed |
| R15 E3 (interval_cost's 1-ulp assumption and part of the path) | Resolved |
| R15 E4 (`numeric_guard` over-read; O0; non-ratio bounds) | Resolved by the box-fix decision (every stated bound) |
| R15 E5 (three sources for the fourth point) | Resolved: rows `record_refuses`, `obstruction`, `common_assignment` |
| R15 E6 ("§6 reads, whole") | Resolved |
| R15 E7 (unentered `select` hit) | Resolved: row `evidence_decision` |
| R16 B1 (translate stage, radians/degrees/pi, complex, 12 places, counts) | Resolved in scope; the search for the new landing file: B2 |
| R16 B2 (two `select` hits) | Resolved |
| R16 B3 (settled the independent case; home; the slack's rule) | Resolved |
| R16 E1 (hypot bound unpinned) | Resolved: no bound claimed; nothing pins the interpreter (item 5) |
| R16 E2 ("§6 reads, whole") | Resolved |
| R16 E3 (counts) | Moot: counts withdrawn |
| R16 E4 (extent of the edge defect) | Resolved: 4 of 168 measured, 0 after the fix (item 6) |
