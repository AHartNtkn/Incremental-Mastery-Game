# 154. The lesson pass rule and the guess bound under FSRS-6's own schedule

**Status:** research (Claude, 2026-12-07). §2 is a rule, applied: the lesson's cost ratio and p* are removed, and the lesson profile is sourced to the locked mastery section. §§3–4: the agreed constraints left the guess bound free; the project lead chose goal A on 12-07 02:49, so `MAX_GUESS` = 1 − DESIRED_RETENTION = 1/10, computed in `game/tools/constants.py`. Governs: `LESSON_AGREEING_SCORED`'s source; removes `LESSON_COST_RATIO` and `P_STAR`; `MAX_GUESS`.

**The question.** Two numbers sat under the lesson and every scored problem: the declared cost ratio 9 : 1 between a false pass and a false fail (`LESSON_COST_RATIO`, giving the release threshold p* = 0.9 and, through note 42, the profile of two agreeing scored items), and the guess bound `MAX_GUESS` = 0.05, the most a player without the skill may pass a posing with. Both were to be derived from note 46's objective, which was withdrawn on 12-07 (note 153). Constraint K4 (agreed 12-06 23:21) says both are worked out from K3, FSRS-6's own schedule at desired retention 0.9, not set as tolerances. What does K3, with the rest of what is agreed, fix?

## 1. What is fixed already

- **K3.** A review comes due when FSRS-6 predicts recall would fall to 0.9; the interval is FSRS-6's, `round(S/F·(0.9^(1/DECAY) − 1))` days. Nothing of ours is laid over it.
- **The locked mastery section** (design.md, plain wording approved 12-07): "After the worked example and practice, the player solves two scored problems correctly without help, and a third decides if those two split. Two wrong scored problems, or three wrong answers in all, end the lesson for the day. A skill is mastered once the player solves one of its problems correctly, without help, and rated medium or easy for time. This counts only in a review on a later day ..."
- **Note 42 Q2's certificate.** For that profile, if a player whose unit is absent passes a scored problem with probability at most g, and one whose unit is encoded fails it with probability at most s, the lesson's two conditional errors are at most 3e² − 2e³ for e = g and e = s.
- **What FSRS-6's recall is.** FSRS-6's parameters are fitted to review logs in which a review counts as recalled when its rating is not Again. Its R is the probability of a passing rating, whatever produced the pass. FSRS has no separate notion of a pass by guessing.

## 2. The pass threshold has nothing left to decide

Note 42 Q1 sets the lesson's target as "the new unit succeeds at its first spaced use with probability at least p*", p* = C_P/(C_P + C_F), and its Q2 picks the two-agreeing profile for that target at the declared ratio.

1. **The profile is now the project lead's own text.** The locked mastery section states it: two scored problems, a third on a split, ending at two wrong scored or three wrong in all. It is not derived from a cost ratio any more, so it is sourced to that section. (The three wrong answers also follow from Math Academy's window with two agreeing items, `lesson_wrong_answers`; the two agree.)
2. **The target needs no threshold of ours.** After teaching, the unit is either absent or encoded at S₀ (note 42 Q2 step 1; note 146 for S₀). Under K3 the first review falls when FSRS-6 predicts recall 0.9 for the encoded unit, so the encoded class is exactly the state K3's schedule takes it to be in, and the absent class is not. Any p* in (0, 0.9] splits the two classes the same way, and K3 forbids a p* of ours that would move the review. So the release target is "encoded", and p* and the cost ratio drop out.
3. **Nothing in the code reads either.** `P_STAR` was exported by `lesson.ts` and used nowhere; `LESSON_COST_RATIO` fed only `P_STAR`.

**Rule.** `LESSON_COST_RATIO` and `P_STAR` are removed. `LESSON_AGREEING_SCORED` = 2 is sourced to the locked mastery section and is no longer provisional; `MAX_SCORED` and `LESSON_WRONG_ANSWERS` follow from it as before. How sure a passed lesson is now depends only on g and s, through note 42's 3e² − 2e³.

## 3. The guess bound is not fixed by K3

Three ways K3 might fix g, and why none does:

1. **Through the schedule.** FSRS-6's R is the probability of a passing rating (§1). A pass by guessing is a pass to FSRS. K3's schedule is the same for every g; nothing in it bounds why a pass happens.
2. **Through K3's 10% as a tolerance on belief.** K3 acts on a skill as held while P(pass) ≥ 0.9. Read as "the game may be wrong about a held skill 10% of the time", the matching test at a due review is P(not able | passed) ≤ 0.1. At a due review FSRS's prior is 0.9, so P(not able | passed) = 0.1·g / (0.9 + 0.1·g) ≤ 0.1 for every g ≤ 1. It never binds.
3. **Through the lesson.** The posterior after a passed lesson depends on the chance that teaching encoded the unit, which differs by player and is not bounded below. A uniform bound on the posterior holds only at g = 0.

So K4 was wrong for the guess bound: K3 leaves it free. The agreed constraint that does speak to it is L9, "Random input must rarely solve a problem" (the project lead 12-01 18:18), which names no rate.

**What each value trades.** Smaller g means more problems per posing (a posing adds members until the skill-free rate is at most g, note 136), so longer lessons and reviews; larger g means a player without the skill is credited more often.

| g | Lesson passed without the skill (3g² − 2g³) | One review credits a player without the skill | Skill counted held but not, at a due review: 0.1g/(0.9 + 0.1g) | Problems per posing, two-answer decision | Three-answer decision |
|---|---|---|---|---|---|
| 0.01 | 0.03% | 1 in 100 | 0.11% | 7 | 5 |
| 0.02 | 0.12% | 1 in 50 | 0.22% | 6 | 4 |
| 0.05 (now) | 0.73% | 1 in 20 | 0.55% | 5 | 3 |
| 0.10 | 2.8% | 1 in 10 | 1.1% | 4 | 3 |
| 0.20 | 10.4% | 1 in 5 | 2.2% | 3 | 2 |

Problems per posing are the fewest n with (1/k)ⁿ ≤ g for a decision with k equally stocked answers; most posings are single problems whose own skill-free rate is already below any of these.

**The present 0.05 is two choices of ours.** Note 42's certificate declared g, s ≤ 0.10, and note 136 held each posing to 0.05, keeping the other 0.05 in reserve for skill-free strategies its model does not list. Neither number has a source. A reserve for unlisted strategies is a hedge, not a derivation: whichever g is set, it bounds the best skill-free strategy computed for the posing, and a strategy the computation misses is a defect in the computation (note 136 §5 lists the one known: guessing the order of a composite skill's components, which G14 bounds).

## 4. Goals that would settle it

By the locked "how decisions are made" section, a free number is settled by an extra goal, chosen by the project lead among goals:

- **A. A scored problem is as reliable as FSRS's own target.** A player without the skill passes a scored problem no more often than FSRS expects a player with it to fail one at a review: g = 1 − 0.9 = 0.1. It reuses the one rate he has approved for how often the game may be wrong about a skill. Posings shrink (two-answer decisions from 5 problems to 4); a lesson is passed without the skill 2.8% of the time; a player without the skill is credited at one review in ten.
- **B. "Rarely" in L9 read as at most 1 in 20**, today's number, kept as his reading of "rarely". Keeps every posing as built.

**Chosen: A** (the project lead, 12-07 02:49). It adds no new rate, only applies the approved one to the other side of the same question. A stricter goal tied to the lesson (one solve as sure as a passed lesson) has no solution above zero, since the lesson's error 3g² − 2g³ is below g for every g < 1/2.
