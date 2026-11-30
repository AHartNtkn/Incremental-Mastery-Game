# Theory review 15 of note 104: what ranks the readings of an ordered pick (round 8, reader A)

- **Reviewer:** thread "Review note 104 round 8 (reviewer A)", reader A of round 8 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading. Numbered 15: reader A takes the odd number of a round (rounds 1 to 7 were
  reviews 1–2 to 13–14), so reader B of this round takes 16.
- **Not read:** reader B's review of this round. None was on main when this was recorded.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at round 8, the one
  commit `404352ee` ("a mixed signature voids ports candidates"), merged at `0c6aee64`; the note, the
  drafts and the measurements are the same at both (`git diff 404352ee 0c6aee64`). With it the changed
  drafts `docs/ask-drafts/pick-mixed-signatures.json` and `pick-star-size-bound.json`, the unchanged
  `pick-set-or-ordered.json`, `pick-fixed-ports.json`, `pick-star-ports.json` and `pick-reading.json`,
  the theory index row, note 100's status line and §2 item 4 banner, `content/grade4/procedure/tools/bindings.py`,
  and every file in `docs/theory/104-measurements/`.
- **Checked against:**
  - `docs/research-asks.md` A1 (input, record, status quo, exit), A2, A3 and A4 (one part per option,
    the simplest instance and the operating point, the exits) and `procedure/ask.py`;
  - note 15 §7.18 rules 6–11, rule 7(d) in particular; decision 2026-11-30 "A family refused under
    rule 7(d) is a reported obstruction" and `procedure/check.py`'s `refusals` (lines 509–546: a
    refused type needs a "rule 7(d):" reason and no candidate that is feasible and not `ineligible`);
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus); notes 23 C3, 25 C3; the
    resolution of problem 38 §§1, 3; notes 78 (§§3, 7.2), 80 (§3.1, rule 6), 99 (in progress), 100,
    102 res. (§§9.2, 10), 103 (R2, R3; research), 111 (in progress); brainstorm 08 §5;
    `procedure/durations.py`;
  - decisions 2026-11-30 "Reviews run until clean", "Note 91 adopted …", and the log as a whole (no
    entry enters note 104);
  - CLAUDE.md rules 1–3, 9–13 and "Never leave two live versions";
  - every finding of reviews 1 to 14 of note 104.
- **Method:**
  - In a scratch worktree of `0c6aee64` with both `104-measurements` patches applied I reran
    `counter_check.py`, `readings_eval.py .`, `per_option.py` (with and without `--no-symmetries`),
    `theta_repeats.py 3000`, `100-measurements/pick_orders.py` and `fallback_s.py`, and compared each
    with its committed output or the figure the note states.
  - In a second, clean worktree of `0c6aee64` I replayed all six drafts through `ask.py` with review
    14's `drafts` check (each draft removed, rebuilt by `new` and `set` from its stored steps, compared
    byte for byte), which also runs §5's size-bound restart to its A2 refusal; and ran
    `procedure/verify.py` (0 errors, 14 warnings, none on note 104).
  - With [`104-ordered-pick-objective-review-15-check.py`](104-ordered-pick-objective-review-15-check.py)
    (same directory; run as its docstring says), `multisig`: the `ports` types whose production
    declares several signatures, and the fields a recorded candidate carries.
  - I read each changed sentence against the finding it answers and grepped the note, the drafts, note
    100, the index and `bindings.py` for the old wording ("refuses the type", "state no law").

## Question

Does round 8 resolve every finding of reviews 1 to 14, follow `research-asks.md` exactly, and do its
claims, figures and drafts hold? Round 8 claims (commit `404352ee`):
- on a mixed signature only the type's `ports` candidates are ineligible, its other candidates stand,
  and the type is refused only as rule 7(d) refuses any type (reviews 13 E1, 14 E1);
- the clause's A1 record drops "state no law on a mixed signature", which is the consequence of A1's
  exit and not an option (review 13 E2);
- `pick-star-size-bound`'s `decided` attaches "unmixed" to the `*` port's menu (reviews 13 E3, 14 E2).

## Verdict

**Not accepted:** no blocking finding, and one editorial finding (E1). Nothing here changes a decision
§§3–4 would enter, the law §6 step 2 publishes, or any figure. Every figure, the Θ sample,
`counter_check`, all six drafts and A2's refusal reproduce. Reviews 13 E2 and E3 and 14 E2 are
resolved, and the first part of reviews 13 E1 and 14 E1 is; E1 below is the part of review 13 E1 that
round 8 leaves open. By decision 2026-11-30 "Reviews run until clean", the round is not clean while E1
stands.

## Blocking findings (would change a decision or the published law)

None.

## Editorial findings

**E1. §6 step 5 makes "a type's `ports` candidates there" ineligible, and does not say whether "there"
is the type or only the mixed signature, which the record cannot express and which refuses different
families.**

- Step 5: "On a mixed signature no `ports` law is published, so a type's `ports` candidates there are
  ineligible; its other candidates … are untouched." §1: "the record makes the type's `ports`
  candidates ineligible there (§6 step 5)".
- Review 13 E1's "For a pass" asked for this in so many words: "Whether a production with one mixed
  signature among several makes every `ports` candidate of the type ineligible, or only bindings on
  that signature, should be said too, since a production may have several signatures (233 in 195)."
  Round 8's commit lists review 13 E1 as resolved, but the text answers only its first part.
- Why the two readings differ. `ineligible` is a field of a candidate of a type (`translation.json`
  `candidates.types[r][i]`; its fields are `carrier`, `e`, `e_declared`, `ineligible`, `mode`,
  `template`; check, `multisig`), and `check.py` reads it per candidate. So:
  - if "there" is the type, every `ports` candidate of a type with one mixed signature is ineligible,
    and the type is refused under rule 7(d) with all its families unless a non-`ports` candidate is
    left;
  - if "there" is only that signature, the record has no field for it; the `ports` candidates stay
    eligible, and only the steps bound on that signature have no law, so step 5's first sentence
    (rule 7(a) at every trace step) refuses only the families whose traces use that signature.
- On the current record 19 of the 189 types with a `ports` candidate have a production with several
  signatures (`ans.state` has 11), and 16 of them have no feasible eligible candidate that does not
  pick `ports` (check, `multisig`). For any of those, the two readings of step 5 refuse different sets
  of families with different lost weight.
- Effect: none on grade 4 (no signature is mixed). It is the hand-on's text the translate stage would
  carry out, as reviews 11 E3 and 13 E1 were.
- **For a pass:** say in step 5 (and §1's sentence) which of the two it is, with the reason (for
  example, whether one template must serve every occurrence of the type, or how the record would mark
  a candidate ineligible on one signature only).

## Process notes (not findings)

- Round 8 is one commit labelled "Rederived (note 103 R2)", and its message classes every item as
  editorial. Note 103 R2 (alternation) speaks of defect fixes and R3 asks for defect and side fixes in
  separate commits. Note 103 is research, not a decision, so this is not a finding; the alternation
  (6 rederived, 7 patched, 8 rederived) is kept, and M14's counter should class round 8's items.
- The parts table's "a mixed signature is refused" (the row for §1) means `bindings.count` refuses the
  signature, as §1 says, not that the record refuses a type; it reads correctly beside §1.
- `bindings.py` and the `104-measurements` scripts are unchanged by round 8; `bindings.py` is not in
  `procedure/kernel.json` and needs no blessing.

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Reviews 1–12 (every finding and process note) | Yes, as reviews 13 and 14 found; round 8 changes none of the texts they settled |
| Review 13 E1, review 14 E1 (§6 step 5 refused the whole type on a mixed signature) | **In part.** Step 5 and §1 now make only the `ports` candidates ineligible, keep the other candidates ("a template whose pick binds one carrier, for example"), and refuse the type only "when no candidate is left feasible and eligible", with a "rule 7(d):" reason and the lost weight, which is `check.py`'s `refusals` test and the decision's. The draft option that refused the type is gone. Left: E1 (review 13 E1's second part, the type or the signature) |
| Review 13 E2 (the record's fourth option) | Yes. §1's record and `pick-mixed-signatures` list three options, (S), include and exclude, with (S) as status quo. §1 reaches "no law on a mixed signature" from A1's exit ("So neither the clause nor its exclusion is published. Every reading here … is stated on unmixed signatures only"), since any reading stated there would have to include or exclude the clause; that is the second remedy review 13 E2 allowed ("say why taking it is not a decision of this record") |
| Review 13 E3, review 14 E2 (the size-bound `decided`) | Yes. It now reads "The size bound on a '*' port's menu under an ordered pick, on an unmixed signature (…): rule 9's N, or a finite grammar of lists … published under rule 6", matching §5's "Decided: the size bound on a `*` port's menu, on an unmixed signature". The draft replays through `ask.py` byte for byte |
| Review 5 S5 (A4's exits and an unattained supremum) | Handed on, now to note 111 (in progress), as §5 says; not a finding on this note |

## Checked (holds)

- **Figures reproduce.** `counter_check.py`: byte for byte with `counter_check.json` (176 rules, 10,906
  comparisons, no disagreement, 233 grade 4 signatures, none mixed, the three made-up mixed signatures
  refused under every reading). `readings_eval.py .` and `per_option.py`: byte for byte; without the
  declared symmetries `per_option.py` gives the same figures. `theta_repeats.py 3000`: identical to
  `theta_repeats.json` but for the file's final newline (301,698 instances, 22,302 unsolved).
  `pick_orders.py`: 5,329 steps; 1,142 `inv_fixed`, 435 `inv_variadic`, 679 `inv_fixed_changes`, 147
  `repeat_fixed` in four types. `fallback_s.py`: (S) refuses 119 families net, 142.833 of 154, beyond
  1.917.
- **The drafts are the tool's.** All six replay through `ask.py` byte for byte. `pick-set-or-ordered`
  and `pick-fixed-ports` end on "the derivation decides", `pick-star-ports` and `pick-reading` on the
  first exit, and `pick-star-size-bound` and `pick-mixed-signatures` hold A1 only. An A2 with an
  unsourced `size-bound` row is refused with the message §5 quotes, and the draft is left unchanged.
- **No two live versions.** No text in the note, the drafts, note 100, the index or `bindings.py`
  still says the record refuses a type on a mixed signature or lists "state no law" as an option.
- **§§2–5 in substance.** Unchanged from round 7. The A2 rows' quotations still stand in their
  sources (notes 23, 25, 38, 78, 80, 102, brainstorm 08 §5, `durations.py`, decisions.md). Note 99 is
  still in progress, so §2's reason for not taking rule 11's e as the objective holds.
- **No decision entered early.** No entry of `decisions.md`, nor `TRANSLATE.md` or CLAUDE.md, enters
  note 104. `procedure/verify.py` at `0c6aee64`: 0 errors.
- **Rules 9 and 10.** No ask is sent; nothing in the note is subject content.

## Handed on

- None beyond note 104 §6's hand-on to the translate stage and review 5 S5's to the research-asks
  construction (note 111), which the note records.
