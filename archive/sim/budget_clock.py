"""Does the clock the economy runs on decide whether daily time budgets matter?

Companion to a brainstorm note (removed 2026-12-07; see git history)
Runs the 'ma' scheduler of archive/sim/mastery_sim.py at several daily budgets on the
same synthetic graph and learner, and for each topic count n reports:

  days    calendar days to learn n topics           (idle income runs on this)
  work    minutes of tasks done before topic n      (a study-time clock)
  tasks   tasks done before topic n                 (a per-task clock)

plus the same three clocks weighted by the knowledge score each day
(income rate = expected number of topics the learner can do today), which
is what a knowledge-indexed economy would pay on each clock.

Ratios between budgets show which clock makes money per topic independent of
how long a player plays each day.
Run: python3 archive/sim/budget_clock.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import mastery_sim as ms

GRAPH, DAYS, SEEDS = 'synthetic:200', 400, 6
BUDGETS = (15, 30, 60)
CHECK = (25, 50, 100, 150)


def one(budget, seed):
    ms._init(GRAPH, budget)
    rng = np.random.default_rng(seed)
    st = ms.State()
    pol = ms.POLICIES['ma']
    clocks = np.zeros(6)          # days, work, tasks, and score-weighted versions
    at = {}
    for day in range(DAYS):
        acts = pol(st, rng)
        mins = sum(ms.review_cost(i) if k == 'review' else ms.lesson_cost(i) for k, i in acts)
        sc = ms.score(st)
        clocks += [1, mins, len(acts), sc, sc * mins, sc * len(acts)]
        ms.apply_day(st, acts, rng)
        n = int(st.learned.sum())
        for c in CHECK:
            if n >= c and c not in at:
                at[c] = clocks.copy()
        if n >= max(CHECK):
            break
    return at


if __name__ == '__main__':
    res = {b: [one(b, s) for s in range(SEEDS)] for b in BUDGETS}
    names = ['days', 'work min', 'tasks', 'income x days', 'income x work', 'income x tasks']
    print(f"graph={GRAPH} learners={SEEDS} policy=ma; mean value of each clock when topic n is learned")
    for c in CHECK:
        print(f"\n n = {c}")
        means = {b: np.mean([r[c] for r in res[b] if c in r], axis=0) for b in BUDGETS}
        print(f"  {'clock':16s}" + ''.join(f"{b:>9d}m" for b in BUDGETS) + f"   ratio {BUDGETS[0]}m/{BUDGETS[-1]}m")
        for j, nm in enumerate(names):
            row = [means[b][j] for b in BUDGETS]
            print(f"  {nm:16s}" + ''.join(f"{v:10.1f}" for v in row) + f"   {row[0] / row[-1]:6.2f}")
