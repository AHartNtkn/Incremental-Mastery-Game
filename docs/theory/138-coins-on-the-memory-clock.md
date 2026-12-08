# 138. Coin prices when the content ends at the last lesson: completion and leave-one-out for every player

**Now (2026-12-08):** superseded by note 161 §§3–6. Every bound here is required of every player and every pace, so the fastest pace sets the puzzle count; the targets are the typical player's (note 166), and the wall is relative to the player's own course (note 148 §6), which removes the pace term. Kept for its §1 (the total price is a number of the course) and §2's wall formula. The status below is the note's history.

**Status:** research (Claude, 2026-12-03; rewritten 2026-12-07 for "mastered means passed", decision 2026-12-06). Settles: the total price (§1), the wall formula (§2), and a bound that holds for every production, gate and price rule (§3): with the content ending at the last lesson, a month's leave-one-out wall allows at most 3 puzzles for a player who studies an hour a day, and at most 1 for one who studies three hours a day, unless the town's income falls after the course ends. The current production allows 1 puzzle (§4). Three ways out remain, each giving up one goal (§5). Reviews are to raise a building's rate permanently (the project lead, 12-06 23:57), which rules out §5(i). The month was his example of a long wait, not the wall (12-07 00:06): the wall's length is to come from a defined method, [note 148](148-unreasonable-wait.md), and §3 to §5's numbers, all for a month, are redone from it. Governs: coin production, gates, the total coin price, F_max and k, and the coin bound on the puzzle count (design Part D item 3; Q-SESSIONLEN, Q-REWARDS, Q-COINPRICE, Q-PUZZLESET). Numbers: [`138-coins-on-the-memory-clock.py`](138-coins-on-the-memory-clock.py), from the course and the memory model alone, with no player simulated.

**The question.** The project lead's coin rules (`coins-in-the-project-leads-words.md`, "What his words settle" items 5, 7, 11 to 15) ask for prices in what has been bought, and two walls. Everything is bought about when the content ends, and not before. A player with every puzzle but one cannot buy everything without an unreasonable wait, such as a month (12-03 01:59). How long a player plays each day must not matter (Q-PLAYTIME), and there is no reference player. The content ends when the player "finishes mastering all of the skills and has decent scores on all of the problems" (11-26 22:20), and a skill is mastered once the player solves one of its problems correctly, unaided and rated medium or easy for time, in a review on a later day or in a lesson taken without the example and practice (approved 12-07 00:30, after "10 years is an INSANE requirement for mastery", 12-06 23:30). So the content ends at the last skill's first good rating, at its lesson or its first review, about a day after it on the memory model (FSRS-6, S₀ = 0.28 days). This note finds what those rules allow.

## 0. What each coin value comes from

Every coin value starts from the project lead's constraints in the constraints file (removed 2026-12-07; see git history). The memory model enters only where a constraint involves learning or reviews (C2, C11, and C5 through when the content ends).

| Value | Constraints | Memory model enters? | Status |
|---|---|---|---|
| A building's income, its form | C1 (real time, never paid per lesson or review), C2 (learning caps and amplifies), C11 (a passed review raises the building's own rate, and poor reviews can undo it; 12-07 03:00) | Yes: the rate follows the skill's review record | Form open: which function of the review record (ask 126) |
| Levels per building: 12 | C3 | No | Settled |
| Level gates | C2 (upgrades bottom out until learning or reviewing passes a threshold) | Yes | Open with the income form |
| Level factor k | C7 (in the limit, levels weigh as much as puzzles: k¹¹ = F_max) | No | Follows from F_max |
| Puzzle budget F_max | Z2 (bonuses add, and are "the best upgrades possible"), C7 | No | A free knob (N2): Z2 gives a floor and nothing gives a ceiling yet |
| Each puzzle's bonus | Z2, and equal shares (ours) | No | (F_max − 1)/P |
| The total price C | C5 (everything bought about when the content ends), C10 (from the course, no stand-in), I12 (playtime does not matter) | Only through when the content ends: the last skill's first good rating | Derivable once the income form is fixed. "Within 7 days of the end" is our reading of C5's "shouldn't take that long", using C9's seven days |
| The price multiplier and how C is split across purchases | C4 (one town-wide multiplier; a new building's first upgrades cheap), C8 (always a reason to build up), C9 (absences up to 7 days) | Only through the gates | Open (ask 126) |
| The puzzle count | Z5 (follows from the course), C6 (leaving one out costs an unreasonable wait), I12 | No | **Gap:** C6 gives no method for how long an unreasonable wait is ([note 148](148-unreasonable-wait.md)) |
| How long buying runs past the last lesson | C5, C6, C11 | Yes: reviews pay for it | Follows from the wall's length |
| A monument's price | Z3 (more than an upgrade; about one a session) | No | **Gap:** a session is one return, but how much it earns is open; one day's income was his example, not a constraint (12-07 02:49; note 148 §5) |

## 1. Prices in what has been bought fix the total

The j-th purchase costs a function of the course, the item and the purchases before it (rule II.19's θ·g^U·b_ℓ is one such function). Every player who buys everything buys the same items: every level of every building, and every monument. So the total C is a number of the course alone, the same for every player. For the walls, only C matters; the shape of the prices matters only mid-course (§6).

## 2. The walls, measured from each player's own end

A player whose lessons take T days ends at about day T, its last skill's first good rating (at most a day or so after its last lesson; the difference is left out below). Let E(t) be what it has earned by day t with every puzzle at its best.
- **(a) Completion.** Every full player can buy everything within 7 days of its own end: C ≤ E(T + 7) for every T in the class.
- **(b) Leave one out.** A player missing one puzzle, whose bonus is then 0, cannot buy everything until at least W = 30 days past its own end. With P equal bonuses that add (11-26 22:10) and budget F_max, it earns at most (1 − δ_p) of what the full player earns, δ_p = (F_max − 1)/(P·F_max) < 1/P: it cannot afford more levels than the full player, so it earns no more relative to it.

Let D be the full player's earnings by its end, counted in days of its income after the end. If C is set by this player's own course, a player missing one puzzle reaches C at W = (δ_p·D + 7)/(1 − δ_p) days past its end. A slower player's earlier buildings earn for longer, which shortens its wall by about half the difference in course lengths: W ≈ δ_p·D − ΔT/2 + 7. The wall needs D, earnings before the end, to be large against income after it.

## 3. The bound: income after the end must fall, or the puzzles must be few

Apply (a) and (b) to one player, with and without one puzzle: (1 − δ_p)·E(T + 30) < C ≤ E(T + 7). So

  E(T + 30)/E(T + 7) < 1/(1 − δ_p):

**in the 23 days from a week to a month after its last lesson, a town must earn less than δ_p/(1 − δ_p), about 1/(P − 1), of everything it earned up to a week after it.** This holds for every production rule, gate rule and price rule, and for every memory model.

If the town's income in those 23 days is at least its average up to day T + 7, then 1 + 23/(T + 7) < 1/(1 − δ_p), that is δ_p > 23/(T + 30), and since δ_p < 1/P:

  P < (T + 30)/23.

Otherwise its income must fall after the end, below that average, by a factor φ > 23·(1 − δ_p)/(δ_p·(T + 7)), about 23·(P − 1)/(T + 7). Grade 4's lessons take 2,845 standard minutes (the 273-skill DAG), so at his playtime examples (15 minutes, an hour, "or more", 11-24 16:51 and 12-01 20:18), with F_max → ∞:

| Studies a day | Lessons take | Most puzzles, income not falling | Fall needed for 5 puzzles | 10 | 25 |
|---|---|---|---|---|---|
| 15 minutes | 190 d | 9 | none | 1.1× | 2.8× |
| an hour | 47 d | 3 | 1.7× | 3.8× | 10× |
| three hours | 16 d | 1 | 4× | 9× | 24× |

The faster the player, the tighter the bound, and the rules hold for every playtime (CLAUDE.md ruling 5). Reviews add study time, so real courses are somewhat longer than these and the bound somewhat looser.

## 4. The current production fails

The current production (note 76) is u·k^(ℓ−1)·ln(1 + S)·min(1, R/0.9) per building. It rises as the skill's stability grows, so a town's income after its last lesson is its highest, and §3's first case applies. Worse, the slow player's earlier buildings earn for longer, so at its own end it already holds more than C. Walls with the end at the last lesson, in days past the player's own end, for players who study 15 minutes, an hour and three hours a day; levels left out (buying them raises later income against earlier income, so it only shortens these walls), F_max = 10, daily returns:

| Production per building | P = 1 | P = 2 | P = 4 | Most puzzles (at F_max) |
|---|---|---|---|---|
| ln(1 + S) (current) | 0 / 66 / 82 | 0 / 0 / 15 | 0 / 0 / 10 | 1 (100) |
| constant | 54 / 125 / 141 | 0 / 3 / 19 | 0 / 0 / 11 | 1 (10) |
| 1/√S | 902 / 970 / 986 | 0 / 21 / 36 | 0 / 2 / 16 | 1 (5) |
| 1/S | over 4,000 days | 614 / 685 / 701 | 0 / 44 / 60 | 3 (10) |

A production that falls with S does better, as the project lead's "rates ... based on something like the time till next review ... a fast player does actually have 3 times the rate as the slow player that spends 3 times as long" (11-24 16:47) suggests. But none of these smooth rules reaches 4 puzzles: they fall too slowly to make income after the end small against what came before.

## 5. Three ways out, each giving up one goal

Every way out of §3 gives up one of his goals. Which goal gives way is his choice (design philosophy: "the project lead chooses among goals").

- **(i) Income falls when the lessons end.** A building earns mainly in the days just after its skill's lesson, and little once the skill is kept by reviews. The fall needed is §3's φ. This is feasible for any P. A building paying at rate 1 until its first review and ε after it, with 1/ε = (30 + T_slow/2)·P/S₀, gives every player from 15 minutes to three hours a day a wall of 240 to 360 days, at P = 10, 25 and 40 alike (P = 25: 1/ε ≈ 11,000, walls 249, 320 and 335 days). It is in his 11-24 words: the fast player earns at the higher rate. What it gives up: a kept skill earns little, so upgrading an old building buys little, against "there's always some incentive to build them up" (11-26 21:42) and reviews making "those upgrades more effective" (11-26 19:26). The puzzle count is then no longer capped by the wall: the more puzzles, the steeper the fall, and a further goal must say where to stop.
- **(ii) Few puzzles.** Keep income that grows with the town, and the walls as they are. Then P < (T_fast + 30)/23: 3 puzzles if the fastest player the game serves studies an hour a day, 1 if three hours. What it gives up: "The number of puzzles should be set by the total number of skills" (12-06 23:09), and his earlier "about 1 to 10" puzzles to skills (11-26 19:32).
- **(iii) Coin buying runs on past the last lesson.** The top coin gates open on review milestones after the course, which "upgrades ... bottoming out ... requiring learning or reviewing in order to get past that threshold" (11-26 19:00) allows. With income flat after the end, the coin end must follow the last lesson by L > 23·P − T − 30 days. For 10 puzzles that is 153 days at an hour a day and 184 at three hours; for 25 puzzles, about 500 days. What it gives up: "everything is bought about when the content ends", since the coin end is no longer mastery. It also gives up part of "10 years is an INSANE requirement": the wait is shorter, but of the same kind.

A fourth reading, a wall that shrinks with the course (a month for a 15-minute player, less for faster ones), would give up his month as the wall for every player. It is not proposed.

## 6. The split of the total across purchases

Walls (a) and (b) depend only on the total C, so the split of C across purchases is free as far as they go. The other rules constrain it: prices exponential in what has been bought (11-26 22:07), new buildings' first upgrades cheap (22:20), always an incentive to build up (21:42), and something affordable within a return (O1). Which split works depends on §5's choice. Under (i) most income arrives with each lesson, so purchases can follow the lessons. Under (ii) income grows with the town, the usual incremental shape. Under (iii) a tail of review-gated levels must be priced. Ask 126 states the split once the choice is made.

## 7. What stays open

1. **The wall's length** ([note 148](148-unreasonable-wait.md)); with it, how many puzzles and how long buying runs past the last lesson. §5(i) is ruled out: reviews are to raise a building's rate permanently (12-06 23:57).
2. **How often players return.** A player who plays only once a week is not a design case (the project lead, 12-07 03:00: "A player that plays only once a week should not seriously be considered"), so ask 126's weekly-returner question is dropped; the coin rules are derived for players who return daily, and the spread across a few days between returns is checked once the income form is fixed.
3. **The split and monument prices** (§6): ask 126.
4. **F_max**, between the "best upgrade" floor (11-26 22:10) and the walls.
5. **The memory model and the course.** The numbers here are on FSRS-6 (decision 2026-12-06) and the 273-skill DAG's 2,845 lesson minutes; the DAG on main is being rebuilt and has no lesson minutes yet. §3's bound does not depend on the memory model; §4's and §5's numbers do, and the script recomputes them from the game's constants.

Until these are settled, the game's coin numbers stay computed on the reference player (design Part B), as docs/questions.md records.
