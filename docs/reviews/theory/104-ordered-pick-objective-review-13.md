# Theory review 13 of note 104: what ranks the readings of an ordered pick (round 7, reader A)

- **Reviewer:** thread "Review note 104 round 7 (reviewer A)", reader A of round 7 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading. Numbered 13: reader A takes the odd number of a round (rounds 1 to 6 were
  reviews 1–2 to 11–12), so reader B of this round takes 14.
- **Not read:** reader B's review of this round.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at `2c0d8b7a` (round 7,
  patched: the defect fix) and `b1c2191b` (side fixes), merged at `facfa7e6`. The brief named these
  commits `ca1fea94` and `9a01436d`; no such objects exist in the repository, and `2c0d8b7a` and
  `b1c2191b` are the two round 7 commits of the note (`git log` on the note and the new draft). Also
  that tree's drafts `docs/ask-drafts/pick-set-or-ordered.json`, `pick-fixed-ports.json`,
  `pick-star-ports.json`, `pick-star-size-bound.json`, the new `pick-mixed-signatures.json` and the
  unchanged `pick-reading.json`; the changed `content/grade4/procedure/tools/bindings.py`,
  `104-measurements/counter_check.py` and its JSON; the round's lines in
  [note 100](../../theory/100-binding-counts-grade4-resolution.md) (status line, §2 item 4 banner) and
  the theory index row.
- **Checked against:**
  - `docs/research-asks.md` A1 (its record and its exit), A2, A3 and A4 (one part per option, the
    simplest instance and the operating point, the three exits) and `procedure/ask.py`;
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus), note 25 C3 (a)–(c), note
    23 C3; the resolution of problem 38 §§1, 3; notes 78 (§§3, 4, 7.2, 7.3), 80 (§3.1, rule 6), 99
    (status), 100, 102 res. §§9.2, 9.3, 10, 103 R2 and R3; note 15 §7.18 rules 6–11;
  - decisions 2026-11-30 "A family refused under rule 7(d) is a reported obstruction" and `check.py`'s
    translate stage that reproduces it (`procedure/check.py` lines 509–546), "Note 91 adopted …",
    "Reviews run until clean", "Any thread may change a tool (note 92 C4)"; `procedure/kernel.json`
    and `owners.json`;
  - CLAUDE.md rules 1–3, 9–14 and "Never leave two live versions";
  - every finding of reviews 1 to 12 of note 104.
- **Method:**
  - In a scratch tree of `facfa7e6` with both `104-measurements` patches applied I reran
    `counter_check.py`, `per_option.py` (with and without the declared symmetries), `readings_eval.py`,
    `theta_repeats.py 3000`, `100-measurements/pick_orders.py` and `fallback_s.py`, and compared each
    with its committed output or the figure the note states.
  - In a second scratch tree of `facfa7e6` I removed each of the six drafts, rebuilt it with `ask.py
    new` and `set` from its committed steps, and compared the result byte for byte; then set the
    size-bound draft's A2 with an unsourced `size-bound` row.
  - With [`104-ordered-pick-objective-review-13-check.py`](104-ordered-pick-objective-review-13-check.py)
    (same directory; run as its docstring says): `signatures` (round 7's "mixed" over every
    production, read by a parser of its own), `refusal` (which types' candidates §6 step 5's refusal
    could reach while `check.py` requires them unrefused). `procedure/verify.py` on `facfa7e6`: 0
    errors.

## Question

Does round 7 resolve every finding of reviews 1 to 12, follow `research-asks.md` exactly, and do its
claims, figures and drafts hold? Round 7 claims:
- "mixed" now means two ports of one sort of which one takes a list, so two list ports of one sort are
  mixed too; `count` refuses every mixed signature with the clause's reason; 0 of grade 4's 233
  signatures are mixed (review 12 F1);
- each draft's `decided` restricts its readings to unmixed signatures (reviews 11 and 12 E2);
- the clause has its own A1-only draft and stops at A1's exit (reviews 11 and 12 E1);
- §6 step 5's refusal on a mixed signature is a rule 7(d) refusal, reported with its lost weight
  (review 11 E3).

## Verdict

**Not accepted:** no blocking finding, and three editorial findings (E1 to E3). Nothing here changes a
decision §§3–4 would enter or the law §6 step 2 publishes. Every figure, the Θ sample,
`counter_check`, the drafts and A2's refusal reproduce. Review 12 F1 is resolved: with round 7's
definition no reading is stated anywhere one carrier could fill two ports one of which is a list, and
every other place where a carrier could repeat (two single-input ports, within one bounded port,
within one `*` list) is decided by §4 or carried by §5's interim. By decision 2026-11-30 "Reviews run
until clean", the round is not clean while E1 to E3 stand.

## Blocking findings (would change a decision or the published law)

None.

## Editorial findings

**E1. §6 step 5 refuses the whole type on a mixed signature, which `check.py` fails whenever the type
has a feasible template that does not pick `ports`.**

- Step 5: "A type whose production has a mixed signature is refused under rule 7(d) too: no law is
  published there, so its `ports` candidates are ineligible."
- The premise gives only that the `ports` candidates are ineligible. Decision 2026-11-30 "A family
  refused under rule 7(d) is a reported obstruction" refuses a type only when it has "no candidate …
  that is feasible under rule 8 and eligible", and `check.py` fails the record otherwise ("type … is
  refused but has a feasible candidate …; only a type with none is refused (rule 7(d))", lines
  529–531). `fallback_s.py`'s own docstring makes the same distinction for (S): "a type all of whose
  candidates are `ports` templates is refused".
- On the current record 9 `ports` types have a feasible, eligible candidate whose template picks one
  carrier, not `ports` (check, `refusal`): `card.largest_left`, `card.put`, `card.smallest_left`,
  `ord.next` (card-drop), `ord.place` (gap-drop), `pv.all_zero`, `pv.ones`, `pv.zero_out`
  (tile-to-cell) and `pv.place_of` (place-drop). If any of them gained a mixed signature, step 5 as
  written would refuse it and its families with their weight, and `check.py` would refuse that record.
- Effect: none on grade 4 (no signature is mixed). It is the hand-on's text the translate stage would
  carry out, as review 11 E3 was.
- **For a pass:** say that on a mixed signature the type's `ports` candidates are ineligible, and that
  the type is refused under rule 7(d) (with a "rule 7(d):" reason and its families' lost weight) only
  when that leaves it no feasible, eligible candidate. Whether a production with one mixed signature
  among several makes every `ports` candidate of the type ineligible, or only bindings on that
  signature, should be said too, since a production may have several signatures (233 in 195).

**E2. The clause's record lists "state no law on a mixed signature" as an option, and the note then
does that while saying nothing decides the clause.**

- §1's record and `pick-mixed-signatures`: options "(S); include the clause; exclude it; state no law
  on a mixed signature", status quo (S). The exit taken is A1's ("with no pending decision there is no
  ask"), and §1 says "nothing here decides the clause".
- But the note's outcome on a mixed signature is exactly the fourth option (`count` refuses, the record
  refuses), and not the status quo, which is what A1's exit would leave running. So the record reads as
  if one of its options were taken without a derivation, which is the kind of undecided selection
  reviews 9 to 12 removed.
- What the note means is consistent: the fourth option is not an answer to "whether one carrier may be
  bound at both ports"; it is what §§3–4 leave where their decisions are not stated (their records and
  decisions are scoped to unmixed signatures). The record has one option too many.
- Effect: none on any count, selection or published word.
- **For a pass:** drop the fourth option from the record and the draft (rebuilt with `ask.py`), and say
  in §1 that "no law on a mixed signature" follows from §4's and §5's scope, not from this record; or
  keep it and say why taking it is not a decision of this record.

**E3. `pick-star-size-bound`'s `decided` attaches the restriction to the wrong phrase.**

- It reads "… or a finite grammar of lists (a length or repetition limit) published under rule 6 of an
  unmixed signature (no two ports of one sort of which one takes a list); none is stated on a mixed
  one (note 104 §1)". "Rule 6 of an unmixed signature" is not what is meant; §5's record says
  "Decided: the size bound on a `*` port's menu, on an unmixed signature."
- Effect: none; the draft is A1 only and is not published.
- **For a pass:** move the restriction after "menu" (as §5 has it) and rebuild the draft with `ask.py`.

## Process notes (not findings)

- The defect commit `2c0d8b7a` also carries reviews 11 and 12 E2 (the drafts' `decided`), which are
  editorial items; its message says so. Note 103 R3 (defect and side fixes in separate commits) is
  research, not a decision, so this is not a finding. The edits are the drafts' wording of F1's new
  definition, so they can fairly be read as part of the defect fix; M14's counter should class them
  either way.
- `bindings.py` is not in `procedure/kernel.json` or `owners.json`, and is off the pipeline's path, so
  its change needs no blessing.

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Reviews 1–10 (every finding and minor item) | Yes, as reviews 11 and 12 found; round 7 reopens none of them |
| Review 3 F1, review 4 F2, review 5 F2, review 6 F2, review 7 F1, review 8 F1, review 9 E1, review 10 F1, review 12 F1 (the cross-reuse clause, two live versions of (H)) | Yes. §1 defines mixed as "two ports of one sort of which at least one takes a list"; §1, the parts table, §4's record and decision, §5's records, the interim, §6 steps 2, 4 and 5, the `counter` row, the index row, note 100's status line and banner, and `bindings.py`'s docstrings all state the readings on unmixed signatures. `count` refuses every mixed signature with "no reading is stated there", before its "two variadic ports" refusal, so a two-list signature of one sort is now refused for the law, not for the count (`counter_check.json`, `zz.mix_two_lists`, reproduced). 0 of 233 signatures in 195 productions are mixed by an independent parse (check, `signatures`) |
| Review 11 E1, review 12 E1 (the clause decided "by A4") | Yes: the part has its own draft, `pick-mixed-signatures`, built by `ask.py` with A1's landing files and status quo, stops at A1's exit, and the parts table lists it. Residue: E2 (an option too many) |
| Review 11 E2, review 12 E2 (the drafts' qualifier) | Yes: `pick-fixed-ports`, `pick-star-ports` and `pick-star-size-bound` state the restriction in A1's `decided`, so it covers every option and status quo; the `counter` row of all three A2 drafts uses the new definition. Residue: E3 (the size-bound sentence) |
| Review 11 E3 (§6 step 5's refusal and `check.py`'s format) | In part: step 5 now names rule 7(d), the "rule 7(d):" reason and the lost weight. Residue: E1 (it refuses the type, not its `ports` candidates) |
| Review 5 S5 (A4's exits and an unattained supremum) | Handed on to note 105, as §5 says; not a finding on this note |

## Checked (holds)

- **Figures reproduce.** `counter_check.py`: byte for byte with `counter_check.json` (176 rules, 10,906
  comparisons, no disagreement, 233 grade 4 signatures, none mixed, three made-up mixed signatures
  refused under every reading with the new message). `per_option.py` with and without symmetries
  reproduces `per_option.json` exactly. `readings_eval.py` reproduces `readings_eval.json` byte for
  byte. `theta_repeats.py 3000` reproduces `theta_repeats.json` but for the file's final newline
  (301,698 instances, 7,531,996 steps, 22,302 unsolved, 253,576 steps with a carrier at two fixed
  ports in four types). `pick_orders.py`: 5,329 steps; 1,142 `inv_fixed`, 435 `inv_variadic`, 679
  `inv_fixed_changes`, 147 `repeat_fixed`. `fallback_s.py`: (S) refuses 119 families net, 142.833 of
  154, beyond 1.917.
- **The new definition is the code's.** `count` refuses when a list port shares its sort with any other
  port; `counter_check.py`'s `mixed` and my parser use the same condition, and the three agree on every
  grade 4 signature (none mixed). The only list tokens in grade 4 are `*` (89) and one `{1,2}`.
- **The drafts are the tool's.** All six replay through `ask.py` byte for byte; A4's messages are the
  exits §§3–5 state (the derivation decides for `pick-set-or-ordered` and `pick-fixed-ports`, the first
  exit for `pick-star-ports` and `pick-reading`); `pick-star-size-bound` and `pick-mixed-signatures`
  hold A1 only. Setting the size-bound draft's A2 with an unsourced `size-bound` row is refused with the
  message §5 quotes, leaving the draft unchanged.
- **§§3–5 in substance.** Unchanged from round 6 apart from the restriction's wording; §3 and §4 take
  A4's second exit correctly, §5 the unattained supremum. The A2 rows' quotations still stand in their
  sources (notes 25, 38, 78, 80 and 102, brainstorm 08 §5, decisions.md).
- **No decision entered early.** `decisions.md`, `TRANSLATE.md` and CLAUDE.md do not enter note 104.
  `procedure/verify.py` on `facfa7e6`: 0 errors.
- **Rules 9 and 10.** No ask is sent; nothing in the note is subject content.

## Handed on

- None beyond note 104 §6's own hand-on to the translate stage, and review 5 S5's to the research-asks
  construction (note 105), which the note records.
