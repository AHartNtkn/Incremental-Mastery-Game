# 165. Upgrade and monument prices for an income paid per lesson

**Status:** ask (Claude, 2026-12-08). Self-contained: everything the question needs is stated below. Governs: the coin schedule (`game/src/core/coin-schedule.ts`): the price ladder b(ℓ), the inflation factor g, the gates and the monument prices (note 161 §12).

## 1. The economy, in lesson time

A course has N skills (N = 285 in the first course), learned one per lesson, lessons numbered n = 1..N. Time is counted in lessons: everything below is deterministic in n, and nothing depends on how many days the lessons take.

- **Buildings.** Lesson n adds building n. Each building has L = 12 upgrades, bought one at a time. Building i with ℓ upgrades has factor A_i = 1 + ℓ·d, d = (F_max − 1)/L: every upgrade adds the same amount d to its building.
- **Puzzles.** There are P puzzles (1 ≤ P ≤ 5), each with a monument. Monument p opens at a given lesson o_p (o_1 ≤ … ≤ o_P = N, given by the course). Buying it lets the player solve its puzzle; assume the player solves it at once to its full bonus β = (F_max − 1)/P. The puzzle factor is F = 1 + β·(puzzles solved). F_max = (1 + w)/(1 + w − w·P), w = 0.2 (so F_max = 1.2, 1.5, 2, 3, 6 for P = 1..5).
- **Income.** Lesson n pays c·Σ_{i≤n} A_i base coins (c > 0 the unit), counting building n. B(n) is the base coins paid through lesson n. The player's coins are F·B: whenever F rises by β, the player is paid β·B at once (the puzzle factor applies to every base coin, past and future). After lesson N no income arrives except a slow tail, which can be ignored here.
- **Prices.** The J-th purchase overall (J = 0, 1, …, counting upgrades and monuments alike) costs g^J·b(ℓ) for an upgrade whose building already has ℓ upgrades (ℓ = 0..11), and g^J·m_p for monument p. g > 1 and b(0..11), m_1..m_P > 0 are to be found.
- **Gates.** An upgrade whose building already has ℓ upgrades can be bought only once at least γ(ℓ) lessons are done; γ: {0..11} → {0..N} nondecreasing, to be found. At least one gate must bind somewhere (some upgrade is closed at some point when it would otherwise be affordable): this is required, not optional.
- **The player.** After each lesson's payment (and any puzzle payment), the player repeatedly buys an open monument it can afford; if an open, unbought monument is unaffordable it buys nothing else and saves for it; otherwise it buys the cheapest open upgrade it can afford, until it can afford none.

## 2. The rules

- **(a) Lands together.** The player has bought all L·N upgrades and all P monuments by the end of lesson N, with less than one lesson's payment left over.
- **(b) Coins bind.** Before lesson N, the coins the player holds after its buying never exceed what one lesson pays then, except while it saves for an open monument. (Otherwise a player with less income buys just as fast, and missing a puzzle would cost nothing until the end.)
- **(c) Something every lesson.** Every lesson is followed by at least one purchase.
- **(d) Monuments.** A monument costs more than any upgrade open when it opens, and more than one lesson's payment then (so it is saved for). Each is bought within a few lessons of its opening.
- **(e) Inflation.** g > 1: every purchase makes every later price larger by the same factor.
- **(f) The ladder.** b is increasing in ℓ: a building's later upgrades cost more than its first ones at the same J; late in the course a new building's first upgrades may cost less than an old building's last.
- **(g) Readable numbers.** Among rules meeting (a)–(f), prefer the one whose largest price over first price is smallest.

## 3. What is already known

Simulations of §1 with N = 285, P = 5, monuments evenly spaced (o_p = p·N/P), b(ℓ) = b(0)·ρ^ℓ geometric and gates γ = 0 except γ(11) = N:
- g solved for (a) gives g = 1.0018, 1.0011, 1.00003 for ρ = 1.2, 1.5, 2.0, but the player then holds 55 to 89 lessons' payments in the last third: (b) fails, because the last tier waits on its gate while coins pile up.
- For ρ ≥ 2.05, no g ≥ 1 meets (a).
- The last monument's payment β·B(N) is about 16 lessons' payments; under (a) the purchases after it have to absorb it.

So a geometric ladder with one final gate cannot meet (a) and (b) together. Whether some b(0..11), γ, g and m_p can is open.

## 4. The questions

1. Find b(0..11), γ(0..11), g and m_1..m_P, as functions of N, P, L, w and o_1..o_P, meeting (a)–(f), and among those the one (g) prefers; or prove that none exists and say which rule must be weakened, and by the least amount, for one to exist.
2. Give the construction as a procedure we can compute for any N from about 50 to 5,000 and any P from 1 to 5.
3. Name any parameter the answer leaves free, and what moving it trades off.

**What the answer changes.** It replaces the coin schedule, which no course has yet; coins stay hidden in the game until it exists.
