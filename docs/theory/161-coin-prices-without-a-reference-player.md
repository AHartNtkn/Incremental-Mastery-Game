# 161. Coin prices without a reference player

**Status:** open (Claude, 2026-12-07); §4 shows Q had no solution under the paragraphs as they stood; the rate now follows learning pace, ask 126's answer gives that rate (§6). Governs: the coin schedule (`game/src/core/coin-schedule.ts`,
`coins.ts`). Until it is settled no course has coin prices and the game offers only free workshop openings.

**Why it is open.** The coin numbers were computed by notes 85, 88 and 90 on a reference player: the fastest
member of a class of players, simulated through the course, whose purchase times fixed every price, gate,
level factor and puzzle step. Accepted text has no reference player, so that calculation and the stored
paths it read are removed. This note states what accepted text gives and asks what it determines.

## 1. What accepted text fixes (design.md)

- **Form of a price** (A8 "What coins buy"): an upgrade's price is a function of U, the upgrades bought
  town-wide, and ℓ, the upgrades its own building has. "Waiting is never the best strategy": each purchase
  raises every later price by the same factor, so price(U, ℓ) = g^U·b(ℓ).
- **Count** (A8): twelve upgrades per building.
- **Weight** (A8 "Upgrades weigh as much as puzzles"): with every upgrade bought, the upgrades multiply coin
  income by F_max, the factor all puzzles give when each is solved as well as it can be. The last few of a
  building may add little.
- **Puzzles** (A9): F = 1 + Σ_p B_p multiplies income; B_p grows with the area a puzzle's solutions cover.
- **Monuments** (A9): cost more than ordinary upgrades; "a player who keeps playing can buy the last one
  shortly after mastering the subject's final skill, with roughly the same wait between one monument and
  the next".
- **Income** (economy philosophy, "Two currencies"): coins are a steady real-time income; how well the
  player remembers their skills multiplies what upgrades produce; some upgrades can't be bought until the
  player has learned or reviewed more.
- **Timing** ("Everything pays, and it all lands together"): a player who does everything finishes buying
  at about the time they have mastered every skill and have decent scores on every puzzle; one who skips a
  skill or a puzzle can't buy everything without an unreasonable wait (note 148).
- **Pace** ("Play time doesn't matter"): these rules hold for 15 minutes a day and for several hours.

## 2. The tension a calculation has to resolve

Coins arrive in real time. A 15-minute player takes several times as many days as a three-hour player to
master the course (note 148 §2: about twelvefold). If prices depend only on (U, ℓ):

- **Lands together for the fast player** means the coins the fast player earns by its mastery day just
  cover every price. The slow player earns over many more days and finishes buying long before its
  mastery, unless the knowledge gates hold it back.
- **Gates** ("can't be bought until the player has learned or reviewed more") can hold every player to its
  own learning: if the last upgrades open only at mastery, every player finishes at mastery. But then a
  slow player who skips a puzzle still has coins to spare when the last gate opens, so the leave-one-out
  wall fails for it; the wall works only where income is the binding limit.
- **Income tied to learning** (the amplifier) narrows the gap, since a slow player has fewer buildings and
  lower amplifiers for longer, but does not remove it: its days are still many more.

So the open question is:

**Q.** Find price(U, ℓ) = g^U·b(ℓ), the per-upgrade factors k_ℓ (Π k_ℓ = F_max), the puzzle steps B̄_p, the
gates τ(ℓ) on learning and the monument prices, as functions of the course data alone, such that for every
daily study time from 15 minutes to three hours: (i) a player who does everything finishes buying within a
short time of its mastery day; (ii) one missing any one puzzle, or any one skill, finishes only after an
unreasonable wait, by note 148's measure; (iii) monuments are spaced about evenly to that finish. Or show
that no such choice exists, and which of (i)–(iii) must be weakened, with what each weakening does.

## 3. What would settle it

If (ii) can hold for every pace only when the wall is relative to the player's own time (note 148 §2), then
income has to scale with the player's pace, and the only pace-dependent quantity accepted text lets income
depend on is learning (buildings and memory). A first step is to compute, on the grade 4 course and
FSRS-6, the coins each pace earns by its mastery day under the amplifier income, to see how far apart the
paces are. That is a calculation we can do here; the existence question in Q may need the outside
researchers.

## 4. How far apart the paces are (grade 4, FSRS-6)

**Set-up.** The planner's own model (`planner.ts`: FSRS-6, frontier, sampled outcomes, practice at the end of
the day) on grade 4's 285 skills, with the standard minutes (`STUB_LESSON_MIN + STUB_MIN_PER_UNIT·units`,
`STUB_REVIEW_MIN + …`, since grade 4's DAG gives none). Each day the player does that day's due reviews in plan
order while its minutes last, then, only if every due review fitted, frontier lessons while they last. Mastery
day: every unit learned and mastered. Coin income per day is the amplifier sum X = Σ over learned skills of
ln(1 + S)·min(1, R/0.9) at the start of the day (one level everywhere, F = 1, so it is the income's shape
before any purchase). Five seeds per pace.

| minutes a day | mastery day | Σ X to mastery (coin-days) | X at mastery |
|---|---|---|---|
| 15 | 549 | 4.08·10⁵ | 1509 |
| 30 | 244 | 1.66·10⁵ | 1352 |
| 60 | 115 | 7.24·10⁴ | 1205 |
| 120 | 73 | 4.86·10⁴ | 1119 |
| 180 | 59 | 3.97·10⁴ | 1075 |

**Result.** Between 15 minutes and three hours the mastery day differs 9.3-fold and the coins earned by it
10.3-fold. Income tied to memory does not narrow the gap: it widens it slightly, since a slow player's skills
reach longer intervals while it waits for its next lesson, and the final rate X is about the same for every
pace (1075 to 1509). Levels bought earlier compound the slow player's lead further.

**Consequence for Q.** Let C_v be what pace v earns by its mastery day under prices that depend only on
(U, ℓ), and Π the sum of all prices.
- If Π ≈ C_fast, (i) holds for the fast player. A slow player missing one of P puzzles earns at least
  (1 − 1/P)·C_slow ≈ 9·C_fast ≫ Π by its mastery, so only the gates hold it, and they hold it equally with
  or without the puzzle: (ii) fails for it.
- If Π ≈ C_slow, a fast player has a tenth of Π at its mastery and earns about 1075·F_max a day after it,
  so it finishes hundreds of days after a 59-day course: (i) fails for it.
- No intermediate Π serves both, and gates only delay purchases, never add coins, so they cannot repair (ii).

So Q has no solution while coin income is a function of calendar time and the town's memory state and prices
depend only on (U, ℓ). Satisfying (i) and (ii) at every pace needs the coins earned by mastery to be about
the same at every pace, which needs one of: income whose total over the course does not grow with the
course's length in days (for example a rate that scales with the player's own learning pace), prices that
grow with the player's elapsed time, or (i) and (ii) holding only for the fastest pace served. Which of these
the game takes is a choice among the accepted paragraphs ("Two currencies, two jobs", A8 "What coins buy",
"Play time doesn't matter").

## 5. A rate that follows learning pace

The project lead chose the first way out of §4 (2026-12-07): coin income stays a real-time rate, scaled by
how fast the player is learning. A first candidate scales X by φ(t) = n(t)/t, the skills learned per day
played so far. On §4's set-up, Σ X·φ to the mastery day is 2.32·10⁵, 2.29·10⁵, 2.32·10⁵, 2.88·10⁵ and
3.15·10⁵ coin-days at 15, 30, 60, 120 and 180 minutes a day: a 1.4-fold spread in place of 10.3-fold. The
remaining spread comes from fast players' early days, when n/t is high. Re-running the planner's own
forecast of the mastery day weekly, at the minutes a day observed so far, does worse (ε ≈ 0.65), and a rate
built only from recall relative to 0.9 widens the gap again (ε ≈ 1.4), because the memory-state factor had
been offsetting the burst. An oracle rate K/T_B is exact. Since leave-one-out needs roughly ε < 1/P, no
estimator here is good enough, and the question of the least ε, with the prices on top of it, is ask 126.

## 5a. Stopgap values this note settles

`COIN_BASE_PRODUCTION` = 240 (`game/constants.inputs.json`, provisional) is the coin unit c of §7: one
building's share of a lesson's payment before upgrades and puzzles. Every price scales with it, so it sets
only the display scale; the schedule this note derives fixes it with the prices. (The knowledge measure and
its cell count `CELLS` went with the knowledge gates: upgrades are gated on skills learned, §7.)

## 6. Ask 126's answer, checked against design.md

The answer ([archive](archive/126-coin-prices-resolution.md), its check script runs clean) has three parts.

**Income (its §2): sound, and usable.** Each lesson starts a payment of fixed total q = K/N, paid as a rate
over less than a day, sped up (not enlarged) by upgrades, puzzles and a memory factor m ∈ [μ, 1]; a small
integrable background keeps income positive. Since a lesson precedes mastery by at least a day, every
player has earned between K and (1 + η)K at its mastery, for every history: the least ε is 0, with no
forecast. The idea that settles §4–§5 is that income tied to *lessons* rather than to days is pace-free.

**The price counter (its §3): a real conflict in design.md.** A8 "What coins buy" counts upgrades bought;
"Waiting is never the best strategy" says every purchase raises every later price by the same factor.
A monument is a purchase that leaves U unchanged, so the two cannot both hold once an upgrade follows a
monument; and ordering every upgrade before every monument makes the last puzzle unable to delay
completion. The fix is to count every purchase, monuments included (J).

**Prices (its §4–§5): meet the ask but not design.md.** Every price exceeds everything earned before
mastery, so nothing is bought during learning; after mastery a scripted income pays exactly the next price.
This contradicts "Two currencies, two jobs" (coins are "things to do between study sessions", and upgrades
gated on learning presuppose buying during it) and makes upgrades' and puzzles' effect on income nil
during the course. The ask did not state that purchases happen during learning; that was its omission.
The answer's §7.4 shows that with purchases spread through learning, guarantees on *every* history are
impossible (an unlucky run of failed reviews delays mastery without bound), so such guarantees have to
hold for a player who keeps up its reviews, or in expectation.

**What follows.** Keep the lesson-tied income; count every purchase in the price exponent; and price
purchases during learning on it. With income per lesson, a player who keeps up earns the same coins after
its n-th lesson at every pace, purchases included, since what it can buy depends only on coins: so the
whole purchase sequence, as a function of lessons learned, is pace-free, and prices can be calculated
on that sequence with no reference player and no simulation of days.

## 7. Prices on lesson-tied income

**Income in lesson time.** Take ask 126's payments with the town's production as each payment's size: the
n-th lesson starts a payment of m·F·Σ_{i≤n} A_i·c coins (c a coin unit, A_i building i's upgrade factor, F
the puzzle factor), paid evenly over the skill's first interval, one day (FSRS-6: S₀ is due the next day).
For a player who keeps up its reviews m = 1, so its coins after its n-th lesson, and with "buy when
affordable" its whole purchase sequence, are functions of n alone: the same at every pace. Time inside the
course is lessons, so prices are calculated on a deterministic sequence of N ticks, with no simulated player.

**After mastery.** A slow tail, set by the leave-one-out wall (§9, §11).

**What the tick model fixes.** Given F_max, the bonuses B̄_p, the wall fraction ω and the price shape b(ℓ):
- g from the course: the last price over the first is the income's growth over the N ticks, about
  N·F_max² (buildings times upgrades times puzzles), spread over 12N + P purchases.
- The total of all prices equals the full player's coins at tick N (A8, A9 "lands together").
- The post-mastery deficit of a player missing puzzle p, in ticks, is at least ω·N (leave one out).
- Monuments fall at evenly spaced ticks, the last at N. In real time this is even for a player whose
  lessons are even; a fast player's early burst bunches its early monuments (ask 126 §7.4: no rule gives
  every history even waits).

**What is not yet fixed.**
- F_max: no accepted text gives it, and with no puzzles (grade 4 has none posed now) "Upgrades weigh as much
  as puzzles" makes F_max = 1, so upgrades would add nothing. Coins stay off until a course has puzzles.
- ω, the wall: note 148, open.
- b(ℓ): A8 says a building's 11th upgrade can cost more than a new building's first; how much more is free.

## 8. What "Learning always comes first" does to F_max

In lesson time a lesson adds one building, c·F to every later tick's payment (and the tick of its own).
Upgrade ℓ of building i adds (k_ℓ − 1)·A_i·c·F to every later tick; monument p, solved to its best, adds
β_p·c·Σ_i A_i. Read as a comparison of these gains ("nothing coins can buy is worth more to the player than"
a lesson), the paragraph requires, at every point a purchase is open:

- **Upgrades:** (k_ℓ − 1)·A_{ℓ−1} ≤ 1, i.e. A_ℓ ≤ A_{ℓ−1} + 1, so A_12 ≤ 13. The largest F_max it allows is
  13, reached with k_ℓ = (ℓ + 1)/ℓ: each upgrade adds exactly one base building's production, and later ones
  add less in proportion, as A8 "The last few upgrades of a building may add only a little" allows.
- **Monuments:** β_p·n·Ā ≤ F at the tick n it opens, Ā the mean upgrade factor. Late in the course
  (n near N, Ā and F near their maxima) this gives β_p ≲ 1/N, so Σ_p β_p = F_max − 1 ≲ P/N: with P = 10
  puzzles on N = 285 skills, F_max ≲ 1.04, and A8 "Upgrades weigh as much as puzzles" then holds the
  upgrades to the same 4%.

So under this reading the puzzles and upgrades together can move income by a few percent: coins would be
nearly cosmetic.

**The reading: a lesson's value includes what it unlocks.** The project lead (2026-12-08): the rule "is
supposed to stem from lessons being the only way to increase the number of buildings available, making more
upgrades available ... The value is not in the lesson outcome alone; it's also in what that lesson further
unlocks." So the comparison is of values, but a lesson's value is everything it makes possible: its
building, that building's twelve upgrades, the lessons it opens, and their buildings and upgrades in turn.
The income reading above counted only the lesson's own building and so understated it.

**Checking the design against it.**
- Every upgrade belongs to a building and only a lesson makes a building, so no upgrade exists without the
  lessons before it.
- Before mastery every coin arrives through a lesson's payment. A purchase only enlarges the payments of
  lessons not yet done, so its whole value is realised through later lessons.
- Buying takes no study time, so a purchase never displaces a lesson; the player does both. What can
  displace one is playing a puzzle. Here the design of §7 fails: the puzzle factor multiplies the payments of
  later lessons only, so playing a puzzle before an available lesson enlarges that lesson's payment, and in
  coins it pays to delay learning for puzzles. Delaying the lesson costs only calendar time, which coins in
  lesson time do not count.
- **Fix: the puzzle factor applies to every lesson's payment, past and future.** Keep B, the coins paid so
  far before the puzzle factor; income is F·B. When F rises by ΔF, the town is paid ΔF·B more, as a payment
  over the next day like a lesson's. Then when a puzzle is played makes no difference to the coins it
  brings, so playing it instead of an available lesson gains nothing, while the lesson brings its building,
  its upgrades and what it unlocks sooner. The rule then holds for every player without weighing coins
  against calendar time. Upgrades keep acting on later payments only: buying one is instant and never
  displaces a lesson.

So the rule constrains the form of the puzzle factor, not its size: it does not bound F_max (§10).

## 9. Income after mastery cannot be a constant rate

§7 let the town go on at N / T lessons a day after mastery. Then leave-one-out fails for a late puzzle. Let
the full player finish buying within Δ of mastery and a player missing puzzle p earn a share (1 − q_p) of
its income from p's monument on, q_p = β_p / F_max ≤ 1/P. If p's monument is bought at mastery (A9: the last
one "shortly after mastering"), what the full player buys after it is earned at a rate r within Δ, and the
other player earns it at (1 − q_p)·r, so its extra wait is q_p·Δ / (1 − q_p) < Δ: no wall. With a constant
rate the wall needs every monument open by tick N(1 − ω·P), against A9. This is ask 126's §3 obstruction in
lesson time. Its §5 construction resolves it with a bounded amount after mastery within the completion window, then a
much slower tail, whose rate sets the wall. §11 removes the need for the window payment by backdating the puzzle factor.

## 10. F_max from what a player can notice

**What has to hold.** Every puzzle "pays a lasting boost to coin income" and is "always worth coming back to
improve" (Philosophy: puzzles), and every skill adds to income ("Everything pays"). A boost the player cannot
tell apart from no boost does neither. Players of an incremental game judge their income by watching it
arrive, an approximate comparison of two magnitudes, so a boost is noticed when it raises income by at
least the Weber fraction w of approximate magnitude comparison. Bonuses add (A9), so the puzzle whose full
bonus is the smallest relative step is the last one solved, raising F from F_max − β to F_max. With equal
bonuses β = (F_max − 1)/P:

  F_max / (F_max − β) ≥ 1 + w  ⇔  F_max ≥ (1 + w) / (1 + w − w·P),  which needs P < 1 + 1/w.

**Which F_max.** Above that floor a larger F_max makes no puzzle more noticeable, and it shrinks what a new
skill adds: a new building adds c·F against a town producing c·F·Σ A_i, and Σ A_i grows with the upgrades,
whose total A8 ties to F_max. So "Everything pays" is served best by the floor itself:

  **F_max = (1 + w) / (1 + w − w·P).**

**w.** Approximate number acuity in adults: earlier estimates for young adults "cluster below 0.2", a
sample mean of 0.33 (SD 0.15) falling to about 0.20 with practice (DeWind & Brannon 2012, Front. Hum. Neurosci., PMC3329901), and
precision peaking only around age 30 in a sample of over 10,000 (Halberda et al. 2012, PMC3396479). The
rule has to hold for most players, so w = 0.2, the value practised adults reach and below which only the
sharper half falls, is the least that applies; a larger w only tightens what follows.

**Result.** P < 1 + 1/w = 6: a course has at most **5** puzzles whose boosts a player can notice, whatever
F_max. For P = 1, 2, 3, 4, 5: F_max = 1.2, 1.5, 2.0, 3.0, 6.0. The count itself is note 142's; this caps it.
Each upgrade's factor then follows from A8: Π k_ℓ = F_max over a building's twelve.

## 11. What the backdated puzzle factor does to the wall and the window

With F applied to all of B, a player missing puzzle p ends with (F_max − β_p)·B where the full player has
F_max·B: short β_p·B whenever p's monument opened, so §9's late-monument problem goes away. The full player
needs no income after mastery to finish: prices are set to total F_max·B at the end of its lessons, and the
last purchases follow the last puzzle's catch-up payment within a day. The income after mastery only has
to make the missing player's wait finite and long enough: a tail rate y_tail with β_min·B / y_tail equal to
note 148 §6's wall. §9's mastery payment and window are not needed.

## 12. The price ladder: open, ask 165

In lesson time the full player's purchases are deterministic, so prices can be calculated with no simulated
pace. Fixed so far: each upgrade adds the same d = (F_max − 1)/12 to its building (then every open upgrade is
worth the same, and the cheapest is always the best buy: no hidden optimal order); the first upgrade costs
the first lesson's payment. Open: the ladder b(ℓ), g, the gates and the monument prices. A geometric ladder
with the last tier gated at mastery cannot both finish at the last lesson and keep coins binding (ask 165
§3): the last puzzle's backdated payment, about 16 lessons' worth, has to be absorbed by the purchases after
it, and a gated last tier makes coins pile up for a third of the course before it opens. The question is
stated as ask 165.

## 13. Ask 165's answer, checked

The answer ([archive](archive/165-coin-price-ladder-answer.md)) gives, for the first course with P = 5 and
monuments opening at lessons 57, 114, 171, 228, 285, one complete schedule: g = 1.000681, gates
γ = (0, 0, 6, …, 6), an irregular ladder b(ℓ) from 1 to 151.8 and five monument coefficients. Replayed
independently here ([161-check-165-schedule.py](161-check-165-schedule.py)): all 3,425 purchases by lesson
285, a purchase after every lesson, the wallet never above 0.9999 of a lesson's payment, every monument
bought on its opening lesson within the revised rule, largest price 4,780 times the first. It also reports
certificates for N = 50, 285 and 5,000 with P = 1 and 5 using a geometric ladder ρ^ℓ, monuments priced by
the carried wallet plus the opening payment in an offline run, and early gates, and a lower bound of about
98 on the price range.

**What it does not give.** No construction that is shown to work for every course: its schedules come from a
numerical search accepted after exact replay, and its supplementary scripts did not arrive with it. And it
takes each monument's opening lesson o_p as given. In the game a monument opens when every skill its puzzle
uses is learned (A9), so o_p depends on the order the player learns in, while the monument's price may not
depend on the player's state (A8: "Puzzle scores never affect prices", and the wallet carries puzzle
payments). For a fixed coefficient m_p the rule W < g^J·m_p ≤ W + I has to hold at every opening lesson the
course's prerequisite graph allows, with J and W differing between orders.

**Status.** The schedule can be computed by the answer's method once a course has puzzles, their needed
skills, and so the range of opening lessons each monument can have. Grade 4 has none now, so no schedule is
built yet.

**Openings that depend on order.** Purchases, payments and the wallet in lesson time depend on the lesson
count n and on the purchases, not on which skills were learned, so the one order-dependent input is when
each monument opens. A fixed coefficient m_p cannot meet W_n < g^J·m_p ≤ W_n + I_n over a wide range of n,
since I_n grows several-fold across the course. The price can instead be fixed by n at opening: monument p
opening after lesson n costs g^J·μ(n), with μ(n) = (W_n + I_n)/g^{J_n} taken from the lesson-time run of the
full player (the answer's equation (3) as a function of n rather than of p). That depends on how far the
player has got, never on puzzle scores (A8) or on the player's own wallet, and it meets the monument rule at
whatever lesson the monument opens. This is the form the calculator will use; it is checked by replaying
several learning orders once a course has puzzles.
