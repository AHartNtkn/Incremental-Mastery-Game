# 146. When the first review comes after a lesson

**Status:** research (Claude, 2026-12-06); worked out, not yet built. Governs: the memory a passed lesson leaves: FSRS first rating, same-day practice, first review. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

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

"Already had" means the skill was recalled at its first presentation, before the teaching. A lesson that always shows the worked example first cannot observe that: fast scored items after an example show quick learning as much as prior knowledge. The measurement exists only if the lesson's first presentation is an attempt before the example. The project lead described this himself: "if the player encounters a skill that they've already mastered, they can quickly go through the instructions by actually just solving it very quickly" (11-24). So the rule:

- the lesson opens on its first problem, with "See the example" available (as practice has it, the project lead's ruling 2 in CLAUDE.md);
- solved without opening the example, it is the first presentation recalled, graded by time against par (Hard, Good, Easy);
- the example opened, or the problem failed, is Again;
- the scored items that follow are same-day reviews (§2's update), each graded by time against par.

## 4. What changes, and what it touches

1. **FSRS-6's published defaults replace FSRS-4.5's.** They are the published defaults the project lead accepted (12-06 23:28), in the current version; FSRS-4.5 has no same-day model, which a lesson needs. The curve changes: decay w20 = 0.1542 instead of 0.5, so `FACT`, `DECAY` and every certificate computed on them (note 49's bounds, the hold block, the prefix and rotate certificates, `POOL_PROBLEMS`) are recomputed. Some of note 49's proofs use the square-root curve itself (its "Verification for the game curve"), so those are re-derived, not only rerun. FSRS-6 also has per-card difficulty, which notes 41–49 replaced by a fixed 5; that is the open question already listed in `docs/constraints.md`.
2. **The first rating is the first presentation** (§3), and the scored items update by §2.
3. **The skill price scale's "everything mastered" day** (decision 2026-12-06 "Mastered means passed and kept") puts every unit at the stability a passed lesson leaves. With §3, that stability depends on how the lesson went; the state that names "every skill just passed" with nothing added is a new skill's: first rating Again, then the passing scored items at Good. q is recomputed from it.

Until these are built, the game keeps FSRS-4.5 and the current mapping, and its first reviews come 2 to 14 days after a lesson.
