# Theory review 18 of note 104: what ranks the readings of an ordered pick (round 9, reader B)

- **Reviewer:** thread "Review note 104 round 9 (reviewer B)", reader B of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading. Numbered 18: reader A of a round takes the odd number and reader B the
  even one (round 8 was reviews 15 and 16), so reader A of this round takes 17.
- **Not read:** reader A's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at round 9, the one
  commit `b377aa57` ("mixed production voids ports candidates"), merged at `3486ac9b`. With it the
  changed draft `docs/ask-drafts/pick-mixed-signatures.json` and the theory index row; the unchanged
  drafts `pick-set-or-ordered`, `pick-fixed-ports`, `pick-star-ports`, `pick-star-size-bound` and
  `pick-reading`; `content/grade4/procedure/tools/bindings.py`; every file in
  `docs/theory/104-measurements/`; note 100's status line; and what changed since round 8 in the
  note's sources (`git diff 0c6aee64 3486ac9b`: `procedure/durations.py` and note 111 only).
- **Checked against:**
  - `docs/research-asks.md` A1 (the record, "the status quo, the option that runs now and keeps
    running if nothing is learned", the exit), A2–A4, and `procedure/ask.py` (the status quo must be
    one of the options; the A2 and A4 exit messages);
  - note 15 §7.18 rules 6–11, rule 7(d) in particular; decision 2026-11-30 "A family refused under
    rule 7(d) is a reported obstruction"; `procedure/check.py`'s refusal test (lines 509–546: a
    refused type needs a "rule 7(d):" reason and no candidate that is feasible and not `ineligible`;
    `ineligible` is read per candidate);
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus); notes 23 C3, 25 C3; the
    resolution of problem 38 §§1, 3; notes 78 (§§3, 7.2), 80 (§3.1, rule 6), 99 (in progress), 100,
    102 res. (§§9.2, 10), 111 (in progress); brainstorm 08 §5; `procedure/durations.py` (its
    `extra_options` term, which the `price` row quotes, is unchanged by the two durations commits
    since round 8);
  - CLAUDE.md rules 1–3, 9–13 and "Never leave two live versions"; the decisions log (no entry enters
    note 104; the two entries added since round 8 are about durations and do not touch the `price`
    row's quotation); decisions 2026-11-26 "Review findings are measured defects …" and 2026-11-30
    "Reviews run until clean";
  - every finding of reviews 1 to 16 of note 104.
- **Method:**
  - In a scratch tree of `3486ac9b` with both `104-measurements` patches applied, from
    `content/grade4/procedure`, I reran `counter_check.py`, `per_option.py` (with and without
    `--no-symmetries`), `readings_eval.py .`, `theta_repeats.py 3000`,
    `100-measurements/pick_orders.py` and `fallback_s.py`, and compared each with its committed output
    or the figure the note states.
  - In a second, clean scratch tree of `3486ac9b` I replayed all six drafts through `ask.py` with
    review 16's script
    ([`104-ordered-pick-objective-review-16-check.py`](104-ordered-pick-objective-review-16-check.py)
    `drafts`: each draft removed, rebuilt by `new` and `set` from its stored steps, compared byte for
    byte), which also runs §5's size-bound restart to its A2 refusal. In the first tree I ran the same
    script's `persig` (what `bindings.count` does on a made-up production with one mixed and one
    unmixed signature, at a display only the unmixed one can fill). No new script was needed, so this
    review adds none.
  - `procedure/verify.py` at `3486ac9b`: 0 errors, 14 warnings, none on note 104.
  - I read each changed sentence against the finding it answers, read the rest of the note for text
    the change left behind, and grepped the note, the drafts, note 100, the index, `bindings.py` and
    `TRANSLATE.md` for the old wording ("candidates there", "ineligible there", "a mixed signature is
    refused", "treats every signature alike").

## Question

Does round 9 resolve every finding of reviews 1 to 16, follow `research-asks.md` exactly, and do its
claims, figures and drafts hold? Round 9 claims (commit `b377aa57`, editorial only):
- the refusal reads per production: every `ports` candidate of a type whose production has any mixed
  signature is ineligible, as `bindings.count` and the record's per-candidate eligibility express
  (reviews 15 E1, 16 E1);
- the clause record's status quo is "no law on a mixed signature", what runs once §§3–4 are entered,
  not (S) (review 16 E2);
- the parts table says the same (review 16 E3).

## Verdict

**Accepted (clean): no blocking finding and no editorial finding.** Every figure, the Θ sample,
`counter_check`, all six drafts and A2's refusal reproduce. Reviews 15 E1 and 16 E1 to E3 are resolved,
and with them the parts of reviews 13 E1 and 14 E1 that round 8 left open. Nothing in round 9 changes a
decision §§3–4 would enter, the law §6 step 2 publishes, or any figure.

## Blocking findings (would change a decision or the published law)

None.

## Editorial findings

None.

## Process notes (not findings)

- **The status quo is a future state, and that is A1's own case here.** A1 defines the status quo as
  "the option that runs now and keeps running if nothing is learned". On a mixed signature no option
  meets both halves: (S) runs now but stops when §§3–4 enter whatever is learned about the clause
  (§3's decision is not scoped to unmixed signatures), and "no law" keeps running but runs only once
  §§3–4 enter. The record takes the second and says the first in so many words ("which is what runs on
  a mixed signature once §§3–4 are entered (until then (S) runs on every signature, and §3 separates
  it)"), which is the first remedy review 16 E2 offered and the same treatment §§4–5 give (S). The
  record matters only when a mixed production is added, and its build would then start from what is
  running at that time. So this holds; I note it because the draft's own `status_quo` string says only
  "(what runs once note 104 §§3-4 are entered)" and leaves the (S) interval to the note.
- **"No law" as an option no longer reads as an undecided selection** (review 13 E2's complaint). It is
  now the status quo, and A1's exit leaves the status quo running, so the parts table's result ("no law
  stated; a type whose production has a mixed signature has no eligible `ports` candidate") is the
  exit's consequence, not one of the record's options taken without a derivation.
- **Per production is the reading the hand-on's own tool fixes.** Step 4 has the record call
  `bindings.count`, and `count` refuses the whole production: on a production with signatures
  `[number, word]` and `[number, number*]`, at a display of one number and one word that only the
  unmixed signature can fill, it refuses under all seven `LAWS` entries with the mixed-signature
  message (review 16 check, `persig`, rerun). A per-display reading would need `count` changed, which
  the note does not propose. 19 of the 189 types with a `ports` candidate have a production with more
  than one signature (same check); none is mixed.
- **For the translate stage (already in §6's hand-on, not a new item).** `count` refuses by
  `SystemExit`, so the record's wiring has to test a production for a mixed signature and mark its
  `ports` candidates `ineligible` before it calls `count`, or a mixed production would stop the run
  instead of being recorded as step 5 says. Unreachable on grade 4 (0 of 233 signatures mixed).
- Round 9 is one commit labelled "Patched", after round 8 was rederived (note 103 R2, research, not a
  decision); the rounds table records reviews 15 and 16 and the index row says "round 9, patched".

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Reviews 1–12 (every finding and process note) | Yes, as reviews 13 to 16 found; round 9 changes none of the texts they settled (the diff touches only §1's record and its closing sentence, §6 step 5, the parts table's last row, the status line and rounds table, the index row and `pick-mixed-signatures`) |
| Review 13 E1, review 14 E1 (step 5 refused the whole type) | Yes. Round 8 resolved the refusal itself; round 9 resolves the remaining part (below) |
| Review 13 E2 (an option too many in the clause's record) | Yes. The option the note's outcome takes is now the status quo, so A1's exit leaves it running (process note above) |
| Review 13 E3, review 14 E2 (the size bound's qualifier) | Yes, unchanged since round 8; `pick-star-size-bound` replays byte for byte |
| Review 15 E1, review 16 E1 (type or signature) | Yes. Step 5: "every `ports` candidate of a type whose production has a mixed signature (any one of its signatures) is ineligible, as `bindings.count` refuses the whole production"; §1's closing sentence says the same. The reason given, a candidate is eligible or not as a whole (`check.py` reads `ineligible` per candidate) and `count` refuses the whole production, is what review 15 E1's pass asked for, and it agrees with what `count` does, as review 16 E1's pass asked (`persig`, rerun) |
| Review 16 E2 (the record's status quo) | Yes. Options: no law on a mixed signature (status quo); include; exclude. The status quo is what runs once §§3–4 enter, and the note says (S) runs until then and §3 separates it. The draft was rebuilt: it replays through `ask.py` byte for byte, so the status quo is one of the options |
| Review 16 E3 (the parts table) | Yes. The last row reads "no law stated; a type whose production has a mixed signature has no eligible `ports` candidate" |
| Review 5 S5 (A4's exits and an unattained supremum) | Handed on to note 111 (in progress), as §5 says; note 111's two changes since round 8 are to its own history and §3 and do not touch the case §5 cites ("an unbounded part", §2). Not a finding on this note |

## Checked (holds)

- **Figures reproduce.** `counter_check.py`: byte for byte with `counter_check.json` (176 rules,
  10,906 comparisons, no disagreement; 233 grade 4 signatures, none mixed; the three made-up mixed
  signatures refused under every reading). `per_option.py` and `readings_eval.py .`: byte for byte;
  without the declared symmetries `per_option.py` gives the same pairwise figures (8/141, 17/217,
  8/141, 1/4, 44/1,040, 44/1,033; against (H) 18/221 and 9/145; 1,086 populated `*` contexts; none
  above). `pick_orders.py`: 5,329 steps; 1,142 `inv_fixed`, 435 `inv_variadic`, 679
  `inv_fixed_changes`, 147 `repeat_fixed`. `fallback_s.py`: (S) refuses 119 families net, 142.833 of
  154, beyond 1.917. `theta_repeats.py 3000`: identical to `theta_repeats.json` but for the file's final newline
  (301,698 instances, 22,302 draws with no instance).
- **The drafts are the tool's.** All six replay through `ask.py` byte for byte. `pick-set-or-ordered`
  and `pick-fixed-ports` end on "the derivation decides", `pick-star-ports` and `pick-reading` on the
  first exit, and `pick-star-size-bound` and `pick-mixed-signatures` hold A1 only. An A2 with an
  unsourced `size-bound` row is refused with the message §5 quotes, and the draft is left unchanged.
- **No two live versions.** No text in the note, the drafts, note 100, the index, `bindings.py` or
  `TRANSLATE.md` keeps round 8's "a type's `ports` candidates there", "a mixed signature is refused" as
  the part's result, or (S) as the clause record's status quo.
- **§6 "what runs now".** The record's `refused` still lists only `cnt.choose` and `fac.pick_side`,
  lost weight 1.917 of 154 (`translation.json`, unchanged since round 8).
- **§§2–5 in substance.** Unchanged from round 8. The `price` row's quotation of `durations.py`
  ("`extra_options`: at a decision, its number of options minus one") still stands after the two
  durations commits since round 8. Note 99 is still in progress, so §2's reason for not taking rule
  11's e as the objective holds.
- **No decision entered early.** No entry of `decisions.md`, nor `TRANSLATE.md` or CLAUDE.md, enters
  note 104. `verify.py`: 0 errors.
- **Rules 9 and 10.** No ask is sent; nothing in the note is subject content.

## Handed on

- None beyond note 104 §6's hand-on to the translate stage and review 5 S5's to the research-asks
  construction (note 111), which the note records.
