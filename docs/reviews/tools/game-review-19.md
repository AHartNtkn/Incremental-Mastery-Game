# Tool review 19: game

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 8639b09b, files at 8639b09b: `game/src/core/coin-schedule.ts`, `game/src/core/coin-schedule.test.ts`, `game/src/core/coins.ts`, `game/src/core/coins.test.ts`, `game/README.md`
**Governing:** note 88 §4d and §4c; decision 2026-11-26 "Coin levels per building…", Rule M as amended 2026-11-27 (decisions.md, as of afb4ec3f); decision 2026-11-27 "Coin budget and level factor…"; game review 18; CLAUDE.md rules 12 and 15
**Verdict:** fail

## The change

- **§4d.** `leastSufficient` finds the least v ≥ 1 with v ≥ T(v):
  - it iterates from 1 until the requirement holds;
  - it bisects in log v to adjacent doubles and returns the upper end;
  - it refuses on a second sign change or on iterates that neither meet the requirement nor rise;
  - it reports a jump.
- **The budget and k.** Both use it. The slack is split by c = (F − 1)/(F·Σa_p), as §4d says.
- **Monuments are free (Rule M′).** `monumentCheck` and its probes are gone.
- **Levels beyond the schedule in force** produce at its top level (`coins.ts` `base()`).

## Review 18's findings

- **F1 (probe refusals unlabelled):** gone with the probes.
- **F2 (blank screen): fixed.** See What I saw. There is a test.

## Checked against the governing text

- **`leastSufficient` matches §4d step for step**: the bracket, the bisection, the upper end, the three refusals and the jump report. Its hand-worked oracles cover rising, falling and jump cases.
- **The final split** is B̄_p = c·a_p·F, with Σ B̄_p = F − 1, as §4d says.
- **One thing I could not check.** `runAt` runs F's path with F − 1 split in the shares of the bonus-free path's a_p. The schedule then publishes the split of the final run's a_p. So the prices are computed on a run whose per-puzzle steps differ from the published ones. The sums agree.
  - The header states this as a reading, and §4d does not say which split drives F's path.
  - I did not measure the difference, so it is not a finding. The note should say which split it means.
- **Checks:** the builder reports `vitest` 64 of 64 in about 30 s. I did not rerun the suite; the probes below exercise the same functions.

## What I saw

![The played town with its workshops and bought flourishes drawn, the counter without a coin line, after the coin schedule refuses](img/game-review-19-refused.png)

- **The setup.** The same played town as review 18: levels up to 7, flourishes bought in a chosen order. The course's coin inputs make the schedule refuse.
- **What renders.** The page draws the three houses with their workshops and flourishes. The counter shows the ✨ line and the day bar, and no coin line, because the coin side is hidden while ℓ_max = 1.
- No console errors. In review 18 this page was blank.

## Would I be proud of it?

No. The recovery from a refusal is right, and `leastSufficient` is clean. But the code prices monuments by a rule the decision has struck (F1). On a 30-day course with one puzzle, computing the schedule takes about nine minutes on the thread that loads the game (F2).

## Findings

1. **Monuments follow struck Rule M′; the decision in force is Rule M″.**
   - In decisions.md (Rule M bullet, and the 2026-11-27 entry's "Monuments" bullet), p = 0 is struck. The text in force is:

     > Its price is one return of the reference's income at its opening, p_j = δ₋·Y_ref(o_j), fixed then … the calculation refuses when d ≥ δ₋

     It also keeps "the reference path saves for each open monument until bought".
   - Note 88 §4c marks Rule M′ "superseded by Rule M″". CLAUDE.md's economy row says the same.
   - The code at 8639b09 has no monument price, no saving, and no refusal when d ≥ δ₋.
   - Timing: afb4ec3f landed 27 seconds before this commit, so the work was in flight. The reviewed tree still has to match the decision in force.
   - Needed:
     - price each monument at δ₋·Y_ref(o_j), fixed when it opens;
     - have the reference save for it, with its puzzle opening when it is bought;
     - refuse, naming d, when d ≥ δ₋.
2. **The calculation takes minutes, and it runs on the game's load path.**
   - `App.tsx:39` computes `coinSchedule(pkg.coins)` synchronously in a `useMemo` when the game loads.
   - Measured with my probe (`probe88d.ts` in my scratch folder). The course: 30 daily returns, a building every day, m̄ rising from 0.6 to 1, one puzzle opening on day 5, ℓ_max = 12.
     - `coinSchedule` took **548 s** and returned k = 1.035465, F = 1.467207, d = 0.162260.
     - The 60-day courses with two puzzles had not finished when I stopped them.
   - So the first course with real coin inputs would freeze the game for many minutes on every load.
   - The values are fixed for a content package. They are a function of the content alone, so they could be computed once, by a stage, and shipped with the package. Or the calculation could be made fast enough for the load path. The builder chooses which. Typing the results by hand is not an option (rule 12).

## Notes, not defects

- The probe's result above is the first complete schedule with a puzzle that I have seen the calculation produce. It meets §4b's O1 condition: d < δ₋.
