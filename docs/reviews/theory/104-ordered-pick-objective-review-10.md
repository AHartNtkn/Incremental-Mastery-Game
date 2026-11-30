# Theory review 10 of note 104: what ranks the readings of an ordered pick (round 5, reader B)

- **Reviewer:** thread "Review note 104 round 5 (reviewer B)", reader B of round 5 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading. Numbered 10: reader A of a round takes the odd number and reader B the
  even one (rounds 1 to 4 were reviews 1–2, 3–4, 5–6 and 7–8), so reader A of this round takes 9.
- **Not read:** reader A's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at `d264058c`
  (round 5, patched) with the side commit `5dc0de40` (reviews 7 and 8 minor items), merged at
  `176cb10e`; the drafts `docs/ask-drafts/pick-set-or-ordered.json`, `pick-fixed-ports.json`,
  `pick-star-ports.json`, `pick-star-size-bound.json` and the unchanged `pick-reading.json`; the new
  `104-measurements/counter_check.py` and `counter_check.json`; the changed `per_option.py`,
  `readings_eval.py` and their JSON; the changes to `content/grade4/procedure/tools/bindings.py`
  (`LAWS`, the refusal of mixed signatures) and to
  [note 100](../../theory/100-binding-counts-grade4-resolution.md) (status line, §2 item 4 banner);
  the theory index row.
- **Checked against:**
  - `docs/research-asks.md` A1 to A4 (A1's options and status quo, A2's model rule and exit, A4's
    "one part per option" on the simplest instance and at the operating point, its quotation rule and
    its three exits) and `procedure/ask.py`;
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus), note 25 C3 (a)–(c), and
    note 23 C3, the question it answers;
  - the resolution of problem 38 §§1, 3; notes 78 (§§3, 4, 7.2, 7.3), 80 (§3.1, rule 6 as
    `content/grade4/TRANSLATE.md` §1 publishes it), 99 (status), 100, 102 res. §§9.2, 9.3, 10, 103
    R2; note 69 §4; note 15 §7.18 rules 6–11;
  - decisions 2026-11-30 "Note 91 adopted", "Ranking e: the range exception for |R_T| ≥ 2 … (note
    98)", "A family refused under rule 7(d) is a reported obstruction", and 2026-11-26 "Review
    findings are measured defects, and behaviour-preserving changes need no review round";
  - CLAUDE.md rules 1–3, 9–13 and "Never leave two live versions";
  - every finding of reviews 1 to 8 of note 104.
- **Method:**
  - In a scratch tree of `176cb10e` with both `104-measurements` patches applied I reran
    `counter_check.py`, `per_option.py` (with and without the declared symmetries), `readings_eval.py`,
    `theta_repeats.py 3000`, `100-measurements/pick_orders.py` and `fallback_s.py`, and compared each
    with its committed output.
  - In a second scratch tree I replayed all five drafts through `ask.py new` and `set` (review 5's
    check) and ran the size-bound restart to its A2 refusal.
  - I read `bindings.LAWS` and `count` against §1's words, and measured with
    [`104-ordered-pick-objective-review-10-check.py`](104-ordered-pick-objective-review-10-check.py)
    (same directory; run as its docstring says): `free` (the `free-commits` row under the current
    `LAWS`), `where` (the types behind §1's pairs), `star_r` ((H*_r)'s words), `oracle` (what
    `counter_check.py` takes from the module it checks).

## Question

Does round 5 resolve every finding of reviews 1 to 8, follow `research-asks.md` exactly and apply
its exits correctly, and do its claims, figures and drafts hold? Round 5 claims:
- (H) is "every sort-respecting port function with no carrier shared between a single-input and a
  multi-input port" everywhere it is defined or published; no `LAWS` entry has the cross-reuse
  clause, and `count` refuses a signature that mixes a single-input and a multi-input port of one
  sort, "so that a later production cannot receive it, or its exclusion, without a derivation" (§1);
- (H₂), (H₃), (H⁻) are worded as the counter implements them; (H₂¹) and (H₃) are `LAWS` entries;
  every measured figure is taken from `LAWS` alone; `counter_check.py` checks the counter against the
  legal groups "listed one by one from the words above" (10,080 comparisons, no disagreement);
- reviews 7 and 8's minor items are applied (side commit).

## Verdict

**Not accepted.** One blocking finding (F1: it changes the published reading's words), one finding
on the question that changes no decision (F2), and two editorial items (S1, S2). Every figure, the
Θ sample, `counter_check`, all five drafts and A2's refusal reproduce.

## Blocking finding

**F1. The published (H) now decides the cross-reuse clause (it excludes it), while §1, the counter
and the note's own objective say the clause is undecided. Two live versions remain, with the sides
swapped.**

- §1, "A clause grade 4 cannot use": "It is in none of the readings above, by their words, and
  nothing here decides it. So that a later production cannot receive it, or its exclusion, without a
  derivation, `bindings.count` refuses a signature with a single-input and a multi-input port of one
  sort … A production that mixes the two needs its own derivation." The counter's refusal says the
  same: "whether the run may take a single-input port's carrier (the cross-reuse clause) is undecided
  (note 104 §1)".
- §4's decision: "(H): every sort-respecting port function with no carrier shared between a
  single-input and a multi-input port is legal." §6 step 2 publishes (H) "in §1's words (every
  sort-respecting port function with no carrier shared between a single-input and a multi-input
  port)" into `TRANSLATE.md` §1 and `translate.py`. The `pick-fixed-ports` and `pick-star-ports` A1
  options say the same. A published law that lists the legal port functions makes the rest illegal,
  so on a signature that mixes the two kinds of port in one sort the published convention excludes
  the cross reuse. A later production that does so (content growth, which needs no new decision)
  would receive exactly what §1 says it cannot: the clause's exclusion, from the convention's text,
  with no derivation. The counter would refuse it at the same time. That is the convention and the
  tool that runs it saying different things.
- The exclusion is also not what the note's own derivation would give there. On a mixed signature
  the reading with the clause has a strictly larger legal set at the same price, so §4 steps 2–5
  would rank it above (H). On grade 4 the two tie at every context (no signature mixes the sorts;
  reproduced by `counter_check.json`'s refusals and review 7's part 1), so by A4 the objective does
  not rank the clause at the operating point (the first exit), which is what "nothing here decides
  it" says. Publishing the exclusion takes a decision A4 says is not taken.
- On grade 4 it changes no count, selection or e. It is blocking because the fix changes the words of
  the published reading (§4's decision, §6 step 2, the drafts' (H) options, the index row and note
  100's status line and banner, which quote them).
- **For a pass:** state the published law so that it neither includes nor excludes the clause. For
  example: (H) is "every sort-respecting port function" on a signature with no single-input and
  multi-input port of one sort (every grade 4 signature); on a signature with both, the law is not
  stated and the record refuses the family, as `count` does, until a derivation decides the clause.
  Or publish the exclusion as an undecided interim with its stated cost (none on grade 4), as §5 does
  for `*` lists, and drop "or its exclusion". Rebuild the two drafts with the tool if their A1
  changes.

## Finding on the question (no decision changes)

**F2. (H*_r)'s words are the pattern review 7 F2 found in (H₂): they let one carrier repeat, while
its evaluation treats every carrier as capped at r.**

- §1: (H*_r) "as (H) | one carrier at most r times, length ≤ n_s (r = 2 to 76)".
  `pick-star-ports` A1: "(H*r) (H), and one carrier at most r times within a '*' list of length at
  most n_s". Against (H)'s distinct lists, "(H), and one carrier at most r times" reads as one carrier
  excepted, as round 4's "(H₂) one carrier at most twice" did.
- The evaluation and §5: "(H*_r) equals (H*) wherever r ≥ n_s." That holds only for "each carrier at
  most r times". Under the words it fails as soon as two carriers can each repeat: at an asymmetric
  `*` port with n_s = 4 and r = 4, (H*) has 340 lists of length 1 to 4, "each carrier at most r
  times" 340, and the words 304 (check, `star_r`; the lists such as (a, a, b, b)). The bank's `*`
  sorts reach n_s = 77.
- Nothing is decided here: §5 takes A4's first exit, and (H) ⊂ (H*_r) ⊂ (H*) holds under either
  wording, so the supremum argument is unchanged. But A4 asks for a derivation of the options A1
  records, and this one evaluates another.
- **For a pass:** write "each carrier at most r times" in §1 and in the draft's A1 option, and replay
  the draft.

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Reviews 1–2 (F1–F5 each, minors, process note) | Yes, as reviews 3 to 8 found; nothing in round 5 reopens them |
| Review 3 F1, review 4 F2, review 5 F2, review 6 F2, review 7 F1, review 8 F1 (the cross-reuse clause; two live versions of (H)) | **In part.** The counter is in line with §1 now: `LAWS` has no clause field, no entry takes a single-input carrier into a run, `count` refuses a mixed signature under every reading (`counter_check.json`, reproduced), and `per_option.py` and `readings_eval.py` take every reading from `LAWS` with no overrides. What is left is F1: (H)'s published words now exclude the clause that §1 and the counter call undecided |
| Review 3 F2, review 4 F1 (search price row) | Yes |
| Review 3 F3 (§6 and the renderer) | Yes; §6 unchanged in substance |
| Review 3 F4, review 4 F4, review 5 S3, review 6 S4 (note 100 and `bindings.py` wording) | Yes: both say "proposes" and "in review"; the banner says note 100's table names are its own and note 104's (H) has no cross reuse |
| Review 3 F5, review 4 S5 (restart draft) | Yes |
| Review 4 F3 (`*` status quo) | Yes |
| Review 5 F1, review 6 F1 (restart's status quo) | Yes |
| Review 6 F3 (shared A4 evaluations, section references, C3(a)) | Yes; every option has its own evaluation and its figures reproduce (`per_option.json` byte for byte) |
| Review 7 F2 (words of (H₂), (H₃), (H⁻) define other readings) | Yes for those three: §1 and the draft now say "each carrier at most twice / three times / any number of times", and (H₂¹) "at most one carrier at two single-input ports; every other carrier at one at most", which are `LAWS`' (2, None), (3, None), (None, None) and (2, 1). The same defect is in (H*_r) (F2) |
| Review 7 S1, review 8 S2 (which drafts hold the rows) | Yes |
| Review 7 S2 (largest same-sort count "in a `ports` type") | Yes |
| Review 7 S3, review 8 S3 (the restart's "No bound"; "not A1's status quo") | Yes: "No declared bound … with its own limits … which nothing sources", and "not … this section's record's status quo, which is (S)" |
| Review 7 S4 (1,086 has no source) | Yes: `per_option.py` counts it (`populated star contexts`: 1,086, reproduced) |
| Review 7 S5 (A4 on the simplest instance) | Yes: §§3, 4 step 0 and 5 and every draft's derivation evaluate `add.fact`; the ties there are correct (every ordered option admits the same carrier at both ports; no `*` port), and the exits are taken at the operating point |
| Review 8 S1 ((H₂¹) and (H₂) worded alike) | Yes (see review 7 F2's row) |
| Review 8 S4 (note 23's M paraphrased) | Yes: §4 step 2 and the price row now quote note 23 C3's definition and rest on A2's model rule, which `research-asks.md` A2 states ("the one the code where the decision lands runs") |
| Review 8 S5 (A2 search hits not entered) | Yes: rows `free-commits` and the note 98 amendment in `evidence`. The measurement the row cites is S2 |
| Review 8 S6 (size-bound `lands`; dead `H*2` branch) | Yes |
| Review 5 S5 (A4's exits and an unattained supremum) | Handed on (note 105), as the note says; not a finding on this note |

## Editorial (side)

- **S1. `counter_check.py` is an oracle of the counting, not of the words.** §1 and the script's
  docstring say the legal groups are "listed one by one from the readings' words". The enumerator
  reads each reading's parameters from `B.LAWS[law]` and the symmetry closure from `B._closure`, both
  in the module it checks (check, `oracle`). So it shows that `count`'s Burnside and partition
  arithmetic agrees with brute force on each `LAWS` tuple; it cannot show that a tuple is the words.
  I compared the tuples with §1 by reading, and they match: (H₂¹) (2, 1), (H₂) (2, None), (H₃)
  (3, None), (H⁻) (None, None), all with distinct `*` and bounded runs; (H) adds repetition within a
  bounded port; (H*) within a `*` run, to n_s; (H_D) to every sort's carriers. Say what the check
  covers (or encode the words in the enumerator without `LAWS`).
- **S2. The `free-commits` row cites a measurement of round 4's entries.** It cites "review 8's check,
  `free`", which ran on round 4's `LAWS` with its own overrides (`H3` with the old avoid field,
  `H-b`) and without (H₂¹), while §1 says every measured figure is taken from the current entries
  alone. Rerun on the current `LAWS` (check, `free`): under all seven readings no bank candidate
  context has every legal act correct, the least e over required commits is 0.5, and no type selects
  otherwise than `readings_eval.py`. The value stands; cite a measurement of the current entries.

## Checked (holds)

- **Figures reproduce.** `counter_check.py`: 176 rules, 10,080 comparisons, no disagreement, both
  made-up signatures refused under every reading (byte for byte). `per_option.py` with and without
  symmetries reproduces `per_option.json` exactly (every pair of §1's table, 1,086 populated `*`
  contexts, none above). The (H⁻)/(H) pair is `cnt.decide_keep` at 4 contexts, as the draft says;
  (H₂¹)/(H₂) and (H₃)/(H⁻) are the same 8 `frac.*`/`eq.write_frac_sum` types (check, `where`).
  `readings_eval.py` reproduces `readings_eval.json` byte for byte (least e 0.5 and 35 types under
  every reading; no type selects another template; feasible templates the same). `theta_repeats.py
  3000` reproduces `theta_repeats.json` (301,698 instances, 7,531,996 steps, 22,302 unsolved draws,
  253,576 steps with a carrier at two fixed ports in four types). `pick_orders.py`: 5,329 steps;
  1,142 `inv_fixed`, 435 `inv_variadic`, 679 `inv_fixed_changes`, 147 `repeat_fixed`. `fallback_s.py`:
  (S) refuses 119 families net, 142.833 of 154, beyond 1.917.
- **The drafts are the tool's.** All five replay through `ask.py` byte for byte; A4's messages are
  the exits §§3–5 state; `pick-star-size-bound` holds A1, and an A2 with an unsourced `size-bound`
  row is refused with the message §5 quotes, leaving the draft unchanged.
- **§3 and §4's direction.** §3 is A4's second exit, correctly applied. At single-input and bounded
  ports (H) contains every other option at every grade 4 context and is strictly above each where §1
  says, at the price A2's model gives, so the menus rule's maximum there is (H). F1 is about what the
  published words say on signatures grade 4 does not have, not about this ranking.
- **`bindings.py`.** Not in `procedure/kernel.json` or `owners.json`, and not on the pipeline's path,
  so its change needs no blessing. The kept wiring (`translate-bindings.patch`) still calls `count`
  without a reading, which `count` refuses; §6 step 4 hands on passing `LAWS["H"]`.
- **No decision entered early.** `decisions.md`, `TRANSLATE.md` and CLAUDE.md do not enter note 104.
- **Rules 9 and 10.** No ask is sent; nothing in the note is subject content.

## Handed on

- None beyond note 104 §6's own hand-on to the translate stage, and review 5 S5's to the research-asks
  construction (note 105), which the note records.
