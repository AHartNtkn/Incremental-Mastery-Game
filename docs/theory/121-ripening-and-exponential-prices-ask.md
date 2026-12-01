# 121. Ripening and exponential topic prices: chaining lessons, the credit cap

**Status:** ask (Claude, 2026-12-01). §§2–4 are derived here, and §5 is the
residue for the researchers. Governs: design Part D item 2 (a)–(b), the
ripening window set against note 118's answer, and the per-epoch credit cap
that answer requires.

**Governing text.**
- Design A3: study-funded, "ripens over about a day", "built up and
  harvested".
- Design A4: R1, "always be able to afford ... at least one new skill when
  they become available"; "as many lessons as they want"; prices
  exponential in what has been bought; the freed share.
- Design A12 M7–M8, and Part R "Topic prices".
- The answer to note 118 ([archive](archive/118-exponential-prices-on-the-study-clock-answer.md)).
- Notes 12–14, from the archive: Theorem 2, and the same-session refund.

## 1. Setting

- **Prices.** P_i = P₁ q^(i−1) in purchases.
- **Income.** Income per credited minute is s q^n h, with h ∈ [m, M] and n
  the purchases so far.
- **Ripening.** A task credited at time t delivers its credit uniformly over
  [t, t + w], and only delivered credit can be spent (A3, w ≈ 1 day).
- **The freed share.** A lesson pays f P_i at once to the player who
  attempts its topic, as in A4 and the game's `freedShare`. A refund is at
  most what was paid, so f ≤ 1.
- **Reading R1.** It is read at the eligibility event, which is the moment
  the lesson that makes the next topic ready is passed. That is also the
  moment the lesson is credited.
- **The floor player.** The floor player passes every task and credits
  nothing in an epoch but its funding lesson. The fast player with a long
  daily budget approaches it.

## 2. With ripening, R1 at eligibility and single-slot R2 cannot both hold

The answer proves both under credit that can be spent when it is credited.
Let w > 0, and let B and U be the ripe and unripe balances just after
purchase n.

Single-slot R2 has to count U, because waiting turns U into a pile:

    B + U < P_{n+1}.

The floor player then passes the funding lesson and makes topic n+1
eligible. At that instant the lesson's own credit has delivered nothing.
The spendable balance is therefore at most

    B + (the part of U delivered during the epoch) + f P_n.

That is less than P_{n+1} + f P_n − U_left, which can fall short of
P_{n+1}. For a player chaining lessons, the epoch is far shorter than w, so
U_left ≈ U. R1 then needs f P_n ≥ P_{n+1} − B, and with B close to 0 that
means f ≥ q > 1. A refund cannot exceed the price. ∎

The game's code has the same structure. So the answer's guarantee does not
transfer while ripening stays at about a day.

## 3. Under any form of R2, chaining is bounded by log_q of the income spread

Drop single-slot R2 and keep only Anthony's form: "no longer all
affordable". Take a floor player who starts a chain of k lessons inside one
window.

- Every credit it ever received came from funding lessons, each worth at
  most ρ P_{i+1} by the answer's §4 bound.
- Ripe money at the chain's start is therefore at most about
  (ρ − 1) · q/(q − 1) · P_{n+1}.
- Credit from the chain itself cannot ripen in time.
- The chain costs P_{n+1}(1 + q + … + q^(k−1)).

So

    q^(k−1) ≲ ρ + f/(q − 1),  that is,  k ≲ 1 + log_q ρ.

This holds whatever R2 is. With the answer's q ≥ ρ, the floor player
chains at most about two lessons per ripening window. Over a day-long
window that is about two lessons a day, which is the lesson cap Anthony
rejected on 12-01 at 18:41 ("as many lessons as they want per day").

A smaller q lengthens the chain. It also weakens R2, because a pile buys
about log_q of itself.

## 4. The per-epoch credit cap checked against design.md

The answer needs credited study in each epoch to be bounded (its §1), and
suggests a cap: one funding lesson's worth of reviews, then the funding
lesson. Under that cap, reviews done past it earn nothing.

- **Against A3.** "Study sets how long the town works". Every review is
  study, and some reviews would earn nothing.
- **Against A12 M5.** Doing well should visibly pay, and an uncredited
  review pays nothing.
- **Against his 12-01 20:47 stance on caps.** "why would there be a cap?
  ... The exponential curve should be what discourages idle behavior".
- **What it buys.** The cap is needed only for *single-slot* R2: that no
  pile ever holds the next price after a purchase. That is stronger than
  his words, "no longer all affordable". His form holds without any cap,
  through q alone: to buy all of k ready topics a pile needs about
  P_{n+1} q^(k−1) · q/(q − 1).

**Derived:** drop the credit cap and keep R2 in his form. The answer's
calibration of s, which gives R1's lower bound P_i ≤ c_i, does not depend
on the cap. Only the upper bound c_i ≤ ρ P_i does, and that bound served
single-slot R2 alone. q then remains to be chosen against §3's chain bound
and R2's pile size (§5).

## 5. The ask (for the researchers)

**Class.**
- Prices P_i = P₁ q^(i−1).
- Income s q^n h per credited minute, h ∈ [m, M], with no credit cap.
- Ripening over a window w ≥ 0.
- An immediate freed share f P_i, with f ∈ [0, 1], paid when topic i's
  lesson is attempted.
- Players pass every task, with daily budgets of 15 minutes or more. Each
  lesson takes at least ℓ_min of real time.

**Question.** Find the set of (q, w, f, s) for which these hold:

- **(i) R1.** R1 holds at every eligibility event, including within a chain
  of lessons taken back to back.
- **(ii) R2.** For every k ≥ 2, buying all k ready topics at once needs
  credited study of at least D(k) minutes beyond the lesson floor. Give
  D(k) as a function of q, M/m and the DAG's lesson times.

Is the w = 0 boundary the only way to meet (i) for unbounded chains? If w > 0
is allowed, what is the least w-dependent bound on chain length, and is
k ≤ 1 + log_q(ρ) tight?

If (i) needs w = 0, give the w = 0 design with the largest D(k) for every
k.

**What each answer changes.**
- **(i) needs w = 0.** A3's day-long ripening conflicts with A4's R1 under
  exponential prices, as a Part C contradiction between two of his
  mechanisms. Any repair that keeps a harvest delay, such as a delay on
  reviews only with lessons immediate, has to be checked against his 12-01
  20:24 "inspiration currency doesn't come from lessons". The coordinator
  takes that to Anthony as the one goal-level choice, with this frontier
  attached.
- **A w > 0 meets (i)** under some (q, f). The code takes that calibration
  as it stands.
- **D(k) is bounded only for some q.** That q goes into the game-constants
  stage.
