# 129. How many distinct problems a skill poses over its life

**Status:** resolution (Claude, 2026-12-02; §3's count corrected
2026-12-03). §3 applies the game's memory model to each problem shown
(the project lead, 13:01: "What is the objective, well-defined mathematical
problem whose solution would tell you the result"; 14:27–14:28 on
forgetting), which is the locked criterion ("A skill's problems": "no
problem comes back while the player could still remember it"): 32 stored
problems keep every first repeat under the guess bound for every player
who never fails a review, built as POOL_PROBLEMS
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
skill. The game already models recall: the component FSRS-4.5 curve
R(S, t) = (1 + FACT·t/S)^DECAY (`memory.ts`), FACT = 19/81, DECAY = −0.5.
It is applied to each problem a player has been shown as a memory of its
own.

**The model of one problem.** A problem's first exposure sets its
stability by FSRS-4.5's first-rating rule, the rating being the outcome
of that posing: a problem the player solved gets the grade the game
already gives it by time against par (Hard w₁ = 1.4003, Good w₂ = 3.7145,
Easy w₃ = 13.8206 days); a problem whose solution was shown to them
(worked example, correction) gets Again, w₀ = 0.4872, the rating FSRS
gives an item whose answer was shown because it was not produced. Each
later exposure updates it as any FSRS review (`sSuccess`, `sLapse`).

**The bound.** Note 42's verdict is certified for a vote a player without
the skill passes with probability g ≤ CHANNEL_ERROR = 0.10, whatever
that player does; recall of a problem shown before is one way, mixed per
member with random play (P §7.18 rule 9, G14) and answers chosen without
the skill (note 131), and the posing holds the mix to MAX_GUESS = 0.05
([note 136](136-skill-free-pass-of-a-group.md)). A problem alone meets it
by recall when R(S_p, t) ≤ 0.05, that is, when it was last seen at least

  t* = (MAX_GUESS^(1/DECAY) − 1)·S_p/FACT = 1701·S_p days

ago: 829 days for a problem shown (Again), 2,382 for one solved Hard,
6,318 Good, 23,509 Easy. (At a month, the model's recall is 0.25, 0.41,
0.59 and 0.81: higher than "highly unlikely", because FSRS-4.5's weights
were fitted to items people study on purpose; it is the model the game
plans with, so it is the one applied.)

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
largest when it was solved Easy: 23,509 days. The posings are densest on
the all-Hard path of §2, with the lesson's 7 on day 0: a player can solve
one lesson problem fast and later reviews slowly, so the two combine.
That schedule makes

| t* of the problem | posings within it |
|---|---|
| 829 days (shown) | 20 |
| 2,382 days (solved Hard) | 23 |
| 6,318 days (solved Good) | 26 |
| 23,509 days (solved Easy) | 32 |

so N = 32 (`posings_within_recall`; POOL_PROBLEMS = 32). A later window
holds fewer posings, since the intervals only grow. The count first
written here, 23, paired each path with its own grade's t* and missed
the mixed case; 30 was §2's count and fell short of it. Nothing is generated during play: every problem posed is a
stored problem that went through the gates.

**Players who fail (partly open).** A failed review leaves the unit's
stability low, so the next review comes within days; a failed lesson
waits for a later day and may be retried the next. The governing docs cap
neither: a failed review is a lapse (`sLapse`) and the planner reviews
again; a failed lesson is retried or its prerequisites researched, by the
planner's objective (note 42 Q3, decision 2026-12-01 "Prerequisite
remediation is decided by the planner's objective"). No stored pool keeps
such a player under the bound, since t* is years.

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
pool's POOL_PROBLEMS problems, whose recalls' product meets the bound while their
mean recall is at most 0.905; the worst path above (a lesson retried
the next day, problems solved Good) has 0.89, and an answer sheet's share
adds to it (note 136).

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
