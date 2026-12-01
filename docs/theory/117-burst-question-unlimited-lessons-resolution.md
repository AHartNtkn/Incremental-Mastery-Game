# 117. Note 11 Q1 when the player may take any number of lessons

**Status:** research (Claude, 2026-12-01); in progress. Governs: the inspiration store's capacity and the freed share (game/src/core/economy.ts); note 11 Q1 under unlimited lessons. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Note 11 Q1 asks for an economy with no blocking (β: a lesson slot the player can't pay for, "artificial waiting") and no abundance (α: arrival money covering the session's ℓₖ offered lessons *and one more*, "so much money that spending is meaningless"; note 11 §1.4). Its answer in the game was note 13's "Two slots" construction: a store capped just under two prices plus a refund e on each purchase (the freed share), adopted by decision 2026-11-24 "Finishing a construction frees resources for the next". That construction assumes a session offers at most L̄ = 2 lessons. On 2026-12-01 two things changed: lessons got short enough that the plan holds up to six a day on grade 4, and Anthony ruled that "the student should be allowed to do as many lessons as they want per day". The capacity was then removed (ae1e3b19) without a replacement answer; this note is the replacement's derivation. (The other question often attached to the store, fair progress for 15-minute and one-hour players, is answered by the study clock, brainstorm 03 and decision 2026-11-24 "Income is a capped harvest funded by study", which is unchanged; brainstorm 03 notes that caps do not address it.)

## 1. The two targets cannot both hold for lessons the player chooses

Let the player choose, at each session, any number xₖ of lessons, and let quotes be bounded below by p > 0 (the game's price is one mean lesson's minutes times the rate, at least the town hall's).

**Proposition 1.** If no chosen lesson is ever blocked, then for every session and every x, the arrival wallet plus the in-session payments received after the first x − 1 purchases covers x quotes. Since x is unbounded and quotes are at least p, the in-session payments per purchase must be at least the next quote, from some purchase on: each lesson pays for the next within the session. Then the player can always afford one lesson more than any finite number it takes, so money constrains no lesson choice: abundance, read as "money constrains nothing the player can do with topics", holds at every session.

*Proof.* Arrival wallet W is finite. Covering x quotes for all x needs W + Σ_{i<x} πᵢ ≥ Σ_{i≤x} qᵢ for all x, with πᵢ the payment after purchase i; as x → ∞ this forces πᵢ ≥ qᵢ₊₁ infinitely often, and with W finite the deficit can never be recovered once an interval of πᵢ < qᵢ₊₁ exceeds W. The second part is the definition of abundance with ℓₖ replaced by any x. ∎

So Q1 under Anthony's rule has two readings, and each needs a different answer:

- **R1, blocking against the day's plan.** β counts only the plan's lessons (the scheduler's offer ℓₖ, the game's `lessonSlots`, posted at day start). Lessons beyond the plan are allowed by the game but may wait for inspiration. Abundance is against the plan.
- **R2, blocking against any lesson the player chooses.** Then by Proposition 1 inspiration constrains no lesson: each lesson must refund at least the next price in the session (a lump payment, note 11 §1.2 item 2), and "money that matters" can only be carried by the second currency, coins.

Which reading holds is a choice between two of Anthony's rules ("players pay for topics" with money that matters, note 11; "as many lessons as they want", 2026-12-01). It is not a research question, and §4 puts it to him.

## 2. R1: the least store that meets Q1 against the posted plan

Under R1 the offer ℓₖ is known when the day starts, before the player arrives, so the capacity may depend on it (a posted rule, note 11 §1.2 𝒟_H's "posted" condition; the price is already posted the same way). Write c for the capacity in prices and e for the freed share, and assume, as note 13 does, that income over the gap refills the store ("every gap refills the cap").

- No abundance at arrival: c < ℓₖ + 1.
- No blocking of the plan: after j purchases the wallet is c − j + j·e, and the (j+1)-th needs it ≥ 1 for j < ℓₖ, so c ≥ ℓₖ − (ℓₖ − 1)·e (for ℓₖ ≥ 1).

So every c in [ℓₖ − (ℓₖ − 1)e, ℓₖ + 1) meets both. Note 13's 2 − e is the intersection of these intervals over ℓ ∈ {1, 2}, the least store that works when ℓ is not known. With ℓ posted no intersection is needed, and the least is

  c(ℓₖ) = ℓₖ − (ℓₖ − 1)·e   (ℓₖ ≥ 1),

which is note 13's 2 − e at ℓ = 2. The least is preferred for the same reason note 13 takes the least: a store that fills sooner sends the player back to collect sooner (Anthony's capped harvest: "the player has to return to harvest"), and under the study-funded harvest a full store loses nothing (ripening pauses).

**What R1 leaves open.** (a) Days with ℓₖ = 0 (review-only): Q1 places no test on them, but the store bounds the next day's arrival, so its value there decides whether the next day's plan clears; (b) the refill assumption: under the study clock the store refills only from study, so a player who studied little yesterday can be blocked by the harvest, not the store; Q1 then needs restating with study-funded income; (c) the size of e, which Q1 leaves free in (0, 1) and note 13 takes vanishing.

## 3. R2: no store limit, and lessons pay as they finish

Under R2, Proposition 1 forces an in-session payment of at least the next price on each lesson. The freed share is the existing in-session payment, so R2 sets it to at least one price, with no store limit, and inspiration stops limiting lessons. The game as of ae1e3b19 is neither: it has no store limit but a freed share of 0.08, so a lesson the player wants is blocked when yesterday's study has not funded it.

## 4. What is next

The choice between R1 and R2 goes to Anthony. Under R1, §2's (a)–(c) are worked out here next, and what that leaves undecided goes to the researchers as a well-defined ask (rules 9, 11). Under R2, §3's payment is implemented directly. Until then the game keeps ae1e3b19's state, recorded as Q1's answer withdrawn with its replacement pending here.
