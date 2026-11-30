# Theory review 14 of note 104: what ranks the readings of an ordered pick (round 7, reader B)

- **Reviewer:** thread "Review note 104 round 7 (reviewer B)", reader B of round 7 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading. Numbered 14: reader A of a round takes the odd number and reader B the
  even one, so reader A of this round takes 13.
- **Not read:** reader A's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at round 7, merged at
  `facfa7e6`: the defect commit `2c0d8b7a` ("mixed = two ports of a sort, one a list") and the side
  commit `b1c2191b` ("the clause is recorded at A1's exit"). The brief named them `ca1fea94` and
  `9a01436d`; no such objects are in the repository, and these two are the round's commits on main
  (same subjects, both ancestors of `facfa7e6`). With them: the drafts `docs/ask-drafts/pick-fixed-ports.json`,
  `pick-set-or-ordered.json`, `pick-star-ports.json`, `pick-star-size-bound.json` and the new
  `pick-mixed-signatures.json`; `content/grade4/procedure/tools/bindings.py`; `104-measurements/counter_check.py`
  and `counter_check.json`; [note 100](../../theory/100-binding-counts-grade4-resolution.md)'s status line
  and §2 item 4 banner; the theory index row.
- **Checked against:**
  - `docs/research-asks.md` A1 (its input, record and exit), A2–A4, and `procedure/ask.py` (A1's
    required fields, the A2 and A4 exit messages);
  - note 15 §7.18 rules 6–11 (7(d) in particular); decision 2026-11-30 "A family refused under rule
    7(d) is a reported obstruction" and `procedure/check.py`'s translate refusals (lines 509–545);
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus); notes 23 C3, 25 C3; the
    resolution of problem 38 §§1, 3; notes 78, 80, 99, 100; note 69 §4;
  - grade 4's `translate.py` CONVENTIONS `laws` (which templates bind the ports and which one
    carrier) and `productions.py` SORTS;
  - CLAUDE.md rules 1–3, 9–13 and "Never leave two live versions"; the decisions log (no entry
    mentions note 104);
  - every finding of reviews 1 to 12 of note 104.
- **Method:**
  - In a scratch tree of `facfa7e6` with both `104-measurements` patches applied I reran
    `counter_check.py`, `per_option.py` (with and without the declared symmetries),
    `readings_eval.py`, `theta_repeats.py 3000`, `100-measurements/pick_orders.py` and
    `fallback_s.py`, and compared each with its committed output or the figure the note cites.
  - I measured with
    [`104-ordered-pick-objective-review-14-check.py`](104-ordered-pick-objective-review-14-check.py)
    (same directory; run as its docstring says): `drafts` (all six drafts replayed through `ask.py`,
    and the size-bound restart to its A2 refusal), `refuse` (`count` on mixed signatures
    `counter_check.py` does not try, and on an unmixed one with two lists), `onecands` (types whose
    candidates include a template that binds one carrier as well as one that binds the ports).
  - I read every place the round changed against the text of the finding it answers, and grepped the
    tree for the old definition's wording.

## Question

Does round 7 resolve every finding of reviews 1 to 12, follow `research-asks.md` exactly, and do its
claims, figures and drafts hold? Round 7 claims:
- "mixed" is now two ports of one sort of which one takes a list, so two list ports of one sort are
  mixed; `count` refuses every mixed signature with the clause's reason; 0 of grade 4's 233 signatures
  are mixed (review 12 F1);
- each draft's `decided` states the restriction to unmixed signatures (reviews 11 E2, 12 E2);
- the clause has its own A1-only draft and stops at A1's exit (reviews 11 E1, 12 E1);
- §6 step 5's refusal of a type on a mixed signature is a rule 7(d) refusal, with a "rule 7(d):"
  reason and its lost weight (review 11 E3).

## Verdict

**Not accepted.** No blocking finding; two editorial findings (E1, E2). Nothing here changes a
decision §§3–4 would enter or the law §6 step 2 publishes. Every figure, the Θ sample,
`counter_check` and all six drafts reproduce, and A2's refusal for the size bound is the one §5
quotes. Review 12 F1, reviews 11 and 12 E1 are resolved; review 11 E3 and the E2s are resolved in
part (E1 and E2 below). By decision 2026-11-30 "Reviews run until clean", the round is not clean
while E1 and E2 stand.

## Blocking findings (would change a decision or the published law)

None.

## Editorial findings

**E1. §6 step 5 refuses every type whose production has a mixed signature, but rule 7(d) refuses only
a type with no feasible eligible template, and grade 4 has types whose other templates do not read the
`ports` law.**

- Step 5: "A type whose production has a mixed signature is refused under rule 7(d) too: no law is
  published there, so its `ports` candidates are ineligible." §1: "the record refuses the type (§6
  step 5)". The `pick-mixed-signatures` option: "the record refuses the type under rule 7(d)".
- The premise gives only that the type's `ports` candidates are ineligible. Rule 7(d) "refuses a type
  with no feasible template" (decision 2026-11-30 "A family refused under rule 7(d) is a reported
  obstruction", Why), and `check.py` fails a record whose refused type "has a feasible candidate …;
  only a type with none is refused (rule 7(d))" (lines 522–531).
- A type can have candidates whose pick does not bind the ports: `translate.py`'s laws give
  `card-drop`, `gap-drop`, `place-drop`, `slot-fill` and `tile-to-cell` `"binds": "one"` ("one visible
  carrier whose value is of the sort of the step type's first port"), so the `ports` law does not
  enter their legal bindings. On grade 4's record (check, `onecands`), 33 of the 190 types have
  candidates of both kinds, and 9 of them have a feasible, eligible one-carrier candidate
  (`card.largest_left`, `card.put`, `card.smallest_left`, `ord.next`, `ord.place`, `pv.all_zero`,
  `pv.ones`, `pv.place_of`, `pv.zero_out`); `card.largest_left` is §2's `*` port instance.
- So if a production like these gained a mixed signature, step 5 carried out as written would either
  write a refusal `check.py` rejects, or, with the check bypassed, refuse a type and its families'
  weight that rule 7(d) keeps, through a template that needs no `ports` law.
- Effect: none on grade 4 (no signature is mixed). It is the hand-on's text the translate stage would
  carry out, as review 11 E3 was.
- **For a pass:** say in step 5 (and in §1 and the draft option) that a mixed signature makes the
  type's `ports` candidates ineligible, and that the type is refused under rule 7(d), with its reason
  and lost weight, only when no other candidate is feasible and eligible.

**E2. `pick-star-size-bound`'s `decided` attaches the unmixed qualifier to rule 6.**

- It reads: "… a finite grammar of lists (a length or repetition limit) published under rule 6 of an
  unmixed signature (no two ports of one sort of which one takes a list); none is stated on a mixed one
  (note 104 §1)". Rule 6 is not "of" a signature; the qualifier belongs to the `*` port ("the size
  bound on a '*' port's menu … of an unmixed signature"), as §5's restart says ("Decided: the size
  bound on a `*` port's menu, on an unmixed signature").
- The other two drafts place it correctly ("at a '*' port of an unmixed signature", "bounded
  multi-input ports of an unmixed signature").
- Effect: none on any count or exit; the draft is A1 only and not published.
- **For a pass:** move the qualifier after "a '*' port's menu" and rebuild the draft with `ask.py`.

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Reviews 1–10 (all findings and process notes) | Yes, as reviews 11 and 12 found; round 7 changes none of the texts they settled, apart from the qualifier below |
| Review 12 F1 (two list ports of one sort; with review 3 F1, 4 F2, 5 F2, 6 F2, 7 F1, 8 F1, 9 E1, 10 F1, the cross-reuse clause) | **Yes.** §1 defines mixed as "two ports of one sort of which at least one takes a list", and §4's and §5's records, §6 steps 2 and 5, the drafts' `decided`, the parts table, the index row, note 100's status line and banner, and `bindings.py`'s docstrings use it. `count` tests it before the two-variadic test, so every mixed signature is refused with "no reading is stated there": the three made-up signatures in `counter_check.json`, and two `*` ports of one sort and two `word{1,2}` ports (check, `refuse`); two `*` ports of different sorts, which are unmixed, keep "the count by sort is not written for it", which is now true (a law is stated there, the count is not). Grade 4: 0 of 233 signatures mixed, reproduced. No old wording ("single-input and multi-input port of one sort") is left outside the reviews. `productions.py`'s sorts are disjoint predicates, so "of one sort" by name is the only way one carrier can fit two ports |
| Review 11 E1, review 12 E1 (the clause's exit and its draft) | Yes. §1 names A1's exit with its text, the `pick-mixed-signatures` draft holds an A1 with landing files, options and status quo, the tool replays it byte for byte, and the parts table lists it |
| Review 11 E2, review 12 E2 (the qualifier on every reading in the drafts) | **In part.** `pick-fixed-ports`, `pick-star-ports` and `pick-star-size-bound` state it once in `decided`, and the (H) option no longer carries a second copy. Left: E2 (its place in the size-bound `decided`) |
| Review 11 E3 (§6 step 5's refusal in the record's form) | **In part.** Step 5 now calls it a rule 7(d) refusal, with a "rule 7(d):" reason and its lost weight, as `check.py` and the decision read them. Left: E1 (it refuses types rule 7(d) keeps) |
| Review 11 process note (side items in the defect commit) | Not a finding then, and round 7 splits them: the defect commit carries review 12 F1 and the E2s; the side commit carries the E1s and review 11 E3 |

## Checked (holds)

- **Figures reproduce.** `counter_check.py`: byte for byte (176 rules, 10,906 comparisons, no
  disagreement, 233 grade 4 signatures, none mixed, three made-up mixed signatures refused under every
  reading). `per_option.py` with and without symmetries and `readings_eval.py` reproduce their JSON
  exactly. `theta_repeats.py 3000` reproduces `theta_repeats.json` (301,698 instances, 7,531,996 steps, 22,302 unsolved). `pick_orders.py`: 5,329 steps; 1,142
  `inv_fixed`, 435 `inv_variadic`, 679 `inv_fixed_changes`, 147 `repeat_fixed`. `fallback_s.py`: (S)
  refuses 119 families net, 142.833 of 154, beyond 1.917.
- **The drafts are the tool's.** All six replay through `ask.py` byte for byte (check, `drafts`). The
  three A4 drafts end on the exits §§3–5 name; `pick-star-size-bound` and `pick-mixed-signatures` hold
  A1 only; an A2 with an unsourced `size-bound` row is refused with the message §5 quotes, leaving the
  draft unchanged.
- **A1's exit is the right one.** `research-asks.md` A1's input is "a rule that a build needs and
  nothing supplies"; no grade 4 production has a mixed signature, so no build needs the clause, and
  "with no pending decision there is no ask". §1 publishes neither the clause nor its exclusion, which
  is what that exit leaves.
- **§§3–5 in substance.** Unchanged from round 6 apart from the qualifier's wording; §3 and §4 take
  A4's second exit, §5 the unattained supremum, handed on to note 105.
- **Process.** Round 7 is labelled patched, after round 6 was rederived (note 103 R2, research, not
  yet a decision). `bindings.py` is a grade 4 tool file, not in `procedure/kernel.json`,
  and off the pipeline's path. `procedure/verify.py` at `facfa7e6`: 0 errors.
- **Rules 9 and 10.** No ask is sent; nothing in the note is subject content.

## Handed on

- None beyond note 104 §6's hand-on to the translate stage and review 5 S5's to the research-asks
  construction (note 105), which the note records.
