# Theory review 25 of note 110: bounding every act at a commit site, undo and the test's cap (round 13, reader A)

- **Reviewer:** thread "Review notes 112 r3 and 110 r13 (reviewer A)", reader A of round 13 (decision
  2026-11-30 "Two independent reviewers read each review round of a theory note (note 96, note 92
  C2)", in force again after the revert of 2026-12-01). Numbered 25: reader A of a round takes the
  odd number.
- **Not read:** reader B's review of this round (review 26). I did not look for it before recording
  this.
- **Reviewed:** [note 110](../../theory/110-undo-and-test-tries-resolution.md) at `79a0d516`: the
  round 13 defect commit `e877fd3d` (note 103 R2 method (b), 4e's "What runs" re-derived) and the
  side commit `79a0d516` (note 109 §1's new bullet; the `UNDO_CAP` comment in `session.ts`), confirmed
  with `git log` as the latest commits touching the note, its pointer and the interim. Also its index
  row and the decision 2026-11-30 "Interim item bounds while note 110 is open" as amended in
  `e877fd3d`.
- **Checked against:**
  - reviews [23](110-undo-and-test-tries-review-23.md) and
    [24](110-undo-and-test-tries-review-24.md), read in full, finding by finding (table at the end);
  - `UNDERSTANDING.md` §2 and §3; CLAUDE.md rules 1, 2, 12, 13 and "Repo conventions" ("Never leave two
    live versions"); the decision 2026-12-01 "Revert the Nov 30 framing changes; note 15 §7 stays in
    procedure/P.md" (which puts the interim entry back in force);
  - `docs/research-asks.md` A1 (the status quo, "the option that runs now and keeps running if nothing
    is learned"), A5 and R8 item 5; note 105 as adopted (§3 item 2, R8 brief 5); notes 109 (all of it)
    and 111 ("What runs", "Leaves", cases 3 and 6, "When S is out and nothing is landed"), both
    research, not adopted; note 103 R2, R3; note 107 R1; note 113 R2;
  - note 46 §5 and R3; note 75 §2; note 44 item 4; note 68 §4, §5;
  - [note 112](../../theory/112-undo-encoding-sources-resolution.md) at `1dedc12f` (round 3), on which
    4e item 2 waits, and my review 5 of it;
  - `procedure/durations.py` and its commit `be4ad38b`; `interfaces/src/engine/session.ts`;
    `procedure/kernel.json`.
- **Method.** Reading, plus two runs. Nothing they write is committed.
  1. `python3 procedure/ask.py next` on both drafts: `undo-lessons-tests` reports A2's exit with R1
     and R2 as the note gives them; `undo-guide` reports A4 "the derivation decides".
  2. `python3 procedure/verify.py` at `1dedc12f`: 0 errors (14 warnings, none on these files).
  The vitest suite was not rerun: the only code change since review 23's run (23 of 23) is the
  `UNDO_CAP` comment, checked by its diff.

## Question

Does round 13 resolve reviews 23 and 24? With the interim in force again, is what 4e and the decision
entry now say runs licensed by the governing texts? Is the side edit to note 109 §1 note 110's author's
to make? Read fresh, does the note follow its governing texts?

## Verdict

**Fail.** One blocking finding (B1) and three editorial (E1 to E3), plus a finding on the side edit
to note 109 (S1).

**What holds.**
- **4e now states the governing texts truthfully.** It says that the adopted texts keep the excluded
  status quo running at a stopped draft, that no adopted text replaces it with an unsourced member,
  that note 44 item 4 excludes U0 without stopping it from running, and that neither 109 §2 item 5
  nor 111 case 3 is shown for this draft. That is review 24 B1's diagnosis, accepted. B1 here is what
  follows from the note's own account.
- **Review 23 E1 is resolved, and the new sentence is right.** 4e item 2: a range that held at each
  state "would settle the comparison under either reading". With M's gain at most U3's at every state,
  L− is still in the range, so each accepted-cap option's largest regret is one node, while U3's is at
  most (0, b), the test leg's bias at equal gain. 4d's own rule ("(0, b), below (one node, ·) in the
  lexicographic order") then ranks U3 first under R1, and under R2 the leading term node/(1 − β)
  decides. (E2 on note 112, which now says the opposite.)
- **4d's equal-gain and test-leg sentences** now count the test leg's bias in M's favour and show it
  sets no largest regret (review 24 E1). The cost in 4e and the decision entry names the laws on the
  kept record, Li among them (reviews 23 E2, 24 E2). The decisions that assume undo are idle in every
  mode, and the removed test is handed on (review 23 E3).
- **The code is as the interim states**, unchanged in behaviour since review 23. The `UNDO_CAP`
  comment now cites the route and 4e, and `session.ts` is blessed under the interim entry, which
  licenses it.
- **Method (b) and R3.** Round 12 patched, round 13 re-derives 4e's "What runs" whole, as note 103 R2
  alternates. Round 12's side item in its defect commit (review 23 E5) is recorded in the round entry.

## Blocking finding

### B1. By 4e's own account, the interim runs where the adopted texts keep the status quo, and nothing settles the conflict

**Where.** 4e, *What runs* (from "The decision 2026-11-30 … nevertheless places U3" to "the restart at
A1 takes whatever runs as its status quo"); the status line ("holding only as far as they rule on
it"); the index row; the decision entry's fourth paragraph ("This entry places U3 before either is
adopted … it holds only as far as they are adopted and rule on it").

**The defect.**
- **What the adopted texts say runs.** `research-asks.md` A1: the status quo is "the option that runs
  now and keeps running if nothing is learned". Note 105 R8 brief 5 (adopted): "Meanwhile the status
  quo runs, dominated or excluded, until note 111 lands a replacement or note 109 settles one". 4e
  quotes the second and adds: "No adopted text replaces an excluded status quo with an unsourced
  member (note 105 §3 item 2)."
- **What the note says runs.** U3, F1, Done after an act and a finite budget, placed "nevertheless …
  at the coordinator's request, by the route that note 109 §2 item 5 and note 111 … research", and
  "it holds only as far as they are adopted and rule on it".
- **The condition is not met, so on the note's own terms the interim does not hold now.** Neither note
  is adopted. And neither, as written, rules for it:
  - 4e itself finds 109 §2 item 5's case "not shown" (no other decision removes U0) and 111 case 3
    "not shown" (under R2 the leaf is not derived).
  - Both notes, where they do speak, say the opposite. 111 "What runs": "while no setting is landed,
    S is what runs"; keeping S then "is not a choice of S but the absence of a landing". 109 §2
    item 4: "While no setting is landed, S runs."
  So "holds only as far as they … rule on it" is a condition whose every current reading is false,
  attached to a setting that runs today.
- **Two live versions.** The decision entry now contradicts note 105 R8 brief 5 and A1 at this draft,
  says so, and supersedes neither. CLAUDE.md: "When a new rule supersedes old text, strike or banner
  the old text with a pointer in the same commit. Never leave two live versions." Where the texts
  conflict, "settle it from the results themselves … and record it where the conflict lives" (How to
  settle, step 2). The note records the conflict and does not settle it.
- **The request is not a source.** "At the coordinator's request" is the reason given for departing
  from the adopted text. A colleague's request is not a governing text (CLAUDE.md rule 1;
  `UNDERSTANDING.md` §2: the answer is derived, and "unsettled questions are research questions by
  default"). The question whether an excluded S at an A2 exit may be replaced before 109 or 111 lands
  is exactly the research those notes hold.
- **The other three settings.** F1, Done after an act and the finite budget are each "the one finite
  option §3 derives", which the second exit would land "once this note passes". 4e says they "run now
  under the same interim, before the note is adopted". They share the defect, lighter only in that
  their landing route exists once the note passes review.

**Live instance.** Yes. The game offers no undo in lessons and tests (`UNDO_CAP`), offers no commit at
the budget (`closed`), re-offers Done only after an act (`doneOffered`), and refuses a non-integer
budget. Since `be4ad38b`, `durations.py` prices every item from these caps, with the interim named as
its cause, so priced durations now rest on it too. Under the adopted texts, U0 and the other three
status quos would run, and `durations.py` would refuse every item.

**For a pass.** Make the note, the status line, the index row and the decision entry say one thing that
the governing texts license. One of:
- **Restore the status quo** as A1 and 105 R8 brief 5 say, naming the row each fails (note 44 item 4),
  with its cost stated (no priced item; `durations.py` refuses), until 109 or 111 lands a replacement
  or this note passes and lands the §3 settings. Or
- **Settle the conflict** by a decision that supersedes 105 R8 brief 5 and A1 for this position (an
  excluded S whose replacement, U3, is feasible and undominated), with its derivation from adopted
  results and the banner on the text it supersedes. That changes the ask construction, so it goes by
  `docs/workflow-correction.md`, and it is the question 109 and 111 research, so it is likely their
  round, not 110's. Or
- **Derive a landing.** Show the leaf is U3 under both readings (for example from a sourced per-state
  range, 4e item 2), so that the comparison is no longer at A2's exit and the second exit lands U3.

## Editorial findings

- **E1. "Handed on" describes the durations price as not yet re-landed.** 4e: `durations.py` "prices a
  test at budget + 1 (restored by the revert of 2026-12-01) … the durations builder re-lands it with
  the interim as its cause". `be4ad38b` ("durations: price a scored item at its budget (interim F1)",
  03:02:10) is the parent of `e877fd3d` (03:03:15): at the reviewed commit the test is priced at the
  budget, with the interim named as cause. Say that it was re-landed in `be4ad38b`. (By B1, that
  price now rests on the interim too.)
- **E2. 4e item 2 asserts the per-state result without its reason, and note 112 §5 now says the
  opposite.** 4e: a per-state range "would settle the comparison under either reading". Note 112 §5
  (`1dedc12f`): "even a per-state range would not separate the options". 110's sentence is right (What
  holds), but a reader of the two notes cannot tell which holds. Give the one-line reason: under such a
  range each accepted-cap option's largest regret is one node, at L−, and U3's is at most (0, b),
  which 4d ranks below it. My review 5 of note 112 (B1) raises the error on 112's side.
- **E3. "The leaf over all readings" is used of one reading.** 4e, *Which of their cases*: "Under R1
  the leaf over all readings is a tied class with S out, which is 111 case 3". In 111, the leaf over
  all readings is the one leaf taken across every reading, here R1 and R2 together. Under R1 alone it
  is R1's leaf. The point 4e makes (case 3 needs the leaf over both, and R2's is not derived) is right;
  the phrase says otherwise. Write "Under R1 the leaf is a tied class …; over both readings it is not
  derived, so case 3 is not shown".

## The side edit to note 109 §1 (`79a0d516`)

**S1. It is not a side item of note 110, and as written it makes note 109 contradict itself and note
110.** The coordinator asked whether this edit belongs to note 110's author. In my reading, no.
- **It is not a citation or side item.** Note 103 R3 separates fixes "to side or citation items" from
  defect fixes so that M14 counts a note's own defect fixes cleanly. A new stored instance in another
  open note is neither a citation nor a side claim of 110: it is a content claim about 109's question
  (which positions it covers), made by another note's author, in a commit labelled side.
- **It lies outside 109's stated scope, and 109 is not amended to take it.** 109's question takes "only
  [111's] case 6 with S out on two traded-off candidates or a candidate in an unbounded part … and a
  held row of its case 5", plus §2 item 5's position, "when another decision removes a held S". It
  says "A tied candidate class with S out is landed by its case 3", outside it. The new bullet places
  `undo-lessons-tests` under R1 in 111 case 3, and under R2 in no case (not derived); and it is an A2
  exit, which none of 111's cases or 109's question covers. 109's status line ("Stored instance:
  `pick-star-ports`"), its Governs line and its index row are unchanged, so the note now lists an
  instance its own question excludes.
- **It contradicts 110 4e.** The bullet says the interim is placed "as an instance of this note's §2
  item 5". 110 4e, one commit earlier: "109 §2 item 5 covers a status quo that another decision's
  landing removes. The durations decision refuses to price U0 but removes nothing, so that case is not
  shown either."
- **What would fit.** The question 110 waits on (may an excluded S at an A2 exit be replaced by an
  undominated feasible option before a ruling?) is a scope extension of 109 or 111. Extending a note's
  question is that note's round, reviewed as such: 110 can name the question and the instance in 4e
  and pass it to whoever runs 109's next round (or open the research by `procedure/note.py new`, CLAUDE.md
  "How to settle" step 3), not write it into 109 as already covered. Review 24 B1's second For-a-pass
  suggested the edit; a reviewer's suggestion does not make it 110's to make.

Live instance: none of its own. It is text in an open note, and it carries B1's claim that the interim
is licensed by 109.

## Earlier rounds' findings

| Finding | Status at `79a0d516` |
|---|---|
| Review 23 E1 (4e item 2 "Under R1") | Resolved, correctly (What holds); E2 here on its reason and note 112's contrary claim. |
| Review 23 E2, review 24 E2 (cost leaves out the kept-record laws) | Resolved in 4e and in the decision entry. |
| Review 23 E3 (undo decisions idle only in the guide) | Resolved: idle in every mode, removed test handed on. |
| Review 23 E4, review 24 E3 (`session.ts` cites note 109 §2 items 1, 2, 5) | Resolved in `79a0d516`: the comment cites the route and 4e; blessed under the interim entry. |
| Review 23 E5 (side item in round 12's defect commit) | Resolved by recording it in the round 13 entry. |
| Review 24 B1 (the interim's route is not in the governing texts) | Diagnosis accepted in 4e. The interim still runs on that route, now stated as unlicensed (B1 here); the 109 edit made for it is S1. |
| Review 24 E1 (equal-gain and test-leg sentences) | Resolved. |
| Review 23 handed on (durations `budget + 1`) | Re-landed in `be4ad38b` before this round; 4e still describes it as pending (E1). |

## Live instances

B1 has one: what the game runs in lessons and tests, and the durations priced from it. E1 to E3 and S1
are text in notes 110 and 109.
