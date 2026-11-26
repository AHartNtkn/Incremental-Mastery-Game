# Tool review: `game-constants` (review 1)

**Verdict: fail.** Reviewer: "Review the pipeline and records tools"
(owners.json). Builder: "Generate game constants from research". Reviewed
at `8cfce38`. Judged against CLAUDE.md rules 12–13, note 66 §3, notes 42
and 49, `game/README.md` "Choices made here", the decision "Research
certificates and game constants are written by stages (T7, T8)", and
`workflow-correction.md` W2–W9. Files: `game/pipeline.json`,
`game/tools/constants.py`, `game/tools/test_constants.py`,
`game/constants.inputs.json`, and the migrated modules in `game/src/core/`.

Experiments ran in a scratch worktree of main, not on main. Own tests:
12 of 12 pass.

## What works

- One stage writes `constants.generated.ts`; the ledger records it, the
  stage refuses unless `research/49-course-bounds` is current, and verify
  reports a hand edit of the output.
- Each value is labelled sourced, derived or PROVISIONAL, and a value
  derived from a provisional one is provisional (the freed share and
  starting store, from README choice 3). Every provisional entry names a
  README choice that exists.
- Derivations checked against their notes: p* = C_P/(C_P + C_F) = 0.9 with
  the 9 : 1 ratio the decision "Lesson offers, pass rules, …" declares
  (note 42 Q1); at most 2a − 1 = 3 scored items (note 42 Q2 step 3);
  R(S, S) = (1 + 19/81)^(−1/2) = 9/10; the day-log bound's stages and bits
  (note 49), with the inequalities e^w8 > 5 and C^−w9 > 1/4 checked
  exactly; the rotation period from the transcript's `game [...]` line.
- Migration: no typed number in `game/src/core/` restates one of the ten
  derived values the decision lists.

## Findings

**F1 (blocking). The constructor is not in the kernel.** Rule 12 and
rule 13 say constructors are kernel files, changed only with a blessing
that cites a decision. `game/tools/constants.py` and `test_constants.py`
are in no class of `procedure/kernel.json`. Appending a line to
`constants.py` and rerunning the stage gave `verify --commit` 0 errors.
The rule that turns note 49 into 8935 can change silently.

**F2 (blocking). The oracle the decision names does not check the
generated values.** The decision and `constants.py` say the certificate's
assertions (`block == 8935`, product below 2^48) are "the independent
oracle for the day-log values". They are not connected:
`49-course-bounds.py` asserts on its own hard-coded inputs and prints
nothing the generator compares with. Setting `HOLD_BASE_FLOOR` to 1/2000
made the stage write `HOLD_BASE_REVIEWS = 8936` and
`HOLD_BASE_SUCCESS_BITS = 29`; the certificate stayed current, the stage
recorded the run, and verify reported 0 errors. The game then claims a
note 49 guarantee that no certificate covers. The only comparison with
8935 is `test_constants.py`, which no stage runs. The generator should
refuse unless the values it derives equal what the certificate run
certified: have the certificate print them and parse the transcript, as
`rotate_certificate` already does for the rotation bound.

**F3. Sourced values are copied by hand, not read from their source.**
`W`, `FACT`, `DECAY`, `DIFF` and `RHO` cite `sim/mastery_sim.py` and
`S_MAX` cites note 41. The generator checks only that the cited path
exists, so a typo against the source passes. The cited source is not even
a stage input, so changing `sim/mastery_sim.py` leaves the stage current.
For `W` and `FACT` the declared research inputs already hold the same
numbers (`49-course-bounds.py`, `fsrs.jl`). Read them from a declared
input, or at least make the cited file an input of the stage.

**F4. The open item "nothing refuses a new literal typed into core".**
This is the refusing half of rule 12 for this tool, and W2 says a rule
with only its guiding half is not done. One stopgap is still typed, which
shows the gap is real: `game.ts:75` averages the last 7 study days
(`.slice(-7)`), a planning parameter that is in neither the inputs nor a
README choice. The decision's line that core modules "type none
themselves" is therefore not yet true. Judgment on the item: a ban on
every literal would be wrong, because the decision rightly keeps
coefficients that implement a proved bound (`1 + 3P`, `18 * S_MAX`) as
code reviewed against their note. W6 asks for a refusal where a
construction is not possible. A gate stage in `game/pipeline.json` that
fails on a numeric literal in `game/src/core/*.ts` other than those
listed, each with its note, in a declared exceptions input would
guide (the list says where a value belongs) and refuse (a new
literal stops the run). Until something like that exists, status should
read `partial`, not `built` (W3).

**F5 (minor).** `LESSON_COST_RATIO` cites note 42, which only says to
declare a ratio. The 9 : 1 is declared in the decisions entry, so the
source should be that heading. The `constants-review` declared in
`game/pipeline.json` is a content review. Nothing names who records it or
checks that the reviewer is not the builder (pipeline review 1, F7).

## Against the four questions

- Right thing easy: yes. Change the inputs and run one command.
- Wrong thing hard: not yet. The rule can change without a blessing (F1).
  A derived value can leave its certificate unnoticed (F2). Sourced
  values are unchecked (F3), and new literals are unrefused (F4).
- Real work goes through it: yes. Every core constant listed is imported
  from the generated file, except F4's.
- Matches the governing text: the rule 12 derivations do. The oracle
  claim and "type none themselves" do not (F2, F4).

Fail, for F1 and F2.
