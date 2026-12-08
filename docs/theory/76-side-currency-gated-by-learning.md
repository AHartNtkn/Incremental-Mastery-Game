# 76. Interactions besides learning, and a second currency that learning gates

**Status:** rule (Claude, 2026-11-26). Prop. 8's hypervolume is replaced by
design.md A9 "How a puzzle is scored": the bonus grows with the area the
solutions cover together on the puzzle's radial chart
(`game/src/core/puzzles.ts` `chartArea`). Governs: any outer-loop mechanism other than lessons and reviews:
what it may buy, what funds it, and the knowledge index that gates it.

**The question.** Lessons and reviews are the only ways to touch the
economy, so the game has long stretches with nothing to do. The project lead
(2026-11-26, project chat) asks for other interactions, available more
often, that give the player something to think about and to spend on, as
the upgrades do in the racing game of [design.md](../design.md) M2. His
constraint: "actually learning material and reviewing material, when those
options are available, they should dominate the other options." His
candidate direction, the same day: a secondary currency for non-learning
upgrades where every upgrade line "bottom[s] out at some point, requiring
learning or reviewing in order to get past that threshold."

Later the same day (project chat, 19:26) he added: the second currency
should run in real time with plain incremental upgrades, not the bubbles
and harvest that exist only for learning's incentives; reviews should
unlock those upgrades or make them stronger; and the main side activity
could be open-ended optimisation puzzles in the style of Zachtronics games,
dotted over the map and unlocked by prerequisites: a declarative-dragging
slot whose moves are the tools being learned, solvable many ways, whose
score sets the currency's rate. At 19:29 he added that monuments and their
problems should be bought only with the second currency, and that most
side purchases should be small aesthetic flourishes (gardens, trees, road
upgrades) on what inspiration builds, while new buildings and essential
infrastructure stay tied to learning. §2 (Props. 7–9) and §4 test these
against the same definition. Revised 2026-11-26.

This note makes "dominate" a definition (§1), derives what any such
mechanism may and may not do against the adopted economy (§2), picks the
index that gates it (§3), and states the mechanism (§4) and what it cannot
enforce (§5). No research ask is needed: everything that decides the design
is derived here, and what is left is a playtest parameter or a simulator
measurement (§5).

**Governing inputs.** Principles 3, 4, 7, 8, 9, 13; decisions of
2026-11-23 (topics are purchased) and 2026-11-24 (capped harvest funded by
study, rate g(I) = log(1 + I), freed resources, failed lessons earn no
credit, no daily goal); 2026-11-25 (gain then bias; the lesson offer is
ℓ + 1); notes 12 Q3, 13 (Q4, Q5(a)), 14, 46; brainstorm 03 (first version); the game's
economy as implemented (`game/src/core/economy.ts`, `game.ts`, `memory.ts`,
`value.ts`).

**Names (2026-11-26).** The learning currency, the harvest that study
funds and that buys buildings, is **inspiration**; the second currency is
**coins**. The project lead pointed out that coins fit the side currency (bought
with outright, growing steadily) and that the learning currency needed
another name. A first choice, timber, was dropped the same day: most
buildings are skill buildings that look like ordinary households and
workshops, so a physical good, with a granary or timber yard and woodland
to make it, would belong to a small minority of the town and fit none of
the rest. An abstract quantity fits every role the learning currency has:
study inspires the town, the inspiration comes in over the following day,
the town can hold only so much at once (the cap), enough of it expands the
town (buys a building), and finishing a construction inspires the next
one (the freed share, which then reads as a reward, never a refund, as the
2026-11-24 decision asks). Of the project lead's suggestions (growth points,
inspiration, ambition), inspiration is the one that is naturally produced
by learning and naturally spent on building something new. Throughout this
note, "inspiration" is the currency the adopted economy (notes 11–14,
`economy.ts`) calls money or coins.

## 1. What "learning dominates" means

The outer-loop state is the inspiration purse (store, ripe, fields), the posted
price P, the memory, the built set, and whatever the new mechanism adds
(its state Σ). At any moment the player has learning tasks A_L (the
planner's reviews and offered lessons) and side actions A_S. A player
policy chooses, each day, which tasks to do, how hard to try, in what order,
which offered lesson to build, and which side actions to take.

A mechanism **keeps learning dominant** if it has all five properties:

- **D1. Money separation.** No side action changes the inspiration purse, the
  posted price, the harvest credit, the memory, the planner's inputs, or
  which tasks exist and what they contain. Then every payoff a learning
  task already has is untouched, along every path.
- **D2. Time separation.** No side opportunity expires, decays, or pays
  more for being taken at a particular time (no timed boosts, no limited
  offers, no streaks), and what a side activity earns depends on the best
  result reached, not on when it was reached. Then doing the available
  learning tasks first never loses a side opportunity, and where a
  threshold binds it gains one: learning first weakly dominates side play
  first at every moment.
- **D3. Learning-only ceiling.** Side progress Ψ(t) is bounded by a
  function Φ(L(t)) of a learning index L, every side line reaches its
  ceiling with finitely much side currency, and only learning tasks move
  L. Past any finite amount of side play, the only action that raises Ψ is
  a learning task. (This is the project lead's "bottoming out".)
- **D4. The index ranks policies as the learning objective does.** L never
  decreases, and for every player policy L(T) equals the scheduler's
  objective accumulated to T, up to a bounded tail. Then a player who is at
  a ceiling and chooses learning actions to raise L is choosing them to
  raise the learning objective: skipping, failing on purpose, or picking a
  lower-value lesson can only lower it.
- **D5. Nothing breaks.** No outcome (a failed task, an absence) lowers L
  or takes back side progress (design.md's screen philosophy, "Honest, never harsh").

D1–D2 make learning and side play complements: the player never gives up
one for the other. D3 makes learning the only way forward once side play
is exhausted. D4–D5 make that pressure point toward the right learning, not
merely toward more activity.

## 2. What the adopted economy rules out

**Proposition 1 (inspiration cannot fund side purchases).** Spending inspiration on
anything but buildings weakly increases, on every path, the set of offered
lessons that cannot be paid for, and strictly increases it on some path.

*Proof.* `ripen` holds store + ripe at min(cap, store + ripe + F), where F
is what the fields could release in the elapsed time; with a pause instead
of a discard, F does not shrink when there is more room. Spending x first
gives min(cap, store − x + ripe + F) ≤ min(cap, store + ripe + F), so the
inspiration at every later moment are weakly lower, and purchase feasibility is
monotone in inspiration. Strictness: the burst construction adopted on
2026-11-24 (note 13, "One currency attains the literal target") clears a
two-lesson day only from an arrival wallet of at least 2P − e = 1.92P,
which is the cap itself. Any side spending that is not refilled before a
two-lesson day leaves the arrival wallet below the cap and blocks the
second lesson. ∎

So the second currency is not redundant here: it is required. Note 13
found extra currencies unnecessary *for pacing* (one currency with a cap
and a refund attains the target), and brainstorm 03's first version rejected an idle
"gold" because it could buy nothing that matters. Neither applies: this
currency exists because inspiration has no room for a second sink (Prop. 1), and
the ceiling of D3 is what keeps it from becoming money that does not
matter.

**Proposition 2 (inspiration multipliers are void or break pacing).** The price
is posted as one mean lesson's minutes × the rate (`priceAt`). An upgrade
that multiplies inspiration income by m either also multiplies the posted price,
and then changes nothing inspiration can buy, or it does not, and then each
study minute buys m times as much building, which breaks the
non-abundance half of the 2026-11-23 balance target (the player can
afford every offered lesson and more). ∎

**Proposition 3 (uncapped side income is decoupled).** If side progress is
not bounded by a learning index, a player who stops learning keeps
progressing on the side forever (with idle income) or for as long as the
side currency lasts. Side progress then says nothing about learning, which
is exactly the desynchronisation the project lead warned about. This is why D3 is a
requirement and not a balancing choice. ∎

**Proposition 4 (separation preserves every guarantee).** If the side
currency satisfies D1, then for any fixed sequence of learning actions and
outcomes, the inspiration purse, prices, memory, planner days and offers are the
same with or without the mechanism. Every result already established for
the economy and the scheduler (the pacing construction of notes 12–13, the
planner certificates of notes 48–49) holds unchanged. *Proof:* those
quantities are functions of the learning history and the clock only, and
D1 says Σ enters none of them. ∎

**Proposition 5 (what is tied to particular topics).** If something on the
side is unlocked or strengthened by particular topics, then among offered
lessons the side adds value to those topics beyond their learning value.
Note 13's tie example (two lessons with identical costs and earnings,
learning weights 1 and v) then has a side-optimal choice with learning
fraction v, for any v < 1. Two consequences:

- *Upgrade thresholds* have no content reason to be per topic, so they use
  one whole-town index (§3).
- *A puzzle* (Prop. 8) can only be played once the units its moves are
  made of are learned, so its unlock is per topic by necessity. The lesson
  choice is already the player's (decision 2026-11-24), and every offered
  menu carries a recorded loss certificate against the best lesson
  (decision 2026-11-25, notes 41 §5 and 47). A side preference among
  offered lessons can cost at most that certified loss, the same loss the
  game already accepts for choosing by taste. It cannot bring a lesson the
  planner did not offer. ∎

**Proposition 6 (compounding is a time preference).** If side upgrades
raise the side income itself, a unit of side progress is worth more the
earlier it comes, so where a ceiling binds the player weights earlier
increases of L more than later ones. That is a discount, which note 46
excludes from the learning objective. Because every level is gated by L
(D3), the side income is at most a function of L, so the distortion lives
only where the ceiling binds and vanishes from the long-run average (a
bounded multiplier leaves the gain unchanged). It can still reweight the
bias. This is the one residual of §5.

**Proposition 7 (what may make side returns respond to reviews).** The project lead
asks that reviews unlock side upgrades or make them more effective. The
game's memory model gives two per-unit quantities (`memory.ts`): the
stability S (days), which changes only when the unit is practised and is
the review interval, since a unit is due when its recall reaches the 90%
target and that happens at age S; and the recall R(t) = (1 + (19/81)·age/S)^(−1/2),
the modelled probability of recall now, which is 1 just after practice,
0.9 on the day the review is due, and keeps falling while it is overdue.
Worked numbers below use the game's constants (W, DIFF = 5, S_MAX = 3650).

- *Interval alone*, g(S) = log(1 + S), as the inspiration rate uses. A review
  done when due pays in expectation: at S = 30 a pass gives S ≈ 95 and a
  lapse S ≈ 4.5, so g goes from 3.43 to an expected 0.9·4.55 + 0.1·1.70 =
  4.28. But production in real time has no per-review credit, so S, and
  with it production, stays the same however long a review is put off:
  doing it late costs nothing, and the only loss from never doing it is the
  forgone growth. At the cap a review can only lower it (8.20 to an
  expected 7.72), so there skipping beats doing; with S_MAX = 3650 days
  that case barely arises in play. *(Revised 2026-11-26: an earlier
  version said this signal "would make skipping a capped review better",
  which is true only at the cap and overstated the problem. The real gap
  is the missing reason to review on time.)*
- *Recall alone.* Skipping lets it fall and a review restores it, but on
  schedule it averages about the same whether the interval is 2 days or
  200, so it does not reward building memory up, which is the point of
  the interval signal (the project lead, 2026-11-26).
- *Interval, held while current:* m_i = g(S_i) · min(1, R_i(t)/0.9). The
  second factor is exactly 1 until the review falls due (R ≥ 0.9 ⇔ age ≤ S)
  and then follows the model's recall: 0.92 at twice the interval, 0.75 at
  five times. Building memory up pays through g(S), a failed review lowers
  it honestly as in the inspiration rate (decision 2026-11-24), and a review left
  overdue now costs production. Nothing stops or breaks (D5): the slide
  is gradual and the review restores it.

**Memory multiplies upgrades; it is never an income (the project lead, 2026-11-26
19:46–19:49).** A building's coin production is U_i · m_i: U_i comes only
from upgrades bought with coins (zero if none were bought), and m_i
multiplies how effective they are. Reviews pay nothing out by themselves,
and memory with no upgrades yields nothing. This is what keeps the two
currencies distinct mechanics: inspiration is paid per task at the rate of the
town's knowledge; coins come from what the player bought, and memory only
amplifies it. The project lead first rejected tying coins to memory at all, because
a description of it as review-driven income made it sound like inspiration's
mechanic; he approved it once it was framed as amplifying upgrades. With
U_i ≥ 0 bought and fixed, every property of m_i above carries over
unchanged: building memory up pays, a review left overdue sags production
gently, a failed review lowers it honestly, and nothing stops or breaks. It
also gives the racing game's structure (design.md M2): what you bought pays
more the better you have done the core activity. ∎

**Proposition 8 (open-ended puzzles keep learning dominant under five
conditions).** A puzzle is a declarative-dragging slot whose moves are
skill units, with an objective score (for example, reach a target in the
fewest moves) and many solutions; the best score so far sets a side
currency rate. It keeps D1–D5 if and only if:

1. *Its unlock is derived, not declared.* The units its moves use are read
   from its move set by the same compiler that builds items (rule 12), and
   it opens when all of them are learned. Then it never asks for a skill
   the player has not been taught, and its effect on lesson choice is
   bounded as in Prop. 5.
2. *It is not study.* Puzzle play updates no memory, earns no harvest
   credit, and does not count toward the planner's assumed study time.
   Otherwise the player would schedule practice the scheduler does not
   control (design.md: the player never decides when a review comes up), and open-ended play, which is not graded per
   unit, would enter an honest assessment (design.md, "Honest, never harsh").
3. *Its rate is bounded.* Each puzzle has a best possible score or a cap
   on the rate, so optimising unlocked puzzles is finite and D3 holds:
   once they are solved as well as the player can, only learning opens
   more.
4. *Its rate depends on the best result, which persists.* This is D2: the
   puzzle is never worse for being played after the day's tasks.

*Several metrics per puzzle* (the project lead, 2026-11-26: moves, distinct moves,
or whatever the domain's puzzle API exposes). Let each solution be a point
in metric space and let the rate be a function H of the set of all the
player's solutions to that puzzle. Conditions 3 and 4 become:

- *Monotone under adding a solution:* H(S ∪ {x}) ≥ H(S). Then no new
  solution undoes earlier progress, and fixating on one metric is always
  safe.
- *Strict for every new non-dominated solution:* if x is better than every
  solution in S on some combination (not dominated), H(S ∪ {x}) > H(S).
  Otherwise a real improvement can earn nothing.
- *Bounded:* each metric has a best possible value, so H is at most its
  value at the ideal point.

The convex hull the project lead names is monotone and bounded but not strict: a
non-dominated solution lying inside the hull's lower boundary adds no area,
so a genuine trade-off point would pay nothing. The hypervolume of the
region the solutions dominate, measured from a fixed reference point (the
worst value counted on each metric) to the ideal point, has all three
properties. Among unary set indicators it is the one known to be strictly
monotone under Pareto dominance (Zitzler, Thiele, Laumanns, Fonseca and da
Fonseca, "Performance assessment of multiobjective optimizers", IEEE TEC
7(2), 2003). So the rate is a bounded increasing function of the
hypervolume; the metrics, the reference point and the ideal point are the
puzzle's chosen inputs, and the hypervolume is computed, never typed.

*Where solutions land* (a hint that a better solution exists) may only show
real solutions. A distribution of invented players' results is the faked
ranking design.md's "Honest, never harsh" excludes. Real sources are the solutions found while
the puzzle set was chosen (see the authoring item of §5), shown for what
they are, or other players' solutions once there are other players.
Showing them changes no payoff, so it touches none of D1–D5.
5. *Learning raises its return.* Its rate (from its solutions) is
   multiplied by the mean of m_i over the nodes whose units it uses
   (Prop. 7), as an amplifier, never an income of its own; its upgrade
   levels are gated by L. Then the day's reviews make the puzzle pay more,
   so doing them first is better, not merely no worse.

Puzzle play takes minutes, not taps, so unlike shallow upgrades it does
use the player's time. Conditions 4 and 5 make learning first the better
order at every moment, and the day's tasks are few and do not expire
within the day. What no rule can do is make a player spend time on tasks
they choose not to do (§5). The interfaces rule holds as for items: the
player commits every move (decision 2026-11-24). ∎

**Proposition 9 (flourishes on foundations, and monuments).**

*Flourishes.* If every side purchase attaches to something learning built (a
building, a road, a plot), the set of things the second currency can buy
is bounded by the built town, which only passed lessons enlarge. That is a
second ceiling of the D3 kind. On its own it fails D4 the way "buildings
built" does in §3 (reviews never move it), so it complements the L
thresholds rather than replacing them: foundations bound *what* can be
flourished, L bounds *how far*. A purely aesthetic flourish feeds nothing
back into income, so the more of the side spending is aesthetic, the
smaller the compounding residual of Prop. 6. If buildings differ in how
many flourishes they carry, the lesson choice is swayed within the offer's
certified loss (Prop. 5); equal flourish room per building removes even
that.

*Monuments.* Buying a monument with the second currency puts side play in
front of whatever the monument holds. If its problems were learning tasks
(graded, updating memory, as the 2026-11-24 capstone was described), side
play would decide which learning exists, which breaks D1, and learning
would no longer dominate: it would depend on grinding. If its problems are
puzzles under Prop. 8 (not study, bounded rate, best result persists,
opened by the units their moves use), nothing is gated but side play. So a
monument bought with the second currency is a larger puzzle site, and its
problems are puzzles. ∎

## 3. The learning index

D3–D5 need an index L that is moved only by learning tasks, never falls,
moves for reviews as well as lessons ("requiring learning or reviewing"),
and ranks policies like the scheduler's objective (gain, then bias: total
undiscounted node-days of knowledge, decision 2026-11-25). Five candidates,
evaluated against those requirements:

| Candidate L | Fails | Counterexample |
|---|---|---|
| Buildings built | D4, and "or reviewing" | Reviews never move it; at a ceiling, skipping every review costs nothing on the side. |
| Credited standard minutes | D4 | A deliberately failed review on a day the planner leaves unfilled (the rest days below the hold budget, note 49) buys several relearning reviews, each credited; failing on purpose raises L. |
| Current inspiration rate Σ log(1 + S) | D5 | A failed review lowers S (`observe`, `sLapse`), so a passed threshold would be lost. |
| Record rate (high-water mark of each unit's S) | D4 | A maintenance review at the stability cap S_MAX never sets a record, so at a ceiling it is worth nothing, although the scheduler's objective values it. |
| **Collected node-days** (below) | none | — |

**Collected node-days.** For each learned node i let f_i(t) be the
scheduler's own node recall: the product of its units' recalls, exactly as
`nodeInt` in `game/src/core/value.ts` integrates it, undiscounted (implemented by
`nodeDayFlat` in that file, the planner's undiscounted daily node integral, which `rDayFlat` also calls). Node i's
node-days accrue continuously and are **collected** at the day stamp of any
day on which a task practised one of its units (a review of it, a review or
lesson of a node containing it, its own lesson). L(t) is the total
collected so far. It must be computed by that one function, never by a
second implementation (rule 12).

It meets each requirement:

- *Only learning moves it:* collection happens only on a practice; a day
  with no task collects nothing.
- *Never falls (D5):* it is a running total of nonnegative amounts. What
  has accrued but not yet been collected is kept, not lost.
- *Reviews and lessons both move it:* every task collects the nodes it
  practises; a lesson also starts a new node accruing.
- *Ranks policies as the objective (D4):* collected node-days to T equal
  the objective's undiscounted node-days to T minus, for each node, what
  accrued after its last practice before T. That tail is at most one
  inter-practice gap's worth per node, so it is bounded for any player who
  keeps the course, and vanishes from the long-run average. Hence
  L(T)/T → the gain and L(T) − gain·T orders policies by bias, the
  scheduler's own criterion. Failing on purpose lowers the modelled recall
  and so every later accrual; skipping a review leaves recall decaying;
  choosing a lower-value offered lesson accrues less. None can raise L.
- *Order does not matter:* practice is stamped on the day lattice
  (game/README choice 13), so a day's collection depends on which tasks
  were done, not their order, and uncollected node-days wait for the next
  practice, so stopping early forfeits nothing.

It also closes a gap the inspiration rate leaves open. With g(I) = log(1 + I) over
stability, skipping a review never lowers the inspiration rate while a failed one
does, and at the cap a review's expected rate change is negative (note 13
Q5(a)); the only inspiration reward for a maintenance review is its credit, which
waits in the fields while the storehouse is full. Under collected
node-days, the maintenance review the scheduler plans is worth what it
contributes to the objective. That inspiration-side gap is unchanged by this note.

## 4. The mechanism

1. **A second currency**, separate from inspiration, never convertible to or from
   inspiration, and with no effect on prices, harvest, storehouse, planner,
   research timers, task content, hints or walkthroughs (D1; Props. 1, 2, 4).
2. **Real time, its own look.** It accrues continuously from production in
   the town and from puzzles, with no bubbles, no ripening, no granary and
   no collection step. The harvest machinery exists for learning's
   incentives (decision 2026-11-24) and is not needed here: what bounds side
   progress is D3, not a cap. Keeping it visibly different from the
   harvest separates the two currencies in the player's mind.
3. **Shallow upgrades.** Buildings' production of the second currency, its
   storage if any, and town decoration and materials, bought with it.
   Production is U_i · m_i: what was bought with coins, amplified by the
   building's memory m_i = g(S_i) · min(1, R_i/0.9), its review interval
   held while the review is not overdue. No upgrades, no production
   (Prop. 7).
4. **Most purchases are aesthetic flourishes on learning-built foundations**
   (gardens, trees, road upgrades, building materials): each attaches to a
   building, road or plot that learning paid for, with the same room on
   every building (Prop. 9). New buildings and essential infrastructure are
   never bought with the second currency.
5. **Open-ended puzzles** placed around the map, under the five conditions
   of Prop. 8: unlocked by the units their moves use, not study, bounded
   rate, best result persists, rate amplified by m_i of the nodes they use. Puzzles are hand-authored, far fewer than skills and more
   involved than a skill's problems: like a sampled item or a taught
   method, a puzzle (its target, its move set, its metrics with reference
   and ideal points, its rate curve) is a chosen input (rule 12). What is
   derived from it is still computed, never typed: the units its moves use,
   hence when it opens, each solution's metrics, and the hypervolume of all
   the player's solutions, which sets the rate.
6. **Monuments** are bought with the second currency, open only when the
   units their problems use are learned, and hold puzzles under Prop. 8,
   not graded tasks (Prop. 9).
7. **Every level of every upgrade line has a threshold on L**, the town's
   collected node-days (§3), one index for all lines (Prop. 5). Each line
   has finitely many levels below any threshold, so every line bottoms out
   (D3). Thresholds never move back (D5).
8. **Nothing timed.** No boosts that run for a period, no offers that
   expire, no streaks, nothing that decays except an overdue
   building's amplifier, which the review restores (D2, D5).
9. **What the player sees** follows [design.md](../design.md)'s screen philosophy: a
   locked level shows how much knowledge it still needs; a building shows what its next review will add
   to its production; a puzzle shows the rate its
   best result earns. Wording and art are governed by the vision documents
   and brainstorm 09.

**The wonder.** The prototype's wonder (decision 2026-11-24) becomes such a
monument: bought with the second currency, its problems puzzles under
Prop. 8. That decision's "costs nothing" and its capstone of graded
problems are amended there to point here. It stays the prototype's end
goal; what its puzzles look like remains the open question of brainstorm 05.

## 5. What this cannot enforce, and what is left

- **Time preference at a binding ceiling (Prop. 6).** Where a ceiling
  binds, compounding side growth weights earlier node-days more. It cannot
  change the gain, and below the hold budget the planner itself still runs
  with the provisional δ = 1/180, which weights the same direction
  (decision 2026-11-26, "Problem 49 answered"). Its size on the bias is a
  simulator measurement (the side-optimal and the planner's choices on the
  same days), to be run when the mechanism is implemented, not a research
  question.
- **A standard for authoring puzzles.** A puzzle is a different artefact
  from a skill's problem: open-ended, many solutions, judged by how good a
  solution can be rather than whether it is right. Its standard is mainly
  one of the *set*, not of each puzzle: two good puzzles that ask for the
  same thought make the set worse. So the procedure is selection, not
  design in isolation: generate many candidates from the finished kit,
  play them, and choose the set that is collectively best (interest,
  uniqueness, non-redundancy), as Zachtronics describe their own process
  (the project lead, 2026-11-26). What makes a set best, and how candidates are
  generated and judged, is open and is to be researched and derived like
  the other procedures, not borrowed from a convention. Two constraints
  already bind it: a candidate's move set must be the subject's compiled
  interfaces, so the work comes **after the subject's DAG and interfaces
  are complete** (order of work, steps 5–7); and for Book I the candidates
  cannot be played or judged by the project lead (rule 10, decision 2026-11-25).
- **Cadence and prices.** How often side purchases come up, the threshold
  spacing, production rates and costs are player-experience parameters the
  learning objective does not determine. They are prototype stopgaps
  (game/README "choices made here"), tuned by playtest. By Prop. 4, no
  value of them can touch the inspiration economy or the scheduler.
- **Honesty of the model.** L rises only through modelled recall, which
  rises only by passing tasks. Help from outside the game is outside every
  economic guarantee, as it already is for inspiration.
- **Session time.** Dominance here is about returns: every side activity
  pays more after the day's tasks than before them. A player who spends a
  session on puzzles and skips the tasks is choosing that; no economic rule
  can stop it without punishing play (design.md, "Honest, never harsh").
- **Practice the model does not see.** Puzzles exercise learned skills,
  and the memory model ignores that (Prop. 8 condition 2). Its estimates
  correct through the scheduled reviews' observed outcomes.
- **Production ordering on a short day.** Because a building's production
  is amplified by its own node's m_i, a player who stops early may prefer
  the reviews of well-upgraded buildings over the planner's order. The size
  of that is the same kind of simulator measurement as Prop. 6.
- **Engagement is not dominance.** Side play may bring a player back more
  often; that is intended. It cannot make them do a task the scheduler did
  not offer (design.md: the player never decides when a review comes up), and D1 forbids it from offering one.
