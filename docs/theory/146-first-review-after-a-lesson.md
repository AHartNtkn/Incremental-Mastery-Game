# 146. When the first review comes after a lesson

**Status:** research (Claude, 2026-12-06); built 2026-12-07 on FSRS-6 (decision 2026-12-06 "The memory model is FSRS-6"). Governs: the memory a passed lesson leaves: FSRS first rating, same-day practice, first review. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** The project lead, 12-06 23:40 and 23:41: a first review four days after a lesson is "insane" for "a genuinely new skill they aren't good on"; "'good' would actually be fine, as long as we can actually measure that meaningfully. That would be for a lesson for a skill the person already had." What memory should a passed lesson leave, and so when does its first review come?

## 1. What the game does now

`finishLesson` (`game/src/core/game.ts`) sets the new unit's stability to FSRS-4.5's first-rating stability for the grade of the lesson's scored items, graded by time against par (`gradeOf`, `game/src/core/pace.ts`): at or under the careful run, Easy, w3 = 13.82 days; up to r² × par, Good, w2 = 3.71 days; slower, Hard, w1 = 1.40 days. At the target recall 0.9 the next interval equals the stability, so the first review comes 2 to 14 days after the lesson. A player who works at the careful pace the game plans by gets Easy: two weeks.

Two mistakes produced this.

1. **The grade was applied to the wrong presentation.** FSRS's first rating is the grade at a card's first presentation, before any same-day learning steps: Again if it was not recalled (Anki manual, "Studying"; the FSRS scheduler's learning steps of 1 and 10 minutes then follow it). A lesson teaches the skill with a worked example before anything is scored (`game/src/core/lesson.ts`), so at its first presentation a new skill was not recalled. Its first rating is Again whatever the scored items show afterwards. The scored items are same-day reviews, the analogue of Anki's learning steps.
2. **FSRS-4.5 ignores same-day reviews** ("FSRS-4.5: use the first review of the day, ignore the rest", the FSRS developers on the Anki forum). A lesson is entirely same-day, so FSRS-4.5 cannot see how well it went. FSRS-5 added a short-term update for same-day reviews, and FSRS-6, the current published version (`fsrs` 6.3.4), keeps it: S ← S · e^{w17(G − 3 + w18)} · S^{−w19}, never lowered by Hard, Good or Easy.

## 2. What FSRS-6's published defaults give

Stability in days after the first rating, then three same-day reviews (FSRS-6 defaults, w17 = 0.5425, w18 = 0.0912, w19 = 0.0658):

| First rating | then Good ×3 | then Easy ×3 |
|---|---|---|
| Again (0.21) | 0.25, 0.28, 0.32 | 0.42, 0.81, 1.49 |
| Hard (1.29) | 1.34, 1.38, 1.42 | 2.30, 3.93, 6.50 |
| Good (2.31) | 2.31, 2.31, 2.31 | 3.95, 6.52, 10.41 |
| Easy (8.30) | 8.30 | 13.05, 19.91, 29.57 |

A new skill (first rating Again) leaves a stability under a day whatever its practice, so its first review is the next day; a player who aces every scored item reaches about 1.5 days. Only a first rating of Good or better, a skill recalled at first sight, starts at days. That is the project lead's distinction, and it is FSRS's own.

## 3. Measuring "already had" meaningfully

"Already had" means the skill was recalled at its first presentation, before the teaching. Fast scored items after a worked example show quick learning as much as prior knowledge, so the measurement needs a first presentation without the teaching. The lesson already has one: a player who already holds the skill goes straight to the scored items ("advance the gate", the project lead 11-24 23:18; note 25 C6c). The project lead described the same signal: "if the player encounters a skill that they've already mastered, they can quickly go through the instructions by actually just solving it very quickly" (11-24). So the rule, as built (`lessonStability` in `game/src/core/game.ts`, the lesson card in `game/src/ui/Card.tsx`):

- the skill counts as taught once a practice problem has been posed (the worked example walked to its end);
- taught, the first rating is Again (w0), and every passing scored item is a same-day review at its grade by time against par;
- skipped before any practice, the first passing scored item is the first rating, at its grade, and the rest are same-day reviews.

A player who skips during the walkthrough has seen at most its opening steps; that is counted as not taught, the reading that matches "advance the gate".

## 4. What changes, and what it touches

1. **FSRS-6's published defaults replace FSRS-4.5's.** They are the published defaults the project lead accepted (12-06 23:28), in the current version; FSRS-4.5 has no same-day model, which a lesson needs. The curve changes: decay w20 = 0.1542 instead of 0.5, so `FACT`, `DECAY` and every certificate computed on them (note 49's bounds, the hold block, the prefix and rotate certificates, `POOL_PROBLEMS`) are recomputed. Some of note 49's proofs use the square-root curve itself (its "Verification for the game curve"), so those are re-derived, not only rerun. FSRS-6 also has per-card difficulty, which notes 41–49 replaced by a fixed 5; that is the open question already listed in `docs/constraints.md`.
2. **The first rating is the first presentation** (§3), and the scored items update by §2.
3. **The skill price scale's "everything mastered" day** (decision 2026-12-06 "Mastered means passed and kept") puts every unit at the stability a passed lesson leaves. With §3, that stability depends on how the lesson went; the state that names "every skill just passed" with nothing added is a new skill's: first rating Again, then the passing scored items at Good. q is recomputed from it.

All three are built. The certificates that did not carry over are asked in [ask 150](150-planner-certificates-on-fsrs6-ask.md).
