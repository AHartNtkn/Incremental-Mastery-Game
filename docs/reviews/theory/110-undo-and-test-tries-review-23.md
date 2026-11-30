# Theory review 23 of note 110: bounding every act at a commit site, undo and the test's cap (round 12, reader A)

- **Reviewer:** thread "Review notes 112 r2 and 110 r12 (reviewer A)", reader A of round 12 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)"). Numbered 23: reader A of a round takes the odd number.
- **Not read:** reader B's review of this round (review 24). I did not look for it before recording
  this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `29d82547`. That is
  the round 12 defect commit `2350961c` (note 103 R2 method (a)) and the side commits `2a8882a0` (the
  Governs line) and `29d82547` (the pointer in note 68 §4 item 1), confirmed with `git log` as the
  latest commits touching the note and its pointer. Also its index row, the drafts
  [`undo-lessons-tests.json`](../../ask-drafts/undo-lessons-tests.json) and
  [`undo-guide.json`](../../ask-drafts/undo-guide.json), and the decision 2026-11-30 "Interim item
  bounds while note 110 is open" (`d882a4af`, reasons revised in `2350961c`) with the code it lands.
- **Checked against:**
  - reviews [21](110-undo-and-test-tries-review-21.md) (`a617e558`) and
    [22](110-undo-and-test-tries-review-22.md) (`00a51a55`), read in full, finding by finding
    (table at the end);
  - note 103 R2, R3; note 107 R1; note 105 as adopted (R3, R5, R7; R8 briefs 3 and 5); notes 109 §2
    and 111 ("What runs", case 3) as they stand on main (both in review); note 68 §4, §5; note 75 §2;
    note 46 R3 and §5; note 42 Q2 step 1; note 44 items 1, 2 and 4; note 15 §7.9 item 4; theory 69
    §4; `docs/research-asks.md` (A1's status quo, A2's exit, A5 "Its terms, quoted") and
    `procedure/ask.py`;
  - the decisions on three tries (2026-11-26), 2026-11-23 "Assessment is honest", 2026-11-24
    "Interfaces never perform a step that is a skill" and "Skill tests use declarative dragging by
    default", 2026-11-26 "The session log marks each act …", and the 2026-11-30 durations entries;
  - [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `29bdcbc4`, on which 4e
    item 2 waits, and my review 3 of it;
  - the code: `interfaces/src/engine/session.ts`, `interfaces/scripts/compile_items.ts`,
    `interfaces/src/engine/gates.ts` (G5), `interfaces/src/engine/compile.test.ts`,
    `game/src/ui/ItemRunner.tsx`, `game/src/content/stub.ts` and `fallback.ts`,
    `procedure/durations.py`.
- **Method.** Reading, plus three runs. Nothing they write is committed.
  1. `python3 procedure/ask.py next` on both drafts. `undo-lessons-tests` reports A2's exit with the
     reason the note gives (R1, R2), and holds steps A1 and A2 only. `undo-guide` reports A4
     "the derivation decides".
  2. `npx vitest run src/engine/compile.test.ts` in `interfaces/`: 23 of 23 pass. These include the
     new test of F1 at the budget, a refused typed entry with nothing logged, no undo, Done again
     only after a kept commit, and the refusal of an infinite budget.
  3. A reading of every branch of `Session.closed`, `offers`, `canUndo`, `doneOffered`, `commit`,
     `undo` and `submit`, and of the game runner's buttons, against rules 1, 3 to 7 and the interim
     entry (below).

## Question

Does round 12 resolve reviews 21 and 22? Is the interim of 2026-11-30 a lawful placement under note
109 and note 111's "What runs", and does the code match it? With note 112 now declaring a range,
read fresh, does the note follow its governing texts?

## Verdict

**Fail.** No blocking finding. Five editorial findings (E1 to E5). By note 107 R1 they fail the round
on their own.

**What holds.**
- **Review 21 B1 is resolved.** 4d now states that note 75 §2 restricts only the pairwise order to
  equal gain. It records the two readings of the regret at unequal gain: R1, the gain-level
  shortfall, and R2, Blackwell's constant term, with note 46 §5's expansion. It shows that the
  three-tries decision chose neither, since it applied regret only where gains were equal. The draft
  stops at A2's exit with `ask.py stop` (method 1), which is `research-asks.md` A5's rule for "two
  readings of the sources give different values". R1 ties and R2 is not derived, so the values can
  differ, and A2 is the right exit. 68 §4's two halves are both traced to the one centring premise,
  and the 68 pointer now names both.
- **Review 22 B1 is resolved.** 3c and rule 3 fix only what the deadline derives: an undo gives
  nothing back, so the count is accepted commits. They leave "accepted" against "accepted and undos"
  to the undo decision. 4e no longer says U0 runs. It names the interim, says it is a placement and
  not derived, and gives its cost.
- **The interim is a lawful placement on the texts that bind now, and it meets the bound that notes
  109 and 111 state.**
  - *What runs is not U0.* U0 is infinite (note 44 item 4: "cannot support a hard wall-clock
    guarantee"), and the durations decision refuses every item while the session bounds no undo, so
    the game had no priced item. `research-asks.md` A1 defines the status quo as "the option that runs
    now". For an A2 exit, no adopted text says S must keep running. Note 105 R4 and R8 say so only for
    A5's exit and for a draft that failed its readers.
  - *The bound.* Note 111 "What runs" (in review) bounds a setting that replaces S: "not an option
    that fails a constraint row while a feasible option could run there, and not one that another
    option dominates while an undominated feasible option could run there". Note 109 §2 item 5 also
    asks that it be "made meanwhile … without a source and stated as such, with its cost (what each
    other undominated option attains over it)". U3 is feasible: it is finite and meets 3c's deadline.
    It is undominated: at L−, with a player who undoes, U3 holds the node and an accepted-cap option
    does not, under R1 and R2 alike. The entry states it as unsourced and gives a cost (E2 on its
    completeness).
  - *Not resting on notes in review.* The entry's reasons were revised to argue the bound directly
    from note 44 item 4 and domination, "not on their adoption". That answers review 22 B1's second
    route. The argument is the one 109 §2 items 1, 2 and 5 make, so the entry and the notes agree
    where both speak. Under R1 the restart would be 111 case 3 (S out, one tied class, one member
    landed), and under R2 109's position, and U3 meets the bound in both.
  - *It does not decide 110's question.* The entry says so, and 4e takes U3 as the restart's S.
- **The code matches the interim and rules 1 and 3 to 7.**
  - `UNDO_CAP` is 0 in every mode, so `canUndo` is always false. Undo is not shown in the game runner
    or the viewer, and `undo()` returns false with nothing logged.
  - `accepted` counts accepted commits. `closed` withholds every offer once `accepted ≥ budget` (F1),
    and a commit made there returns its reason with nothing logged and no refusal counted at a site.
    The reason is the same on passing and failing states, as 3c and 4a ask.
  - In a lesson, `doneOffered` is false after a failed submission until a kept commit or an undo; a
    refused commit does not reset it, which is 3e. A guide offers Done only once the walk is done. A
    test keeps its one submission. A passing submission ends the item in every mode.
  - The session refuses a budget that is not a whole number of at least 1 (rule 4). The game's stub
    and fallback items declare budget 1.
  - The game runner shows "N of budget moves left", or the reason once closed (4e, handed on).
  - The compiler publishes `cap.kept_at_commit`, `cap.done_after_act` and `cap.undo` per mode. No
    items.json is stored (the interfaces stage has not run; `pipeline.py status grade4`), so no
    stored output is stale.
  - Can a lesson be stuck with no undo? That would be a failed Done, no offers and no end. At
    `accepted = budget` every alive method is complete (3c, "A lesson"), so the state passes and its
    first Done ends the item. Below the budget, an enabled step of an alive method stays offered.
    This holds under today's offers. Under 69 §4's offers it is the compiler's account to keep.
- **Note 112's range does not yet change 110.** My review 3 of note 112 fails it (B1 to B3). So 4e's
  wait on a sourced range stands, and 110 rightly does not apply (iv).

## Editorial findings

- **E1. 4e item 2 is scoped "Under R1", but note 112 §5 claims its range separates under both
  readings.** 4e: "Under R1, a narrower declared range … for how the practice item's encoding depends
  on the kept record". Note 112 §5: "U3's regret is 0 at every law … under both readings". If that
  holds, a sourced range is enough under R1 or R2, and the two inputs are alternatives, as 4e's next
  line ("With either, the construction restarts at A1") already treats them. Drop "Under R1" or say
  that the range would settle the comparison under either reading.
- **E2. The interim's cost leaves out the completion and order laws.** 4e and the decision entry
  give the cost as one node "at L+ or a method law", or "at a law where encoding needs either an undo
  in the practice record or a method that only a switch reaches". 4d itself folds in note 112 §3,
  which finds a third kind: Li, which encodes on a kept record that does not complete a method (on
  167 items any accepted-cap undo makes the record incomplete), and order. Note 109 §2 item 5's bound
  asks for "what each other undominated option attains over it". Add these laws to the cost in 4e
  and in the entry. The bound of one node does not change.
- **E3. 4d's paragraph on decisions that assume undo still says only the guide has `cap.undo` 0.**
  "Where `cap.undo` is 0 (the guide), they have no object." Under the interim `cap.undo` is 0 in
  every mode (4e; `UNDO_CAP`), so today both decisions have no object anywhere. The change also
  removed the test of the second decision's clause ("undo past the wrong commit: acts are marked by
  the verdict again") from `compile.test.ts`. Say that the interim leaves them idle in every mode
  meanwhile, and hand on that the test returns with any option that offers undo.
- **E4. `session.ts`'s comment on `UNDO_CAP` still rests the interim on note 109.** "so a finite
  member of 110 4d's tied class runs in its place (note 109 §2 items 1, 2 and 5)". The revised entry
  says it "does not rest on their adoption". Point the comment at the entry's own argument (note 44
  item 4 and domination). This is a governed file (Governs line), and 4e lists what the session
  carries.
- **E5. A side item in the defect commit.** `2350961c` also revises the decision entry's reasons
  ("The decision entry's reasons no longer rest on notes 109 and 111"). That is a citation or side
  item outside the note's question. Note 103 R3 puts those "as two separate commits", as the round
  did for the Governs line and the 68 pointer. Record it as such for M14, or move such changes to
  the side commit in the next round.

## Handed on

- **Durations builder:** `procedure/durations.py` still prices a test at `kept = budget + 1`
  ("theory 110 §4a open"), and its docstring says the same. Under F1, which the session now runs, no
  commit is made past the budget. The price is high by one commit, and §4a no longer holds the
  question. 4e hands this on. No durations output is stored, so nothing priced is stale yet.
- **Note 112:** 4e item 2 waits on it. See review 3 of note 112.

## Earlier rounds' findings

| Finding | Status at `29d82547` |
|---|---|
| Review 21 B1 (regret at unequal gain defined; tie not derived) | Resolved: two readings recorded, A2's exit taken with `ask.py stop`, 68 §4's halves both traced to the centring, pointer restated. |
| Review 21 E1 (stale "undo with previews" disposals) | Resolved: no "undo with previews" left in either draft; `undo-lessons-tests` now holds A1 and A2, and its disposals name `forcing graph`. |
| Review 21 E2 (L8's "31 items") | Resolved: "at most 31". |
| Review 21 E3 ("less than one node in gain") | Resolved: "(0, b) is below (one node, ·) in the lexicographic order". |
| Review 21 E4 (durations quote in no row) | Resolved: the draft quotes the sentence. |
| Review 21 E5 (lesson leg's gaps) | Resolved: M's lesson leg is stated in 4d (167 items). |
| Review 21 E6 (citation items; adoption of the 68 strike) | Resolved: side commits `2a8882a0` and `29d82547`; the Governs line names 68 §4 item 1 for the adopting commit. A new side item in the defect commit is E5 here. |
| Review 22 B1 (rule 3 lands part of the open decision) | Resolved: the primed/unprimed choice is left to the undo decision; the interim U3 is named as what runs, unsourced, with its cost (E2 on the cost). |
| Review 22 E1 (4a's stale sentences) | Resolved: "4d excludes U0, U1, U2 and U8, and does not rank the rest"; the channel names U5, U6, U7, U9 and primed. |
| Review 22 E2 (guide's per-item bound) | Resolved (U8 added to `undo-guide`, A4 still "separated"; method 1). |
| Review 22 E3 (68 §4 strike at adoption) | Resolved: in the Governs line and 4e. |
| Review 22 E4 (units in the test leg) | Resolved: the test leg changes no option's gain, and time and observation are terms of h. |
| Reviews 21 and 22, handed on (durations; session) | Session: carried by the interim. Durations: open (Handed on). |

## Live instances

None of E1 to E5 changes a stored output or what the game does. E1 to E3 and E5 are text in the note
or the decision entry. E4 is a code comment. The game runs as the interim states (What holds). The
one live difference found is handed on rather than a finding: `durations.py` would price a test one
commit high, but it has no stored output.
