# Open problem 44: standard task durations from content alone

[Resolution and proofs for Q1–Q4](44-standard-durations-resolution.md)

2026-11-25. Procedure only (decision 2026-11-24): no subject content, no
learner data or experiments. Raised by the audit of research against the
workflow: the harvest credits every passed lesson and every review at its
**standard duration** (decision 2026-11-24, "Income is a capped harvest
funded by study"), and the scheduler budgets time with the same durations,
but the durations are the simulator's placeholders (8 + 0.5|K| minutes for
a lesson, 1.5 + 0.5|K| for a review) with no derivation.

What we're asking for: a rule that sets each task's standard duration from
its stored worked solution and interface, before release, that keeps money
per unit of real study time fair across tasks and players.

## 0. The problem in one paragraph

Money comes only from study: each task adds its standard duration τ, times
the current income rate, to a harvest. τ is fixed per task, not the time
the player took, so speed neither earns nor costs money. The scheduler also
spends a daily minute budget using the same τ. If τ is out of proportion to
how long a task really takes, some tasks pay more per real minute than
others, the player (who picks among ready lessons) can learn to prefer
them, and the scheduler's budget is wrong. Real times differ by player and
cannot be measured into the design. We want τ from content alone, with a
guarantee over a declared class of time models.

## 1. Setting

- **A task** is a lesson on node v (a worked example, then practice items
  until a pass rule; [note 42](42-open-problem-pass-rules.md)) or a review
  (one or more whole items on v).
- **The stored worked solution** of each item gives its steps: their
  number, how many are base steps, decisions (with their number of
  options), call steps, and the units they exercise (K(v)). The interface
  gives, per step, the commits it takes and the text shown (at most two
  sentences at once). These are the only inputs.
- **A time model** is a function T(task, player) ≥ 0. A declared class 𝒯 of
  time models, for example per-commit linear models
  T = Σ_commits (a_kind + b·(options − 1)) + c·(sentences read) with
  coefficients in declared intervals, scaled by a player speed factor
  σ ∈ [σ₋, σ₊].
- **Credit and spending.** A passed lesson and every review credit τ;
  failed lessons credit nothing (decision 2026-11-24). The scheduler spends
  τ against a daily budget B.
- **Fairness goal** (brainstorm 03): money per node learned should not
  depend on daily playtime or on which ready node the player picks; speed
  should not change money.

## 2. What is known

In simulation, crediting standard durations instead of calendar time cut
the money-per-topic gap between 15- and 60-minute players from about 7× to
about 1.5× (`sim/budget_clock.py`, note 11 Q5). The income rate is fixed
separately (note 13; rate grows with log(1 + interval)). Nothing yet ties τ
to the content of a task.

## 3. Questions, most valuable first

**Q1. Durations that minimize the worst pay spread.** For a declared class
𝒯, choose τ (as a function of the content features in §1) to minimize the
worst-case spread of pay per real minute, max over tasks and models of
τ/T divided by min over tasks and models of τ/T, taken over the tasks a
player can choose between (the ready lessons on one day) and, separately,
over all tasks. Give the minimax τ, its value, and whether it is linear in
the features when 𝒯 is linear.

**Q2. Lessons of random length.** A lesson's number of practice items is
random (a sequential pass rule), so its real time is random even for a
fixed time model. Should τ be the expected time under declared response
conventions, a fixed per-node amount, or credit per item taken? For each,
show whether it creates an incentive to fail on purpose or to stall, given
that failed lessons earn nothing and passed ones earn τ.

**Q3. Budget accuracy.** The scheduler spends τ against B. Give the
condition on τ under which the planned day's real time stays within B for
every model in 𝒯 with a declared probability, or the scaling of B that
achieves it, and the cost in lost study when τ overestimates.

**Q4. Player-dependent durations.** Is any rule that lets τ depend on the
player's own record (for example their past commits per step) free of
incentives to play slowly or badly? If none is, say so, so that τ stays
fixed per task.

## 4. What the answer must be

A formula Claude computes per task before release from its stored trace
and interface, with the declared class 𝒯 and the guarantee it gives over
that class stated. No timing data from learners.
