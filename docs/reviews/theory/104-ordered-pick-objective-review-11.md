# Theory review 11 of note 104: what ranks the readings of an ordered pick (round 6, reader A)

- **Reviewer:** thread "Review note 104 round 6 (reviewer A)", reader A of round 6 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading. Numbered 11: reader A takes the odd number of a round (rounds 1 to 5 were
  reviews 1–2, 3–4, 5–6, 7–8 and 9–10), so reader B of this round takes 12.
- **Not read:** reader B's review of this round. Its commit reached `origin/main` while I worked; I did
  not open it before recording this.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at `a0079ec5`
  (round 6, rederived: the defect fix) and `c4748007` (side fixes), merged at `310d3c42`; that tree's
  drafts `docs/ask-drafts/pick-set-or-ordered.json`, `pick-fixed-ports.json`, `pick-star-ports.json`,
  `pick-star-size-bound.json` (and the unchanged `pick-reading.json`); the changed
  `content/grade4/procedure/tools/bindings.py`; the rewritten `104-measurements/counter_check.py` and
  its JSON; the round's changes to [note 100](../../theory/100-binding-counts-grade4-resolution.md)
  (status line, §2 item 4 banner, §3) and the theory index row.
- **Checked against:**
  - `docs/research-asks.md` A1 to A4 (A1's record and its exit, A2's model rule, A3's simplest
    instance, A4's "one part per option", "on the simplest instance and at the operating point", and
    its three exits with their consequences) and `procedure/ask.py`;
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus), note 25 C3 (a)–(c), note
    23 C3; the resolution of problem 38 §§1, 3; notes 78 (§§3, 4, 7.2, 7.3), 80 (§3.1, rule 6 as
    `TRANSLATE.md` §1 publishes it), 99 (status), 100, 102 res. §§9.2, 9.3, 10, 103 R2 and R3; note 15
    §7.18 rules 6–11;
  - decisions 2026-11-30 "A family refused under rule 7(d) is a reported obstruction", "Grade 4's record
    refuses a type with no feasible template and its families …", "Note 91 adopted …", "Reviews run
    until clean", "Any thread may change a tool (note 92 C4)"; `procedure/check.py`'s translate stage
    (its reading of `refused`); `procedure/kernel.json` and `owners.json`;
  - CLAUDE.md rules 1–3, 9–14 and "Never leave two live versions";
  - every finding of reviews 1 to 10 of note 104.
- **Method:**
  - In a scratch tree of `310d3c42` with both `104-measurements` patches applied I reran
    `counter_check.py`, `per_option.py` (with and without the declared symmetries), `readings_eval.py`,
    `theta_repeats.py 3000`, `100-measurements/pick_orders.py` and `fallback_s.py`, and review 10's
    `free` check, and compared each with its committed output or the figure the note states.
  - In a second scratch tree I replayed all five drafts through `ask.py new` and `set` with review 5's
    check (byte-identical comparison) and ran the size-bound restart to its A2 refusal.
  - With [`104-ordered-pick-objective-review-11-check.py`](104-ordered-pick-objective-review-11-check.py)
    (same directory; run as its docstring says): `mixed` (every signature of every production),
    `mutate` (whether the new words oracle catches a `LAWS` entry that is not its words), `drafts`
    (which drafts' options say that the reading is stated on unmixed signatures). `procedure/verify.py`
    on `310d3c42`: 0 errors.

## Question

Does round 6 resolve every finding of reviews 1 to 10, follow `research-asks.md` exactly and apply its
exits correctly, and do its claims, figures and drafts hold? Round 6 claims:
- the cross-reuse clause is rederived by A4: on grade 4 including and excluding it tie (no signature is
  mixed), so neither is published; (H) and every reading are stated on unmixed signatures only; on a
  mixed signature no law is stated, `count` refuses it and the record refuses the family until a
  derivation decides (review 10 F1, review 9 E1);
- (H*_r) reads "each carrier at most r times" (review 10 F2);
- `counter_check.py` writes the readings as predicates from §1's words, not from `LAWS` (10,906
  comparisons, no disagreement); the `free-commits` row cites review 10's rerun; note 100 §3 and the
  `count` docstring are fixed; the dead `dd` term is removed (review 10 S1, S2; review 9 E2, E3).

## Verdict

**Not accepted:** no blocking finding, and three editorial findings (E1 to E3). Nothing here changes a
decision §§3–4 would enter or the law §6 step 2 publishes: on every grade 4 production (H) as now worded
is what the counter counts, and every figure, the Θ sample and every draft reproduce. By decision
2026-11-30 "Reviews run until clean", the round is not clean while E1 to E3 stand.

## Blocking findings (would change a decision or the published law)

None.

## Editorial findings

**E1. The cross-reuse clause is decided "by A4" outside the construction, and the exit it names is not
followed to its consequence.**

- The note's header says "Each part is built by `research-asks.md` A1–A4 with `procedure/ask.py`". §1's
  closing paragraph is a new part ("Derived by A4"), with no draft. Its record has what is decided and
  the two options, but not where it lands or its status quo, which A1's record must state.
- It names A4's first exit. `research-asks.md` gives that exit's consequence: "The pending decision
  becomes the objective itself for that regime. That is Claude's research note …, restarted at A1".
  §5 does that for the `*` lists (the size-bound restart, through the tool). §1 instead writes "So
  neither option is published", which is not what the exit says, and records no restart.
- What the restart would find is A1's own exit: a pending decision is "a rule that a build needs and
  nothing supplies", and no grade 4 build needs this one (no signature of the 195 productions, 233
  signatures, is mixed; check, `mixed`). So the outcome, publishing neither and refusing a mixed
  signature, stands. Only the record of how it was reached is wrong.
- **For a pass:** record the part as the construction does: either build it with `ask.py` (A1 with its
  landing files and status quo, then A4's first exit) and record the restart stopping at A1's exit, or
  say in §1 that it stops at A1's exit (no build needs it) and drop the claim that A4 ranks it. Either
  way, make the header's "each part" true, or say which part has no draft and why. No published word
  changes.

**E2. The drafts' readings, other than `pick-fixed-ports`' (H), are no longer stated on unmixed
signatures, so by their words they include the cross-reuse clause.**

- §1: "Every ordered reading below is stated on unmixed signatures only". Round 5's drafts wrote "none
  shared with a single-input port" into every `*` option and the size-bound status quo. Round 6
  removed those words and added the restriction to `pick-fixed-ports`' (H) option only (check,
  `drafts`).
- So `pick-star-ports`' (H), (H*r), (H*), (H_D) and (O_L), and the `pick-star-size-bound` status quo
  ("the interim (H) keeps running at '*' ports with its own limits (distinct carriers, length at most
  n_s)"), are stated with no restriction: on a signature with a single-input and a `*` port of one
  sort, a list "of pairwise distinct carriers" may hold the single-input port's carrier. That is the
  clause's inclusion, which §1 says no reading states. The same holds at a bounded port for
  `pick-fixed-ports`' (H2-1) to (H-). The size-bound status quo also differs from §5's interim, which
  says "on an unmixed signature". These are two live statements of the same readings.
- Effect: no figure, evaluation or exit changes, since every grade 4 signature is unmixed.
- **For a pass:** state the restriction once in each draft's A1 `decided` (for example "… on a signature
  with no single-input and multi-input port of one sort; none is stated on one with both") or in each
  option and status quo, and rebuild the three drafts with `ask.py`.

**E3. §6 step 5's new refusal has no form the record and its check accept, and is not said to be
reported.**

- Step 5: "refusing a family that fails under rule 7(d), with its lost weight, and refusing a family with
  a `ports` step on a mixed signature, where no law is stated". Whether "with its lost weight" covers the
  second refusal is not said, and neither is the rule it is made under.
- `check.py`'s translate stage reads refusals per decision 2026-11-30 "A family refused under rule 7(d)
  is a reported obstruction": a refused type's reason must start "rule 7(d):", the type must have
  recorded candidates all infeasible or ineligible, and a family is refused only with a refused type
  its traces use (`procedure/check.py` lines 515–545). A family refused because no `ports` law is stated
  fits none of these unless it is read as a rule 7(d) refusal of its type (its `ports` candidates have
  no published law, so none is eligible).
- Effect: none on grade 4 (no signature is mixed). It is the hand-on's text that the translate stage
  would carry out.
- **For a pass:** say that it is a rule 7(d) refusal of the type (no published law, so its `ports`
  candidates are ineligible), recorded and reported with its lost weight as that decision requires, or
  name the change to `record.py` and `check.py` it would need.

## Process note (not a finding)

Note 103 R3, which the header's "Rederived (note 103 R2)" relies on, has a round commit defect fixes and
side items as two separate commits. The defect commit `a0079ec5` also carries side items, as its message
says ("Side items in the same files"): the `free-commits` row's citation (review 10 S2), note 100 §3's
line (review 9 E3) and §1's account of `counter_check.py` (review 10 S1). That puts side fixes into
M14's count of children per defect fix. It cannot be undone in a later round; I record it so that M14's
counter can class those edits.

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Reviews 1–8 (every finding and minor item) | Yes, as reviews 9 and 10 found; round 6 reopens none of them |
| Review 10 F1, review 9 E1 (the published (H) excluded the clause that §1 and the counter called undecided) | Yes in the published text: §1, §4's decision, §6 steps 2, 4 and 5, `pick-fixed-ports`' (H) option, the index row, note 100's status line and banner, and `bindings.py`'s docstrings all state (H) on unmixed signatures with no law on a mixed one, and `count` refuses a mixed signature under every reading (`counter_check.json`, reproduced). Residues: E1 (how it is derived), E2 (the other drafts' words), E3 (step 5's refusal) |
| Review 10 F2 ((H*_r)'s words) | Yes: §1, §5 and `pick-star-ports`' option say "each carrier at most r times"; §5's "equals (H*) wherever r ≥ n_s" now holds by those words |
| Review 10 S1, review 9 E2 (`counter_check.py` read `LAWS`) | Yes. `WORDS` writes each reading as a predicate from §1's table and `closure` is the script's own; neither `LAWS` nor `_closure` is read (`B.LAWS` only to compare the reading names). It catches a wrong entry: each of five one-field edits to `LAWS` gives 6 to 484 disagreements (check, `mutate`). Its enumerator handles one multi-input port per signature, as `count` does (which refuses two); none exists (check, `mixed`) |
| Review 10 S2 (the `free-commits` citation) | Yes: it cites review 10's `free` on the current entries. Rerun on `310d3c42`: under all seven readings 0 contexts with every legal act correct, least e 0.5, no type selecting otherwise |
| Review 9 E3 (note 100 §3, `count`'s docstring, the dead `dd` term) | Yes: note 100 §3 strikes the 399-display line and points at note 104 §1 and `counter_check.py`; the docstring names note 104 §1; `dd` and the per-d sum are gone, and every count reproduces |
| Review 5 S5 (an unattained supremum and A4's exits) | Handed on to note 105, as §5 says; not a finding on this note |

## Checked (holds)

- **Figures reproduce.** `counter_check.py`: 176 rules, 10,906 comparisons, no disagreement, both made-up
  signatures refused under every reading with the new message (byte for byte). `per_option.py` with and
  without symmetries gives `per_option.json` exactly (every pair of §1's table; 221, 221, 145, 4 against
  (H); 1,086 populated `*` contexts; none above). `readings_eval.py` gives `readings_eval.json` byte for
  byte. `theta_repeats.py 3000` gives `theta_repeats.json` (identical but for the file's final newline).
  `pick_orders.py`: 5,329 steps; 1,142 `inv_fixed`, 435 `inv_variadic`, 679 `inv_fixed_changes`, 147
  `repeat_fixed`, 125 mixed. `fallback_s.py`: (S) refuses 119 families net, 142.833 of 154, beyond 1.917.
- **No grade 4 signature is mixed.** Of all 195 productions (233 signatures), none is mixed, none has two
  multi-input ports and none an optional single-input port (check, `mixed`), so §1's tie at the operating
  point holds, and the tie at `add.fact` (no multi-input port) too.
- **The drafts are the tool's.** All five replay through `ask.py` byte for byte; A4's last messages are the
  exits §§3–5 state (the derivation decides for `pick-set-or-ordered` and `pick-fixed-ports`, the first
  exit for `pick-star-ports` and `pick-reading`). Setting the size-bound draft's A2 with an unsourced
  `size-bound` row is refused with the message §5 quotes, leaving the draft unchanged.
- **§§3–5 are unchanged in substance** from round 5, which reviews 9 and 10 found correctly applied. The
  (H*_r) nesting argument holds under the corrected words.
- **`bindings.py`.** Not a kernel file; a `grade4-tools` file off the pipeline's path. Removing `dd` changes
  no count on any signature `count` accepts. This review is from a different thread than the change's
  author. `procedure/verify.py`: 0 errors.
- **No decision entered early.** `decisions.md`, `TRANSLATE.md` and CLAUDE.md do not enter note 104.
- **Rules 9 and 10.** No ask is sent; nothing in the note is subject content.

## Handed on

- None beyond note 104 §6's own hand-on to the translate stage, and review 5 S5's to the research-asks
  construction (note 105), which the note records.
