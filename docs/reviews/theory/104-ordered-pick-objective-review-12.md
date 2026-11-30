# Theory review 12 of note 104: what ranks the readings of an ordered pick (round 6, reader B)

- **Reviewer:** thread "Review note 104 round 6 (reviewer B)", reader B of round 6 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading. Numbered 12: reader A of a round takes the odd number and reader B the
  even one (rounds 1 to 5 were reviews 1–2 to 9–10), so reader A of this round takes 11.
- **Not read:** reader A's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at `a0079ec5`
  (round 6, rederived: the defect fix) with the side commit `c4748007`, merged at `310d3c42`; the
  rebuilt drafts `docs/ask-drafts/pick-set-or-ordered.json`, `pick-fixed-ports.json`,
  `pick-star-ports.json`, `pick-star-size-bound.json` and the unchanged `pick-reading.json`; the
  rewritten `104-measurements/counter_check.py` and `counter_check.json`; the changes to
  `content/grade4/procedure/tools/bindings.py` (comments, docstrings, the `dd` term) and to
  [note 100](../../theory/100-binding-counts-grade4-resolution.md) (status line, §2 item 4 banner,
  §3); the theory index row.
- **Checked against:**
  - `docs/research-asks.md` A1 (its exit), A2, A3 and A4 (one part per option, the simplest instance
    and the operating point, the three exits and the first exit's consequence) and `procedure/ask.py`
    (its A4 exit messages);
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus), note 25 C3 (a)–(c),
    note 23 C3;
  - the resolution of problem 38 §§1, 3; notes 78 (§§3, 4, 7.2, 7.3), 80 (§3.1, rule 6), 99
    (status), 100, 102 res. §§9.2, 9.3, 10, 103 (R2, R3); note 69 §4; note 15 §7.18 rules 6–11;
  - decisions 2026-11-30 "Note 91 adopted", "Ranking e … (note 98)", "A family refused under rule
    7(d) is a reported obstruction", "Reviews run until clean", "Two independent reviewers …";
  - CLAUDE.md rules 1–3, 9–13 and "Never leave two live versions";
  - every finding of reviews 1 to 10 of note 104.
- **Method:**
  - In a scratch tree of `310d3c42` with both `104-measurements` patches applied I reran
    `counter_check.py`, `per_option.py` (with and without the declared symmetries),
    `readings_eval.py`, `theta_repeats.py 3000`, `100-measurements/pick_orders.py` and
    `fallback_s.py`, and review 10's check `free` on the current `LAWS`, and compared each with its
    committed output or the figure the note cites.
  - In a second scratch tree I replayed all five drafts through `ask.py new` and `set` (review 5's
    check) and ran the size-bound restart to its A2 refusal.
  - I read `counter_check.py`'s `WORDS` against §1's table, predicate by predicate.
  - I measured with
    [`104-ordered-pick-objective-review-12-check.py`](104-ordered-pick-objective-review-12-check.py)
    (same directory; run as its docstring says): `signatures` (mixed signatures and signatures with
    two multi-input ports over every production) and `runs` ((H)'s words on a signature with two
    multi-input ports of one sort, and what `count` says there).

## Question

Does round 6 resolve every finding of reviews 1 to 10, follow `research-asks.md` exactly and apply
its exits correctly, and do its claims, figures and drafts hold? Round 6 claims:
- the step that settles the cross-reuse clause is rederived by A4: on grade 4 including and excluding
  it tie (no signature is mixed), so neither is published; every reading, (H) included, is stated on
  unmixed signatures only; on a mixed signature no law is stated, `count` refuses it and the record
  refuses the family until a derivation decides the clause (review 10 F1, review 9 E1);
- (H*_r) reads "each carrier at most r times" (review 10 F2);
- `counter_check.py` writes the readings as predicates from §1's words, without `LAWS` or the
  counter's closure: 10,906 comparisons, no disagreement (review 10 S1, review 9 E2);
- the `free-commits` row cites review 10's rerun; note 100 §3 and `count`'s docstring point at note
  104 §1; the dead `dd` term is gone (review 10 S2, review 9 E3).

## Verdict

**Not accepted.** One blocking finding (F1: the rederived principle is applied to one of the two
places where cross-port reuse is undecided, so the published (H) still decides it at the other), and
two editorial items (E1, E2). Every figure, the Θ sample, `counter_check`, the `free` rerun, all five
drafts and A2's refusal reproduce. Review 10 F2, S1 and S2 and review 9 E2 and E3 are resolved.

## Blocking finding

**F1. A carrier shared between two multi-input ports of one sort is the same undecided question as
the cross-reuse clause, but §1's "mixed" does not cover it, so (H) is stated there and its words
include the sharing.**

- §1 defines: "A signature is **mixed** if it has a single-input port and a multi-input (bounded or
  `*`) port of one sort, and **unmixed** otherwise. Every ordered reading below is stated on unmixed
  signatures only". So a signature with two multi-input ports of one sort (two bounded, two `*`, or a
  bounded and a `*`) is unmixed, and (H) is stated on it.
- (H)'s words there decide whether one carrier may be in both runs, and they include it. At bounded
  ports (H) is "every sort-respecting port function"; at a `*` port its clause is "distinct
  carriers, length ≤ n_s", which is within one list. With two carriers of the sort (check, `runs`):
  two `word{1,2}` ports, (H)'s words admit 36 ordered port functions, 8 with no carrier in both runs;
  two `*` ports, 16 against 2; a bounded and a `*` port, 24 against 4.
- That inclusion is not derived, by §1's own derivation. Its steps carry over word for word: the
  decision is include or exclude; at the operating point the two tie, since no grade 4 signature has
  two multi-input ports at all (check, `signatures`: 0 of 233 signatures in the 195 productions; and
  none is mixed); off it the menus rule would rank inclusion higher. §1 concludes from those steps,
  for the single-input case, "So neither option is published … Neither the clause nor its exclusion
  reaches a later production without that derivation." For the multi-input case the published (H)
  carries the inclusion to a later production with no derivation. That is review 10 F1's defect with
  the inclusion in place of the exclusion, at the place the new definition leaves out, and the note
  holds two live versions of the principle.
- The tools disagree with the words there, too. `count` refuses a signature with two multi-input
  ports, but as an unwritten count ("a signature with two variadic ports; the count by sort is not
  written for it"), not because no reading is stated. §6 step 5 has the record refuse only a mixed
  signature. So on such a production the published law states a legal set, the record does not
  refuse the family on the law, and the counter stops for a reason that treats the law as stated and only the count as missing.
- On grade 4 it changes no count, selection or e. It is blocking for the reason review 10 F1 was:
  the fix changes the words of the published reading (§1's definition, which §4's decision, §6 steps
  2 and 5, the `pick-fixed-ports` (H) option, the parts table, the index row and note 100's status
  line and banner use).
- **For a pass:** state every reading only where no port shares its sort with a multi-input port
  (for example "a signature is mixed if a multi-input port shares its sort with another port"), so
  that no law is stated wherever one carrier could fill two runs or a single-input port and a run;
  have §6 step 5 refuse those families; and give `count`'s refusal for two multi-input ports of one
  sort the "no reading is stated there" reason. Or derive, in §1, why sharing between runs is
  decided when sharing between a single-input port and a run is not. Rebuild the drafts whose A1
  changes with the tool.

## Editorial

**E1. §1 names A4's first exit for the clause but neither takes that exit's consequence nor builds
the part with the tool.**

- `research-asks.md` A4's first exit: "The objective is infinite, or ties, for every option at the
  operating point. Then the objective does not rank this decision where the game runs. The pending
  decision becomes the objective itself for that regime. That is Claude's research note …, restarted
  at A1". `ask.py` prints the same for that verdict.
- §1 says "So this is A4's first exit", but the objective does rank on mixed signatures, by §1's own
  sentence ("the menus rule would rank inclusion higher"), so there is no missing objective for that
  regime to restart on, and §1 restarts nothing. What §1 describes is that grade 4 has no decision to
  take here: no grade 4 production needs a law on a mixed signature. That is A1's exit ("with no
  pending decision there is no ask"), and the decision becomes pending when a production first
  mixes.
- The note's opening says "Each part is built by `research-asks.md` A1–A4 with `procedure/ask.py`",
  and the parts table lists four parts with drafts; §1's derivation ("Derived by A4") has no A1
  record and no draft.
- Effect: none. Under A1's exit the outcome is the one §1 states: no law on a mixed signature, the
  family refused until a derivation decides.
- **For a pass:** name A1's exit (or say why the first exit applies and what restarts), and either
  list the clause as a part with a draft or say that it is not one.

**E2. The drafts carry the unmixed qualifier on one option only.**

- §1: "Every ordered reading below is stated on unmixed signatures only". §5's interim: "distinct
  carriers, length at most n_s, on an unmixed signature".
- In `pick-fixed-ports` only the (H) option says "on a signature with no single-input and
  multi-input port of one sort"; (H₂¹) to (H⁻) do not. In `pick-star-ports` no option does, and its
  (H), "a '*' list of pairwise distinct carriers, length at most n_s: the interim", read on a mixed
  signature admits a run carrier bound at a single-input port. `pick-star-size-bound`'s status quo
  states the interim's limits without the qualifier too.
- Effect: none on grade 4, where every signature is unmixed, and the drafts are not published.
- **For a pass:** carry the qualifier (as F1 settles it) into each draft option that states a
  reading, or say once in each draft's A1 that every option is stated on unmixed signatures. The
  drafts are rebuilt for F1 anyway.

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Reviews 1–2 (all findings and the process note) | Yes, as reviews 3 to 10 found; round 6 does not reopen them |
| Review 3 F1, review 4 F2, review 5 F2, review 6 F2, review 7 F1, review 8 F1, review 9 E1, review 10 F1 (the cross-reuse clause; two live versions of (H)) | **In part.** Between a single-input port and a run it is resolved: (H) and every reading are stated on unmixed signatures only, §4's decision, §6 steps 2, 4 and 5, the `pick-fixed-ports` (H) option, the index row and note 100's status line and banner say so, and `count` refuses a mixed signature with "no reading is stated there" (`counter_check.json`, reproduced). Left: F1 (two runs of one sort), and the wording items E1 and E2 |
| Review 3 F2, review 4 F1 (search price row) | Yes |
| Review 3 F3 (§6 and the renderer) | Yes |
| Review 3 F4, review 4 F4, review 5 S3, review 6 S4 (note 100 and `bindings.py` wording) | Yes: "proposes", "in review", "undecided interim"; the banner says note 100's names are its own |
| Review 3 F5, review 4 S5, review 5 F1, review 6 F1 (the restart, its draft, its status quo) | Yes |
| Review 4 F3 (`*` status quo) | Yes |
| Review 5 S1, review 7 S1, review 8 S2 (which drafts hold the rows) | Yes |
| Review 5 S4 (the interim's reason) | Yes |
| Review 5 S5 (A4's exits and an unattained supremum) | Handed on to note 105, as §5 says |
| Review 6 F3, S1–S3 | Yes, as reviews 7 to 10 found |
| Review 7 F2, review 8 S1 (the readings' words against the counter) | Yes; now checked by `counter_check.py` itself (review 10 S1's row) |
| Review 7 S2, S3, S4, S5; review 8 S3, S4, S5, S6 | Yes, as reviews 9 and 10 found; unchanged by round 6 |
| Review 9 E2, review 10 S1 (`counter_check.py` an oracle of the counting, not the words) | Yes. `WORDS` writes each reading from §1's table, and I read each predicate against it: (H₂¹) at most one carrier used twice and none more, (H₂) at most twice, (H₃) three times, (H⁻) any; all four distinct within a bounded port and within a `*` list of length ≤ n_s; (H) any bounded run, a distinct `*` list of length ≤ n_s; (H*) any `*` list of length ≤ n_s; (H_D) of length ≤ the display's carriers. The closure is its own `closure()`. The script reads `bindings.LAWS` only for its key names (the `readings` line), which do not enter any count. 10,906 comparisons, no disagreement, reproduced byte for byte |
| Review 9 E3 (stale accounts of the counter) | Yes: note 100 §3 strikes the old line and points at note 104 §1 and `counter_check.py`; `count`'s docstring and the module docstring point at note 104 §1; the `dd` term is gone, and `per_option.json` and `readings_eval.json` reproduce unchanged |
| Review 10 F2 ((H*_r)'s words) | Yes: §1 and the `pick-star-ports` option say "each carrier at most r times", and §5 now gives the reason (H*_r) equals (H*) at r ≥ n_s |
| Review 10 S2 (`free-commits` cites a measurement of round 4's entries) | Yes: the row cites review 10's `free` on the current entries; `LAWS` is unchanged in round 6, and I reran it: under all seven readings 0 contexts with every legal act correct, least e 0.5 over required commits, no type selecting otherwise than `readings_eval.py` |

## Checked (holds)

- **Figures reproduce.** `counter_check.py`: 176 rules, 10,906 comparisons, no disagreement, both
  made-up mixed signatures refused under every reading with the new message (byte for byte).
  `per_option.py`, with and without symmetries, reproduces `per_option.json` exactly. `readings_eval.py`
  reproduces `readings_eval.json` exactly. `theta_repeats.py 3000` reproduces `theta_repeats.json`
  (301,698 instances, 7,531,996 steps, 22,302 unsolved, 253,576 steps with a carrier at two fixed
  ports in four types; the files differ only by a final newline). `pick_orders.py`: 5,329 steps;
  1,142 `inv_fixed`, 435 `inv_variadic`, 679 `inv_fixed_changes`, 147 `repeat_fixed`.
  `fallback_s.py`: (S) refuses 119 families net, 142.833 of 154, beyond 1.917.
- **No grade 4 signature is mixed** (check, `signatures`: 0 of 233 in 195 productions), so §1's tie
  at the operating point and §6 step 5's "no grade 4 signature is mixed" hold.
- **The drafts are the tool's.** All five replay through `ask.py` byte for byte; A4's messages are the
  exits §§3–5 state; the size-bound draft holds A1, and an A2 with an unsourced `size-bound` row is
  refused with the message §5 quotes, leaving the draft unchanged.
- **§§3–5 in substance.** Unchanged from round 5 apart from the qualifier and (H*_r): §3 and §4 take
  A4's second exit correctly, §5 the unattained supremum (handed on to note 105). F1 concerns what (H)
  says on signatures grade 4 does not have, not this ranking.
- **Process.** Round 6 rederives after round 5's patch (note 103 R2, research, not yet a decision).
  The defect commit also carries two side items in the same files, which its message says; note 103
  R3 is not adopted, so this is not a finding. `bindings.py` is a `grade4-tools` file, not in
  `procedure/kernel.json`, and off the pipeline's path. `procedure/verify.py` on `310d3c42`: 0
  errors. No decision mentioning note 104 is in `decisions.md`, `TRANSLATE.md` or CLAUDE.md.
- **Rules 9 and 10.** No ask is sent; nothing in the note is subject content.

## Handed on

- None beyond note 104 §6's hand-on to the translate stage and review 5 S5's to the research-asks
  construction (note 105), which the note records.
