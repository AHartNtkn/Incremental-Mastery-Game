# Learned memory models (RWKV and friends): where they fit

Note, 2026-11-23, prompted by the project lead: the most accurate SRS predictors are
now neural sequence models (RWKV), so the best engine might be learning-based.

## What the benchmark shows **[Lit]**

The open-spaced-repetition srs-benchmark (Anki revlogs, ~10k users,
~350M reviews excluding same-day ones) ranks RWKV-based models first. From
the repo summary, log loss / RMSE(bins): RWKV-Instant 0.2773 / 0.0250,
RWKV-Curve 0.3193 / 0.0540, GRU 0.3328, FSRS-6 0.3460 / 0.0653. These
numbers come from a summarized page, and the mapping to the names "RWKV" and
"RWKV-P" used on Expertium's blog is unconfirmed. The RWKV inputs include the
user's **entire review history across all cards** plus intervals, grades,
durations, deck/note/sibling IDs and time of day. RWKV-P "sacrifices
smoothness and monotonicity" to predict recall directly. Sources:
<https://expertium.github.io/Benchmark.html>,
<https://github.com/open-spaced-repetition/srs-benchmark>.

## How it fits the formulation

01 splits the engine into **model**, **objective**, **policy**. A learned
predictor replaces the model layer, and that's where the objective answer
is "whatever predicts best on held-out data". So the project lead's point is right for
that layer, and it's attractive for us specifically: a model that reads
the whole cross-item history can learn skill overlap from data instead of
from authored component sets.

It doesn't remove the policy problem.

1. **Prediction is not control.** 05's hardness is about choosing tasks
   *given* a model. A black-box model has none of the structure (monotone,
   smooth, bounded growth; 06's R1–R4) that might make scheduling
   tractable, so scheduling with it means simulation-based planning
   (receding-horizon search or rollouts) or a learned policy (deep RL, e.g.
   Reddy et al. 2017). Both are heuristics without guarantees.
2. **Counterfactuals.** The benchmark scores predictions of reviews that
   the logged scheduler actually chose. A planner asks "what if reviewed on
   a different day, or practised implicitly inside another task?", which is
   off-policy. A model that is non-monotone in elapsed time (as RWKV-P
   allows) can be exploited by a planner: it will schedule into the model's
   errors. Benchmark log-loss doesn't measure this.
3. **Domain and data.** The training data is flashcards: no math
   procedures, no composite tasks, no lessons. We have no data of our own
   until the game runs, so we start cold.

## Proposed architecture **[Conjecture / recommendation]**

- Put the memory model behind one interface: `P(correct | full history,
  task, time)` plus a simulator built on it. The scheduler only sees that.
- **Ship with the structured model** (component sets + FSRS-style
  per-component memory, 01 §2). It has priors, is monotone, and is
  interpretable, which matters during cold start.
- **Log everything** (every answer, timing, task, component tags) from day
  one, in a form a sequence model can train on.
- **Later, fit a sequence model on our own logs**, including the structured
  model's predictions as inputs (a learned residual). Adopt it only if it
  wins on held-out game data **and** passes checks for counterfactual
  sanity: monotone in elapsed time, and implicit practice never predicted
  to beat explicit practice of the same component.
- The **policy** is planning over the simulator, informed by whatever the
  06 ask establishes about which simple rules are safe.

The research asks (02–06) and the learned route answer different layers, so
they don't compete.
