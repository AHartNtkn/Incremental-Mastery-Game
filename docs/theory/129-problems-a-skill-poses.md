# 129. How many distinct problems a skill poses over its life

**Status:** resolution (Claude, 2026-12-02; §3's count rederived
2026-12-07 on FSRS-6 and the locked wording approved that day). §3
applies the game's memory model to each problem shown (the project lead,
13:01: "What is the objective, well-defined mathematical problem whose
solution would tell you the result"; 14:27–14:28 on forgetting), which is
the locked criterion ("A skill's problems": "when a problem comes back,
the player is unlikely to remember its answer"): 16 stored problems keep
every first repeat below recall one half for every player who never
fails a review, built as POOL_PROBLEMS
(`game/tools/constants.py` `posings_within_recall`). §2's count, which
never repeats a problem to S_MAX on one path, is not that criterion and
sets nothing. Open: later repeats, reviews timed before the target
recall or posing several items, and players who fail reviews. Governs:
the posed pool's size, POOL_PROBLEMS. Update this line and the
index row when it becomes a rule (CLAUDE.md, "How to settle an open
question" step 4).

**The question.** The project lead, 2026-12-02 03:00 and 03:34: "I don't think a
retry should repeat the same problem", and, on reviews drawing from the
same pool after the lesson, "Do we have enough problems for all the
skills?" Every problem a skill poses (worked example, practice, scored
items, every review, on every day) comes from one pool: on all 283 grade 4
nodes the lesson item, gate item and review item are one item. The game
poses an unseen problem while one is left, then the one seen longest ago
(decision 2026-12-02 "No problem is posed twice while an unseen one is
left"). How large must a pool be, for every player?

## 1. What a pool was sized by

P §7.3 and the project lead's 11-24 suggestion ("10 or so per skill") gave each
family ten draws plus its bank problem: 11 problems. That number was
never derived from what a skill poses.

## 2. Every player who never fails a review (built)

A skill's posings are its lesson's and its reviews'. The longest lesson
poses 1 + LESSON_WRONG_ANSWERS + MAX_SCORED = 1 + 3 + 3 = 7 problems
(note 127; note 42 Q2). A player who never fails a review is reviewed
until the unit's stability reaches S_MAX = 3650 days; the slowest such
path rates every success Hard: the lesson leaves the unit at S0_HARD =
w₁ = 1.4003 days, and each review, taken at the target recall 0.9 (where
the interval equals the stability), multiplies the stability by
1 + e^{w₈}(11 − D)S^{−w₉}(e^{w₁₀(1−0.9)} − 1)·FSRS_HARD_PENALTY
(`memory.ts` `sSuccess`). It takes 23 reviews (intervals 1, 2, 4, 7, 11,
17, 26, 39, 57, 83, 119, 167, 232, 318, 431, 577, 766, 1008, 1313, 1698,
2177, 2772, 3504 days). A Good player takes 7, an Easy one 4. So
7 + 23 = 30 problems pose no player who never fails a review the same
problem twice before S_MAX, on the model's schedule with one problem per
review. That is not what the locked criterion asks (a repeat is harmful
only while the problem could be remembered), and after S_MAX it repeats
anyway; §3 sets the count. This path is §3's densest schedule.

Two limits of this bound. The planner times reviews by its objective, not
at recall 0.9, and a review may pose more than one item (note 42 Q3's
tree); a review timed earlier than recall 0.9 adds reviews, and a
multi-item review adds posings. Neither has a closed-form count, which is
the reason §3 replaces this bound rather than refining it.

## 3. When a repeat can pass a player without the skill

A repeat is not harmful in itself (the project lead, 14:27: "It's only a problem
to keep repeating problems because the solution can be memorized. But for
example, if the last time a player saw a problem was a month ago, it's
highly unlikely that they remember that problem"; 14:28: "We're
literally modeling forgetting curves"). A repeat is harmful when the
player could pass it by recalling that problem rather than by doing the
skill. The game already models recall with FSRS-6 (`memory.ts`), and
the same model is applied to each problem a player has been shown as a
memory of its own.

**The model of one problem.** A problem's first exposure sets its
stability by FSRS-6's first-rating rule (decision 2026-12-06 "The memory
model is FSRS-6"), the rating being the outcome of that posing: a problem
the player solved gets the grade the game already gives it by time
against par (Hard w₁ = 1.2931, Good w₂ = 2.3065, Easy w₃ = 8.2956 days); a
problem whose solution was shown to them (worked example, correction)
gets Again, w₀ = 0.212. Each later exposure updates it as any FSRS review
(`sSuccess`, `sLapse`). The curve is R(S, t) = (1 + FACT·t/S)^DECAY with
DECAY = −0.1542 and FACT = 0.9^(1/DECAY) − 1 ≈ 0.9803.

**The bound.** The locked criterion (P, "A skill's problems", plain
wording approved 12-07): "when a problem comes back, the player is
unlikely to remember its answer". Unlikely is less likely than not, so a
problem may come back once the model's recall of it is below one half
(`REMEMBER_BOUND` = 1/2), that is, when it was last seen at least

  t* = (2^(−1/DECAY) − 1)·S_p/FACT ≈ 89.4·S_p days

ago: 19 days for a problem shown (Again), 117 for one solved Hard, 208
Good, 750 Easy. (The earlier criterion, "while the player could still
remember it", was read as recall below the guess bound 0.05, which on
FSRS-6's flat tail needs 2.3 × 10⁹ days.)

**Rotation.** Among a pool's problems the game poses the one with the
lowest recall now, an unseen problem first (recall 0). With equal
stabilities this is the problem seen longest ago, the rotation already
built; with the model it also prefers a problem shown over one solved
Easy. Built: `memory.ts` `expose` (a problem met), `game.ts`
`recordProblem` (GameState.problems, per item and seed), `problems.ts`
`pickSeed`, and `Card.tsx`, which records the worked example as shown, an
answered problem by its outcome and grade, and a problem left unanswered
when the card closes as shown.

**Pool size for every player who never fails a review.** With N problems
in rotation, a problem's next posing comes at least N posings after its
last, so the pool needs N problems where N is the most posings any
never-failing schedule makes within t* of a problem's first exposure.
Two things are each at their worst independently. A problem's t* is
largest when it was solved Easy: 750 days. The posings are densest on
the all-Hard path (a new skill's lesson leaves w₀ = 0.212 days, every
review a Hard success at the target recall, no sooner than the next day,
since reviews are planned by the day), with the lesson's 7 on day 0: a
player can solve one lesson problem fast and later reviews slowly, so the
two combine. That schedule makes

| t* of the problem | posings within it |
|---|---|
| 19 days (shown) | 11 |
| 117 days (solved Hard) | 13 |
| 208 days (solved Good) | 14 |
| 750 days (solved Easy) | 16 |

so N = 16 (`posings_within_recall`; POOL_PROBLEMS = 16). The stability cap
changes nothing here: every stability on the path stays far below it. A
later window holds fewer posings, since the intervals only grow. Nothing
is generated during play: every problem posed is a stored problem that
went through the gates.

**Problems with extra prerequisites.** A problem may need prerequisites
beyond its skill's own, and is posed only once they are met (the project
lead, 12-07 00:16). A player need never learn those, so for that player
only the problems needing nothing beyond the skill's own prerequisites are
ever posed. The N above is therefore a floor on those problems alone;
problems with extra prerequisites add variety but do not count toward it.
The problem tools do not yet accept extra prerequisites; when they do,
their "short of POOL_PROBLEMS" count must be over the others only.

**Players who fail (partly open).** A failed review leaves the unit's
stability low, so the next review comes within days; a failed lesson
waits for a later day and may be retried the next. The governing docs cap
neither: a failed review is a lapse (`sLapse`) and the planner reviews
again; a failed lesson is retried or its prerequisites researched, by the
planner's objective (note 42 Q3, decision 2026-12-01 "Prerequisite
remediation is decided by the planner's objective"). No stored pool keeps
such a player under the bound, since t* runs from 19 days to two years.

The existing remedy for a scored problem that is passed without the skill
too often is P §7.18 rule 9's: pose n problems together, a pass needing
all of them. Recall is one way of passing, and a player mixes it per
member with an answer chosen without the skill and with random play, so
the group is sized against that mix ([note 136](136-skill-free-pass-of-a-group.md)):
each member, drawn as its class's least-recalled problem, passes
skill-free with at most r + (1 − r)·max(m, g₁), r its recall, and members
are added until the product is at most MAX_GUESS. Where the answer is
rarely guessed (m and g₁ near 0), this is the product of recalls.

Built: `problems.ts` `scoredSeeds` draws a posing's problems (note 136);
`Item.group` (`compile.ts` `posedFamily`, the generated grade 4 index's
`grouping`) compiles stored problems side by side with `together`, the
same construction the build's groups use. A group posed at play time is
compiled without its m and commit sites (`CompileOptions.sites = false`):
those measure an item for the gates, rule 4 refuses an item whose count
exceeds a double, and a group of large multi-step problems exceeds it
(30 of 264 families could not compile six members, `closest_left` not
two), though each member's count was computed and gated on its own.
Pool size had nothing to do with it. `Card.tsx` records each member as
met by its own seed. Nothing new is drawn: every member is a stored, gated problem
(`group.test.ts` compiles six stored problems of every one of the 264
families and replays them to a pass). A group can hold at most the
pool's POOL_PROBLEMS = 16 problems, whose recalls' product is sure to meet
the bound only while their mean recall is at most 0.05^(1/16) ≈ 0.829.
A problem solved Good the day before has recall 0.947 on FSRS-6 (Hard
0.917), so a player who has met the whole pool within the last few days,
which only failing can bring about, cannot be held to the bound by
grouping alone; an answer sheet's share adds to it (note 136). That case
is the open part above.

**A group does not compound the error of a player who holds the skill.**
Note 42's certificate is stated for its shared-availability channel: on
each scored item one channel mode is drawn (all owner bits sound with
probability g, all unsound with probability s, otherwise each owner bit
reports its owner's availability Z_u, drawn once per owner per item), and
"repeated commits sharing one item mode cannot supply extra votes". A
group is one item, so its n members share one mode and one Z_u per
owner: a player who holds the skill fails the group with probability s,
not 1 − (1 − s)ⁿ. What the group multiplies are the ways of passing that
are independent per problem: random play (rule 9), copying the worked
example (note 131) and recalling a specific problem. So the remedy is
sound at any n, and note 131's groups are sound too.

**What a group costs, and who decides it.** A group of n takes about n
problems' time. For reviews failed daily that is three or four; for a
lesson retried the next day it is up to 27. Whether to retry tomorrow or
later is the planner's choice (note 42 Q3), so the planner counts it: a
task's minutes today are its standard minutes plus the extra members its
scored items need now. A retry tomorrow then costs what its group costs,
and the planner's own objective decides whether it is worth it. Each rollout day is priced the same way:
on day d a task costs the group its problems' recall needs at d, from the
memories as they stand (recall only falls with time, so a group shrinks
as its problems fade); the course's regime and the rollout's leaf stay at
standard minutes. Built: `game.ts` `withGroups` (`Model.dayModel`, used by
the day's plan, "study more" and the research forecast), `planner.ts`
`planDay` and `continuation`, `problems.ts` `groupSize`. What the rollout
does not track: problems it would pose on its own later days, which would
add to their memories.
