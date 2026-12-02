# 123. Which price multiplier q the goals select

**Status:** ask (Claude, 2026-12-01). It is self-contained, so everything
the question needs is stated below. Governs: design Part D item 2, the
topic price multiplier q.

## 1. The game, as far as this question needs it

A learner studies a fixed course of N topics, about 300 in the first
course. The topics form a directed acyclic graph: a topic becomes **ready**
once every topic it requires has been learned.

To learn a ready topic the player first **buys** it with a currency called
inspiration, then takes its **lesson**. A lesson takes L_i standard minutes
of study; across the first course L_i runs from about 3.3 to about 103.
It is passed or failed. A failed lesson can be retried and is not paid for
again.

After passing, the topic is **reviewed** on a schedule set by a spaced-
repetition memory model. Each review takes r_i standard minutes, from about
2.1 to about 89. There is no limit on how many lessons a day a player may
take, and players study anywhere from 15 minutes to several hours a day.

**Income.**
- Every passed lesson and every review earns inspiration: its standard
  minutes × the current income rate. A failed lesson earns nothing.
- The income rate after n purchases is s · q^n · h. Here h is a reward
  factor between known bounds m and M. It rises as the player's reviews
  succeed, because it grows with the topics' review intervals, and it falls
  when they fail.
- Earned inspiration is not spendable at once. It **ripens** uniformly over
  a window of w = 1 day, and only ripened inspiration can be spent.
- When a lesson is first attempted, a share f ∈ [0, 1] of that topic's
  price is returned at once, the "freed share".

**Prices.** The i-th topic bought costs P_i = P₁ · q^(i−1), with q > 1 the
multiplier this ask is about.

## 2. The goals

These are the designer's, quoted where they are his words:

- **G1.** "At any given time, they should always be able to afford to
  purchase at least one new skill when they become available." This is for
  a player who passes every task.
- **G2.** "If they have multiple skills available for purchase, they may not
  be able to purchase all of them." And: "if they idled long enough to
  harvest enough to pay for all available lessons, the price on all the
  other lessons would jump after the first purchase so they are no longer
  all affordable."
- **G3.** "The student should be allowed to do as many lessons as they want
  per day." Only readiness, money and a failed lesson's wait limit them.
- **G4.** "Idling without buying anything costs a LOT in terms of
  opportunity cost."
- **G5.** The hook is "the rate of number go up". Each purchase should
  visibly raise the rate.
- **G6.** "There should be an obvious reward to actually performing well".
  Doing badly honestly costs.
- **G7.** A player short of money "will essentially not be able to do
  anything except review until enough builds up". The balance of the
  economy should make that rare.
- **G8.** It should not matter much whether a player studies 15 minutes or
  an hour a day.

## 3. What is already proven

All of this is for players who pass every task.

1. **Startup and chains.** Each lesson makes the next topic in its chain
   ready at the moment it is passed. Start with a reserve X = (q + 1 − f)·P₁
   and set

       s ≥ P₁(q − f) / (m · L₋ · min(d₋/w, 1)),

   with L₋ the least credited lesson length and d₋ the least real lesson
   duration. Then every chain of passed lessons, however long and however
   fast, can buy each topic its lessons make ready. Credit that ripens
   during the window counts. Without a reserve, positive ripening fails at
   the first ready event.
2. **No cap is needed** on how many minutes of reviews earn inspiration.
3. **Batch effort.** Let D(k) be the extra study, beyond required lessons,
   needed to buy k ready topics at once. Take equal lesson lengths L,
   m = M, no freed share and no ripening, start with P₁ and use the
   least income for item 1. Then D(k) = L(q + q² + … + q^(k−1)). In general
   D(k)'s lower bound diverges as q → ∞. So no finite q maximises D(k) for
   every k unless something else bounds q.

## 4. My own derivation, as far as it goes

- **In study minutes, a topic's price does not depend on n.** The price of
  the next topic is P₁q^n, and a credited minute earns s·q^n·h. One topic
  therefore costs P₁/(s·h) study minutes whatever n is. So q never makes
  later topics dearer to a steady player. It acts only inside a batch,
  where the j-th topic bought without new study costs q^(j−1) times the
  first.
- **G1 does not bound q.** With item 1's calibration, G1 holds for every
  q > 1.
- **G2 is met by every q > 1.** A pile that covers k ready topics at the
  first price, k·P_{n+1}, cannot buy all k when k ≥ 2, because the
  remaining prices jump. A larger q makes G2 stronger (item 3).
- **G4 and G5 favour a larger q.** Each purchase multiplies income per
  minute by q, so not buying forfeits a factor q.
- **G6 and G7 are independent of q for large q.** After a failed funding
  lesson, review income relative to the next price tends to a constant as
  q grows.
- **G8 is unaffected.** In study minutes per topic, q cancels.

**Conclusion so far.** No goal bounds q above. The limit q → ∞ is a token
economy: about one purchase per funding lesson, with inspiration's size
carrying no further information. That limit may conflict with G5 or G7,
or with the goals' intent that "money matters" while waiting stays rare. I
cannot decide that from the goals as stated. Numerical range is not a
constraint: numbers can be stored as logarithms.

## 5. The question

Take the model of §1, the goals of §2 and the results of §3.

1. Does any goal in §2, made precise, bound q above, or select a finite q?
   If so, give that q as a function of the course's quantities: N, the
   graph of requirements, L_i, r_i, m, M, w and f.
2. If none does, is the q → ∞ limit consistent with every goal in §2? In
   particular, does G7's "rare" waiting, for a player who sometimes fails,
   get worse or better as q grows? Give the rate of such waits as a
   function of q, for a player who fails each lesson independently with
   probability π.
3. If the answer depends on how G2's "may not be able to purchase all" or
   G7's "rare" is measured, give the least set of measurements that
   decides it, and q under each.

**What each answer changes.**
- **A finite q from the goals.** The game uses it, with item 1's
  calibration for s and X.
- **q → ∞ consistent with every goal.** The game prices one purchase per
  funding credit, the token limit, and shows inspiration accordingly.
- **It depends on measurement.** Item 3's measurements become the
  question's next step.
