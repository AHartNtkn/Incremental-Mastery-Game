# Theory review 16 of note 104: what ranks the readings of an ordered pick (round 8, reader B)

- **Reviewer:** thread "Review note 104 round 8 (reviewer B)", reader B of round 8 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Generalist reading. Numbered 16: reader A of a round takes the odd number and reader B the
  even one, so reader A of this round takes 15.
- **Not read:** reader A's review of this round. I did not look for it before recording this.
- **Reviewed:** [note 104](../../theory/104-ordered-pick-objective-resolution.md) at round 8, merged at
  `0c6aee64`: the round's commit `404352ee` ("a mixed signature voids ports candidates"), and the
  pointer in §5 that `cecd2964` (note 105 round 12, a side item) changed after round 7 was reviewed.
  With them: the six drafts in `docs/ask-drafts/` (`pick-set-or-ordered`, `pick-fixed-ports`,
  `pick-star-ports`, `pick-star-size-bound`, `pick-mixed-signatures`, `pick-reading`);
  `content/grade4/procedure/tools/bindings.py`; `104-measurements/`; note 100's status line and §2
  item 4 banner; the theory index row.
- **Checked against:**
  - `docs/research-asks.md` A1 (input, record, status quo, exit), A2–A4, and `procedure/ask.py`
    (A1's fields: "the status quo must be one of the options"; the A2 and A4 exit messages);
  - note 15 §7.18 rules 6–11 (7(d) in particular); decision 2026-11-30 "A family refused under rule
    7(d) is a reported obstruction"; `procedure/check.py`'s translate refusals (`refusals`, lines
    509–545);
  - decision 2026-11-24 "Rules for composed skill tests (theory/25)" (Menus); notes 23 C3, 25 C3; the
    resolution of problem 38 §§1, 3; notes 78, 80, 99, 100; note 111 §2 (the cases §5 now points to);
  - grade 4's `translate.py` CONVENTIONS `laws` and `productions.py`;
  - CLAUDE.md rules 1–3, 9–13 and "Never leave two live versions"; the decisions log (no entry names
    note 104);
  - every finding of reviews 1 to 14 of note 104.
- **Method:**
  - In a scratch tree of `0c6aee64` with both `104-measurements` patches applied I reran
    `counter_check.py`, `per_option.py` (with and without the declared symmetries),
    `readings_eval.py`, `theta_repeats.py 3000`, `100-measurements/pick_orders.py` and
    `fallback_s.py`, and compared each with its committed output or the figure the note cites.
  - I measured with
    [`104-ordered-pick-objective-review-16-check.py`](104-ordered-pick-objective-review-16-check.py)
    (same directory; run as its docstring says): `drafts` (all six drafts replayed through `ask.py`
    in a clean tree of `0c6aee64`, and the size-bound restart to its A2 refusal), `persig` (grade 4
    productions with several signatures, and what `count` does on a production with one mixed and one
    unmixed signature), `onecands` (types with both `ports` and one-carrier candidates).
  - I read each changed place against the finding it answers, and the rest of the note for text the
    change left behind.

## Question

Does round 8 resolve every finding of reviews 1 to 14, follow `research-asks.md` exactly, and do its
claims, figures and drafts hold? Round 8 claims:
- on a mixed signature only the type's `ports` candidates are ineligible; its other candidates stand,
  and rule 7(d) refuses the type only when no feasible eligible candidate is left (reviews 13 E1,
  14 E1);
- the clause's A1 record drops the option "state no law on a mixed signature" (review 13 E2);
- `pick-star-size-bound`'s `decided` attaches "unmixed" to the `*` port's menu (reviews 13 E3, 14 E2).

## Verdict

**Not accepted.** No blocking finding; three editorial findings (E1 to E3). Nothing here changes a
decision §§3–4 would enter or the law §6 step 2 publishes. Every figure, the Θ sample,
`counter_check` and all six drafts reproduce, and A2's refusal for the size bound is the one §5
quotes. Reviews 13 E3 and 14 E2 are resolved; reviews 13 E1 and 14 E1 are resolved in part (E1
below); review 13 E2 is answered by its first remedy, but the answer leaves the record's status quo
wrong (E2). By decision 2026-11-30 "Reviews run until clean", the round is not clean while E1 to E3
stand.

## Blocking findings (would change a decision or the published law)

None.

## Editorial findings

**E1. Step 5 does not say whether one mixed signature makes the type's `ports` candidates ineligible
at every context, or only where that signature is used; the tool does the first.**

- Step 5: "On a mixed signature no `ports` law is published, so a type's `ports` candidates there are
  ineligible". §1: "the record makes the type's `ports` candidates ineligible there".
- Eligibility is a property of a candidate for its type (`check.py` reads `ineligible` per candidate),
  not of a signature. A production can have several signatures: 19 of grade 4's productions in types
  with a `ports` candidate have more than one (check, `persig`; `ans.state` has 11, `card.put` 3).
  So "there" leaves open whether a type whose production has one mixed signature among unmixed ones
  loses its `ports` candidates outright or keeps them at the contexts the unmixed signatures fill.
- `bindings.count`, which step 4 has the record call, refuses the whole production: on a made-up
  production with signatures `[number, word]` and `[number, number*]`, at a display of one number and
  one word that only the unmixed signature can fill, it refuses under every `LAWS` entry with the
  mixed-signature message (check, `persig`). So the text and the tool it hands on to can be read two
  ways, and the record built from step 5 could take either.
- Review 13 E1's "for a pass" asked for exactly this ("Whether a production with one mixed signature
  among several makes every `ports` candidate of the type ineligible, or only bindings on that
  signature, should be said too"); round 8 answered the rest of that finding.
- Effect: none on grade 4 (0 of 233 signatures mixed).
- **For a pass:** say which, in step 5 and §1, in agreement with what `count` does (or change `count`
  with the text).

**E2. The clause's record names (S) as its status quo, but (S) is not what keeps running on a mixed
signature once §§3–4 enter; what runs then is no longer among the record's options.**

- `research-asks.md` A1: the status quo is "the option that runs now and keeps running if nothing is
  learned"; `ask.py` requires it to be one of the options.
- §1's record: "Options: (S); include the clause; exclude it. Status quo: (S), which treats every
  signature alike." But §3's decision ("The pick is ordered") is not scoped to unmixed signatures, so
  when §§3–4 enter (S) runs on no signature, whether or not anything is learned about the clause. What
  runs on a mixed signature from then on is what §1 and §6 step 5 say: no `ports` law, `count` refuses,
  the type's `ports` candidates ineligible. Round 8 removed that state from the options (review 13 E2),
  so the record's options no longer contain what will be running.
- The record matters after this note: "If a production with a mixed signature is added, the decision
  becomes pending and is built from this record." That build would start from a status quo that no
  longer runs, and A4's comparison (and note 111's cases, which turn on the status quo) would be made
  against the wrong option.
- §§4–5's records handle the same situation by saying "(S), which is what runs; §3 separates it". The
  clause's record says neither that §3 separates (S) nor what replaces it.
- Effect: none on any count, selection, exit or published word; the draft is A1 only.
- **For a pass:** state in the record (and the draft, rebuilt with `ask.py`) what runs on a mixed
  signature once §§3–4 enter, as the status quo and an option, saying that it follows from §4's and
  §5's scope rather than from a choice made in this record (review 13 E2's second remedy); or keep
  (S) and say, as §§4–5 do, that §3 separates it and which option the later build takes as its status
  quo.

**E3. The parts table still gives the mixed-signature part's result as "a mixed signature is
refused".**

- Parts table, last row: "no law stated; a mixed signature is refused". Under round 7 this matched
  step 5 ("refused under rule 7(d) too"). Round 8 changed step 5 so that the type is not refused for a
  mixed signature, only its `ports` candidates become ineligible, but left the table.
- Read with the record in mind, "refused" is the word `check.py` and the 7(d) decision use for types
  and families, so the summary still says what round 8 withdrew. (`bindings.count` does refuse a mixed
  signature, but the row is the part's result for the build, not the counter's behaviour.)
- Effect: none on any count or exit.
- **For a pass:** say "no law stated; the type's `ports` candidates are ineligible there" (with E1's
  scope).

## Earlier findings, one by one

| Finding | Resolved? |
|---|---|
| Reviews 1–12 (every finding and process note) | Yes, as reviews 13 and 14 found; round 8 changes none of the texts they settled |
| Review 13 E1, review 14 E1 (step 5 refuses types rule 7(d) keeps) | **In part.** Step 5 and §1 now make only the `ports` candidates ineligible, leave the other candidates untouched, and refuse the type only "when no candidate is left feasible and eligible", with a "rule 7(d):" reason and lost weight, which is `check.py`'s refusal test (`refusals`: a refused type with a feasible, non-`ineligible` candidate fails). The nine types with a feasible eligible one-carrier candidate reproduce (check, `onecands`). Left: E1 (per signature or per type), which review 13 E1 asked for, and E3 (the parts table) |
| Review 13 E2 (an option too many in the clause's record) | **Answered, with a new defect.** The fourth option is gone from §1's record and the draft (replayed byte for byte). Left: E2 (the status quo is not what keeps running, and that state is not an option) |
| Review 13 E3, review 14 E2 (the size bound's qualifier) | **Yes.** `pick-star-size-bound`'s `decided` reads "The size bound on a '*' port's menu under an ordered pick, on an unmixed signature (…)", as §5's restart does; the draft replays byte for byte |
| Review 5 S5 (A4's exits and an unattained supremum) | Handed on; §5 now points to note 111 (moved there from note 105 R6 by `cecd2964`) and calls it "note 111's first exit with an unbounded part", which is note 111 §2 case 4 and its own reading of `pick-star-ports`. Not a finding on this note |

## Checked (holds)

- **Figures reproduce.** `counter_check.py`: byte for byte (176 rules, 10,906 comparisons, no
  disagreement, 233 grade 4 signatures, none mixed, the three made-up mixed signatures refused under
  every reading: a single-input with a `*` port, with a bounded port, and a `*` with a bounded port, as
  §1 says). `per_option.py` and `readings_eval.py` reproduce their JSON exactly; without symmetries
  `per_option.py` gives the same pairwise figures §1 cites. `pick_orders.py`: 5,329 steps; 1,142
  `inv_fixed`, 435 `inv_variadic`, 679 `inv_fixed_changes`, 147 `repeat_fixed`. `fallback_s.py`: (S)
  refuses 119 families net, 142.833 of 154, beyond 1.917. `theta_repeats.py 3000` reproduces
  `theta_repeats.json` (301,698 instances, 7,531,996 steps, 22,302 unsolved; the output differs only
  by a trailing newline).
- **The drafts are the tool's.** All six replay through `ask.py` byte for byte (check, `drafts`). The
  three A4 drafts end on the exits §§3–5 name; `pick-star-size-bound` and `pick-mixed-signatures` hold
  A1 only; an A2 with an unsourced `size-bound` row is refused with the message §5 quotes ("A2 exit:
  ['size-bound'] have no source that resolves. Each is a pending decision"), leaving the draft
  unchanged.
- **Step 5 now agrees with rule 7(d) and `check.py`.** Apart from E1's scope, the refusal it
  describes is the one `check.py` accepts: a type is refused only when every candidate is infeasible
  or ineligible, its reason starts "rule 7(d):", and its families name it.
- **§§3–5 in substance.** Unchanged from round 7; §3 and §4 take A4's second exit, §5 the unattained
  supremum. The interim and its stated cost are unchanged.
- **Process.** Round 8 is labelled rederived after round 7 was patched (note 103 R2, research, not
  yet a decision), and the rounds table records reviews 13 and 14. The defect commit carries only the
  three findings it names. `bindings.py` is unchanged this round. `procedure/verify.py` at `0c6aee64`:
  0 errors.
- **Rules 9 and 10.** No ask is sent; nothing in the note is subject content.

## Handed on

- None beyond note 104 §6's hand-on to the translate stage and review 5 S5's to the research-asks
  construction (note 111), which the note records.
