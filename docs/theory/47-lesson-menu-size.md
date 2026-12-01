# 47. How many lessons to offer the player

> **Superseded 2026-12-01** by decision "No cap on the lessons a player
> takes": the game offers every ready lesson at all times, so there is no
> menu size to choose. This note sized a menu that existed only because the
> day's planned lesson count was treated as a limit on the player, and it
> was written an hour after Anthony asked "why would we want to limit the
> number of things the player sees?" (2026-11-25 18:55). Kept for the
> record; it governs nothing.

Claude's research, 2026-11-25. Raised by the
[question-quality review](../reviews/research-question-quality.md#inconsistent-application-found)
(application issue 1). The game applied note 41 §5 by offering "the best
lesson scores, one per lesson left". On a day with one lesson the player
is offered one building, so the decision that the player chooses what to
build has no effect. This note derives the size of the offer from existing
decisions and results. It needs no new research ask.

## 1. Why note 41 returned a menu of one

Note 41 Q3 asked for the ready set that maximizes the learning objective
against a player who picks adversarially or uniformly. Its objective has
no term for the player's choice. So the answer is exact and degenerate:
any nonempty set of maximizers loses nothing, and every extra option can
only lower the worst or mean score (41 §5, "Optimal menus and their
loss"). The ask never stated the decision that the player picks (pattern 3
of the review). The menu size is therefore not settled by 41. It is set by
the constraint the ask left out.

## 2. The constraint, from decisions and Anthony's words

- **The player chooses what to build.** Decision 2026-11-24 ("Prototype
  scope"): "the planner decides how many lessons today and which frontier
  topics are ready; the player chooses among them." Anthony, 2026-11-24:
  "the player has to have some control. Them picking what to build when
  there are multiple options is natural."
- **Money matters only if the player cannot buy everything offered.**
  Anthony, 2026-11-23: "in order for the number to be meaningful, the
  player does need to be able to make choices … if they have multiple
  skills available for purchase, they may not be able to purchase all of
  them." The economy research encodes this as non-abundance: money on
  arrival must not cover the offered lessons *and one more* (note 11 §1.4;
  note 14). The adopted design (storehouse just under two prices, plus
  resources freed when a construction finishes; decision 2026-11-24) is
  built so that a player can afford the day's lessons and not one more.

If the offer has exactly as many buildings as lessons today, there is no
"one more" to be unable to afford. Abundance is then impossible by
construction, and the economy's only remaining role is to block. Both
requirements therefore need **at least ℓ + 1 options when ℓ lessons are
planned**, whenever the frontier has that many feasible lessons.

## 3. The rule

Let ℓ be today's planned lesson count (note 41 §6) and F the feasible
frontier lessons (on the frontier, fitting the remaining budget). Let
q_v be the lesson score of 41 §5, equation (10).

1. **Size.** Offer m = min(ℓ + 1, |F|) lessons. If |F| ≤ ℓ, offer all of
   F.
2. **Which lessons, one lesson today (ℓ = 1).** Offer the two highest
   q_v. By 41 §5 ("For a required minimum of k distinct choices … the top
   k attain the best minimum q_(k) and the best mean"), this is optimal
   for both the adversarial and the uniform player.
3. **Which lessons, ℓ ≥ 2.** The player commits ℓ of the m offered. Use 41
   §5 "Several slots committed together": choose the (ℓ + 1)-set whose
   worst ℓ-subset score q(J, S) is largest. Use the worst case, not the
   uniform player: no learner model may be fitted (decision 2026-11-25),
   so the offer must hold whatever the player picks. When lesson values
   add, the top ℓ + 1 single scores give this set.
4. **No larger menu.** The requirement is met at ℓ + 1, and by 41 §5 every
   further option weakly lowers the guaranteed score. So ℓ + 1 is both the
   least menu that meets the requirement and the best one under it.
5. **Report the price.** Each day records the loss certificate of 41 §5,
   max_w u_w − min_{v∈M} l_v: the most the player's choice can cost
   against the scheduler choosing.

## 4. Evidence and limits

- `sim/frontier_choice.py` found no measurable learning cost when a
  random or least-ready player picked among the lessons rated ready
  (decision 2026-11-24). That is consistent with the rule, but it is not
  its derivation: it used the old 0.45 cutoff and simulated players.
- If the (ℓ + 1)-th lesson scores below the best other use of its slot
  (q_v < q_0), the rule still offers it, because the choice requirement is
  a constraint. The loss certificate in step 5 makes that price visible.
  If certificates show it is large, that is a finding for the economy
  research (the requirement versus the learning loss), not a reason to
  shrink the menu silently.
- Picks committed one at a time with feedback in between use 41 §5's
  sequential form. The game commits one pick at a time, so step 3 applies
  at each pick with the remaining ℓ.

## 5. Carried into

- `decisions.md`, 2026-11-25, "The lesson offer is one more than the
  lessons planned".
- `game/src/core/game.ts` (`lessonChoices` offers ℓ + 1 by the top scores,
  which is exact for ℓ = 1). The exact joint selection for ℓ ≥ 2 is not
  yet built (decision 2026-11-25, "The lesson offer is one more than the
  lessons planned").
