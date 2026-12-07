# 120. The planner's discount outside the certified regimes, and its horizon and rollout count

**Status:** research (Claude, 2026-12-01); open, an ask for the outside
researchers (§4). The stated constraints do not determine δ, the horizon
H or the rollout count K (§3). Governs: DELTA, PLANNER_HORIZON_DAYS,
PLANNER_ROLLOUTS (`game/constants.inputs.json`, provisional);
`game/src/core/value.ts`, `planner.ts`. Promoted from
the research candidates file (removed 2026-12-07; see git history) §3 and, for H and K, §7.

**The question.** The day planner scores each candidate first day by
rollouts. In regime H (note 49) and regime L (note 75) the score is
undiscounted with a certified leaf value, and no discount is used. In
every other state it is discounted: daily integrals at δ = 1/180 a day
over H = 10 days, K = 8 rollouts, then note 41 §3's terminal value. δ was
chosen so that 1/δ equals note 10's 180-day evaluation; H and K were
chosen to run fast. What should they be?

## 1. What governs

- **Objective** (note 46 §5, decision 2026-11-25 "The scheduler's
  objective is gain first, then bias"): gain first, then bias, read as
  Blackwell's criterion. It is undiscounted. A discount is admissible only
  as an approximation with a stated loss bound (note 46 §7), and note 48
  found no all-state discount threshold even for one unit.
- **Model**: capped FSRS-4.5 per unit at D = 5, the game's day budget B
  (the mean study time of the last 7 days with study, at least 15
  minutes), standard durations from `procedure/durations.py`.
- **Design A4**: no cap on lessons. A lesson longer than the day's budget
  is still offered ("each extra round holds at least the longest single
  task", decision 2026-12-01 "No cap on the lessons a player takes"), and
  the reference member takes it (note 90 §2 as amended).
- **Compute**: no automated run over about 15 minutes (decision 2026-12-01
  "Process has to earn its place"). The reference-path stage plans every
  day of a course, so its run time is about proportional to H × K.

## 2. Worked out (2026-12-01, grade 4)

**Where the discount applies.** Regimes H and L both need every lesson to
fit the day's budget (`course-schedule.ts`: `m.lessonMin.every(cost =>
cost <= budget)`). Grade 4's 283 lessons have a median of 4.5 minutes,
but 38 exceed 15 minutes and the longest takes 103 minutes. On the
reference path (`game/content/grade4/reference.json`) the planner is
outside both regimes on 169 of 172 days, and inside (regime L) only on
the three days the budget passes 103 minutes. So the provisional δ, not
the certified rules, scores nearly every plan of the one real course.

**Model and game disagree here.** Problem 49 says budgets below B_lesson
"leave some node unlearnable": in its model the budget is a hard daily
cap. The game has no such cap (A4): the budget is a forecast, and a long
lesson is taken on a day the player studies longer. So the regime the
discount covers is, in the game, mostly an artefact of modelling the
budget as a cap.

**δ changes the plan.** The planner was run at 22 states sampled every 8
days along the reference member's own course (the member's game state at
that return, its budget, the default H and K), once at each of
δ = 1/10000, 1/180 and 1/30. The day's actions agree between 1/180 and
1/10000 on 13 of the 21 states outside the regimes, between 1/180 and
1/30 on 13, and between 1/10000 and 1/30 on 5. δ is not a detail.

**H and K.** At δ = 1/180 a plan takes 0.3 to 0.9 seconds at H = 10,
K = 8; the reference-path stage takes about 3 to 6 minutes. At the same 21 states (δ = 1/180), the day's actions at
(H, K) = (10, 8) agree with those at (30, 32) on 9; (20, 8) on 14;
(30, 8) on 11; (10, 32) on 8. (10, 8) and (10, 32) agree on 16, and
(10, 8) and (30, 8) on 7. Mean time per plan: 0.5 s at (10, 8), 5.1 s at
(30, 32). So the plan has not settled at the operating point in
either direction, and the costliest pair tried, about ten times the
compute, would already put the reference-path stage past its 15-minute
limit. The probe was a throwaway script over the game's own
functions (`advance`, `completeToday`, `townState`, `planDay`, the
member's loop of `game/tools/reference_path.ts`).

## 3. Why the stated constraints do not determine them

- **δ.** The objective is undiscounted, so the "right" δ is the limit
  δ → 0 if a Blackwell-optimal policy exists in this regime, and then the
  leaf value has to be a relative value, as note 75 built for regime L. A
  rollout of 10 days at δ → 0 with note 41 §3's terminal value is a
  different score, dominated by that terminal value. No result gives the
  leaf, nor shows that a gain-optimal policy has finite bias here, so no
  δ can be derived, and the measured disagreement means no choice is
  harmless.
- **H and K.** They are computational limits of an exact score. Their
  error is measured against that score, which is δ's open question; and
  the only stated bound on them is the compute limit, which bounds H × K
  but not the split or the loss it allows.

## 4. The ask (procedure only, rule 9)

On the model of §1, with the day's budget B below B_lesson = the longest
lesson (problem 49's notation):

1. **The model.** Under design A4 the budget is expected study time, not
   a cap: a lesson longer than B is taken on a day whose spend exceeds B.
   Which planning model is correct for that game: (a) B a hard cap, so a
   lesson longer than B is never planned (problem 49's model), (b) a long
   lesson planned as a day that spends its own length, or (c) another? An
   answer fixes what "some lesson does not fit" means.
2. **The objective there.** In the correct model, do gain-optimal
   policies exist with finite bias, and does a Blackwell-optimal policy
   exist, as problem 49 showed above B_lesson? If so, what leaf value
   makes undiscounted H-day rollouts (common random numbers, the planner's
   candidate set) a certified improvement step, as note 75's relative
   value does in regime L? If not, what discount, as a function of the
   course and B, bounds the loss in gain and bias, and what is the bound?
3. **The computational limits.** Given that score, a bound on the gain
   and bias loss from a finite horizon H and K sampled rollouts per
   candidate (common random numbers across candidates), so that H and K
   are the pair with the least bound whose cost, H × K × candidates ×
   days in a course, keeps the reference-path stage under 15 minutes,
   and whether the candidate set itself (eight policies) is the limit that
   matters more.

**What each answer changes.** (1) changes `course-schedule.ts`'s regime
test and the planner's budget model; with (b), grade 4 may fall in regime
H or L on most days and δ stops scoring them. (2) either deletes DELTA
and the discounted evaluator (`value.ts` `evaluate`) for a certified
leaf, or replaces 1/180 by a computed δ with its loss bound printed in the
day log. (3) replaces PLANNER_HORIZON_DAYS and PLANNER_ROLLOUTS by values
computed in `game/tools/constants.py` from the bound and the course size.

**Known.** Notes 41, 46, 48, 49 (regimes H and L, the course rule), 75
(the relative-value leaf in regime L). The four Math Academy-style
continuation constants (MA_TARGET and its variants, MA_MIN_READINESS)
are used only in this regime and go with δ.
