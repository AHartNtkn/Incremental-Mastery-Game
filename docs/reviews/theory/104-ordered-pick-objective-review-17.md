# Theory review 17 of note 104: what ranks the readings of an ordered pick (round 9, reader A)

- **Reviewer:** thread "Review note 104 round 9 (reviewer A)", reader A of round 9 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading. Numbered 17: reader A takes the odd number of a round (rounds 1 to 8 were
  reviews 1–2 to 15–16), so reader B of this round takes 18.
- **Not read:** reader B's review of this round. None was on main when this was recorded.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at round 9, the one
  commit `b377aa57` ("mixed production voids ports candidates"), merged at `3486ac9b`; the note, the
  drafts and the measurements are the same at both. With it the changed draft
  `docs/ask-drafts/pick-mixed-signatures.json`, the five unchanged drafts (`pick-set-or-ordered`,
  `pick-fixed-ports`, `pick-star-ports`, `pick-star-size-bound`, `pick-reading`), the theory index row,
  note 100's status line, `content/grade4/procedure/tools/bindings.py` (unchanged), and every file in
  `docs/theory/104-measurements/`.
- **Checked against:**
  - `docs/research-asks.md` A1 (the record: what is decided, where it lands, the options, the status
    quo "the option that runs now and keeps running if nothing is learned"; the exit), A2–A4, and
    `procedure/ask.py` (A1: "the status quo must be one of the options");
  - note 15 §7.18 rules 6–11, rule 7(d) in particular; decision 2026-11-30 "A family refused under
    rule 7(d) is a reported obstruction"; `procedure/check.py`'s `refusals` (lines 509–546: a refused
    type needs a "rule 7(d):" reason and no candidate that is feasible and not `ineligible`);
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus); notes 23 C3, 25 C3; the
    resolution of problem 38 §§1, 3; notes 78 (§§3, 7.2), 80 (§3.1, rule 6), 99 (in progress), 100,
    102 res.; note 111 (in progress, §2 cases and §4's reading of the drafts); brainstorm 08 §5;
    `procedure/durations.py` as changed since round 8 (`2b59fd40`; `extra_options` unchanged);
  - CLAUDE.md rules 1–3, 9–13 and "Never leave two live versions"; the decisions log (the entries
    added since round 8 govern `durations.py` only; no entry enters note 104);
  - every finding of reviews 1 to 16 of note 104.
- **Method:**
  - In a scratch worktree of `3486ac9b` with both `104-measurements` patches applied I reran
    `counter_check.py`, `per_option.py` (with and without `--no-symmetries`), `readings_eval.py .`,
    `theta_repeats.py 3000`, `100-measurements/pick_orders.py` and `fallback_s.py` (on
    `pick_orders.py`'s output), and compared each with its committed output or the figure the note
    states.
  - In a second, clean worktree of `3486ac9b` I replayed all six drafts through `ask.py` with review
    16's `drafts` check (each draft removed, rebuilt by `new` and `set` from its stored steps, compared
    byte for byte), which also runs §5's size-bound restart to its A2 refusal; and ran
    `procedure/verify.py` (0 errors, 14 warnings, none on note 104).
  - With [`104-ordered-pick-objective-review-17-check.py`](104-ordered-pick-objective-review-17-check.py)
    (same directory; run as its docstring says): `perprod` (round 9's per-production reading against
    `bindings.count` and the record's candidate fields) and `sq` (each draft's A1 status quo).
  - I read each changed sentence against the finding it answers, and grepped the note, the drafts, note
    100, the index and `bindings.py` for the round 8 wording ("candidates there", "a mixed signature is
    refused", "(S), which treats every signature alike").

## Question

Does round 9 resolve every finding of reviews 1 to 16, follow `research-asks.md` exactly, and do its
claims, figures and drafts hold? Round 9 claims (commit `b377aa57`, editorial only):
- §6 step 5 and §1 read per production: one mixed signature makes every `ports` candidate of the type
  ineligible, since a candidate is eligible or not as a whole and `bindings.count` refuses the whole
  production (reviews 15 E1, 16 E1);
- the clause record's status quo and first option are "no law on a mixed signature", what runs there
  once §§3–4 are entered, and not (S) (review 16 E2);
- the parts table's mixed-signature row says the type has no eligible `ports` candidate (review 16 E3).

## Verdict

**Accepted:** no blocking finding and no editorial finding. Every figure, the Θ sample,
`counter_check`, all six drafts and A2's refusal for the size bound reproduce. Reviews 15 E1, 16 E1,
16 E2 and 16 E3 are resolved, and no finding of reviews 1 to 14 is reopened. With reader B's review of
this round, decision 2026-11-30 "Reviews run until clean" decides whether the round is clean.

## Blocking findings (would change a decision or the published law)

None.

## Editorial findings

None.

## Process notes (not findings)

- **The clause record's status quo is stated for the time the record is used.** `research-asks.md`
  A1 defines the status quo as "the option that runs now and keeps running if nothing is learned", and
  `ask.py`'s A1 template writes "what runs now". Until §§3–4 are entered, (S) is what runs now on every
  signature; the record's status quo, "no law", runs from their entry on. The record says both ("until
  then (S) runs on every signature, and §3 separates it"), and it is only built "if a production with a
  mixed signature is added", which is after §§3–4 are entered, or the note did not pass and nothing
  here is used. So in every case where the record is built its status quo is what runs and keeps
  running, and A1's exit ("no pending decision") leaves exactly that state running, which is what
  review 13 E2 found missing in round 7. `pick-star-size-bound` already takes its status quo the same
  way (the interim, which runs only once §§3–4 are entered; check, `sq`), and reviews 13 to 16 accepted
  it. Not a finding; if note 111 or a later amendment of A1 states when "now" is for a record built
  after its note's decisions are entered, both records follow it.
- **Round 9 brings back "no law" as an option, which round 8 removed.** Review 13 E2 allowed it under
  its second remedy ("keep it and say why taking it is not a decision of this record"), and review 16
  E2's first remedy asked for it as both the status quo and an option. The record now gives the reason:
  it is "what runs on a mixed signature once §§3–4 are entered", which follows from §§4–5's records and
  decisions being stated on unmixed signatures only, and not from a choice here. No round 7 wording
  comes back with it: the option no longer "refuses the type", and the A1 exit still decides nothing.
- **The per-production reading has a stronger reason than the one given.** Step 5 rests it on the
  record (a candidate's `ineligible` is one field per candidate; the fields are `carrier`, `e`,
  `e_declared`, `ineligible`, `mode`, `template`; check, `perprod`) and on `bindings.count` (which
  refuses `zz.with_mixed`, the unmixed signature `[number, word]` plus a mixed `[number, number*]`, under
  every `LAWS` entry at a display only the unmixed signature can fill, and counts 1 for `zz.alone`, the
  unmixed signature by itself; check, `perprod`). Rule 7(b) gives the same reading independently: the
  template's table of alternatives must implement "exactly the registered production at its key, both
  directions", so a `ports` template serves every signature of the production, and one with no law
  cannot be implemented by it. Either reason suffices; the note's is correct as stated.
- **Where the clause record lands.** Its first option is stated in terms of candidates' eligibility,
  which `record.py` and `translate.py` write (check, `perprod`); `translate.py` is in the record's
  `lands`, and `record.py` is not. `record.py` applies the law that `TRANSLATE.md` and `translate.py`
  publish, as it does for §§3–4 (whose records list neither), so the result lands where the record
  says; the record's change is step 5's hand-on. Not a finding.
- Round 9 is labelled "Patched" after round 8 was rederived, as note 103 R2's alternation (research,
  not a decision) has it, and its one commit carries only the three findings it names. `bindings.py`
  and the `104-measurements` scripts are unchanged; `bindings.py` is not in `procedure/kernel.json`.

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Reviews 1–12 (every finding and process note) | Yes, as reviews 13 to 16 found; round 9 changes none of the texts they settled |
| Review 13 E1, review 14 E1 (step 5 refused the whole type on a mixed signature) | Yes. Step 5 keeps the type's non-`ports` candidates ("a template whose pick binds one carrier, for example") and refuses the type only "when no candidate is left feasible and eligible", with a "rule 7(d):" reason and the lost weight, which is `check.py`'s `refusals` test and the decision's. The second part of review 13 E1 is review 15 E1, below |
| Review 13 E2 (the record's fourth option) | Yes. The option is back as the record's status quo, with the reason review 13 E2's second remedy asked for (process notes) |
| Review 13 E3, review 14 E2 (the size-bound `decided`) | Yes, unchanged from round 8; the draft replays byte for byte |
| Review 15 E1, review 16 E1 (per type or per signature) | Yes. Step 5: "every `ports` candidate of a type whose production has a mixed signature (any one of its signatures) is ineligible, as `bindings.count` refuses the whole production", with the reason that "a candidate is eligible or not as a whole". §1's closing paragraph says the same, and so do the record's first option, the draft and the parts table. It agrees with `count`, which loops over every signature of the production and refuses if any is mixed (`bindings.py` lines 201–207; check, `perprod`). No text still says "candidates there" |
| Review 16 E2 (the status quo is not what keeps running) | Yes. The record's status quo is "no law", stated as what runs on a mixed signature once §§3–4 are entered, and it is one of the options (`ask.py` accepts the draft; check, `sq`). (S) is no longer an option, with "§3 separates it", as in §§4–5's records. See the process notes for "now" |
| Review 16 E3 (the parts table) | Yes. The row reads "no law stated; a type whose production has a mixed signature has no eligible `ports` candidate" |
| Review 5 S5 (A4's exits and an unattained supremum) | Handed on to note 111 (in progress), as §5 says. Note 111 at main reads `pick-star-ports` as its case 4 ("the first exit … S runs, dominated"), which is the "first exit with an unbounded part" §5 cites. Not a finding on this note |

## Checked (holds)

- **Figures reproduce.** `counter_check.py`: byte for byte with `counter_check.json` (176 rules, 10,906
  comparisons, no disagreement, 233 grade 4 signatures, none mixed, the three made-up mixed signatures
  refused under every reading). `per_option.py` and `readings_eval.py .`: byte for byte; without the
  declared symmetries `per_option.py` gives the same output. The pairs are §1's (8/141, 17/217, 8/141,
  1/4, 44/1,040, 44/1,033; against (H) 18/221, 18/221, 9/145; 1,086 populated `*` contexts).
  `pick_orders.py`: 5,329 steps; 1,142 `inv_fixed`, 435 `inv_variadic`, 679 `inv_fixed_changes`, 147
  `repeat_fixed` in `add.fact`, `frac.decide_same`, `frac.cmp_like` and `frac.via_numerators`.
  `fallback_s.py`: (S) refuses 119 families net, 142.833 of 154, beyond 1.917. `theta_repeats.py
  3000`: identical to `theta_repeats.json` but for the file's final newline (301,698 instances,
  7,531,996 steps, 22,302 unsolved).
- **The drafts are the tool's.** All six replay through `ask.py` byte for byte. `pick-set-or-ordered`
  and `pick-fixed-ports` end on "the derivation decides", `pick-star-ports` and `pick-reading` on the
  first exit, and `pick-star-size-bound` and `pick-mixed-signatures` hold A1 only. An A2 with an
  unsourced `size-bound` row is refused with the message §5 quotes, and the draft is left unchanged.
- **No two live versions.** No text in the note, the drafts, note 100, the index or `bindings.py` still
  reads per signature, still says "a mixed signature is refused" as the part's result, or gives (S) as
  the clause record's status quo.
- **§§2–5 in substance.** Unchanged from round 8. `durations.py` changed since round 8 (the longest
  scored execution with repeated wrong commits, and a failed Done after an act), but its one search
  term, `extra_options` ("at a decision, its number of options minus one"), is unchanged, so §2's
  `price` row and §4 step 2 stand. The other A2 sources are unchanged since round 8. Note 99 is still
  in progress, so §2's reason for not taking rule 11's e as the objective holds.
- **No decision entered early.** No entry of `decisions.md`, nor `TRANSLATE.md` or CLAUDE.md, enters
  note 104. `procedure/verify.py` at `3486ac9b`: 0 errors.
- **Rules 9 and 10.** No ask is sent; nothing in the note is subject content.

## Handed on

- None beyond note 104 §6's hand-on to the translate stage and review 5 S5's to the research-asks
  construction (note 111), which the note records.
