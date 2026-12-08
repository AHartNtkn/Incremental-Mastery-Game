"""How often is each topic practised after it is learned?

Counts, per topic, explicit tasks on that topic (lesson attempts and reviews)
within 7, 30, 90 and 365 days of its first successful lesson, under a given
scheduler. Usage: python3 archive/sim/practice_counts.py POLICY GRAPH BUDGET DAYS SEEDS
Results: archive/sim/results/practice_counts.txt
"""
import sys, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import mastery_sim as ms

POL, GRAPH, B, DAYS, SEEDS = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
WINDOWS = (7, 30, 90, 365)

def one(seed):
    log = []
    orig = ms.apply_day
    def rec(st, acts, rng, L=ms.DEFAULT, obs=None):
        if sys._getframe(1).f_code.co_name == 'run' and rng is not None:  # the true learner's day
            before = st.learned.copy()
            out = orig(st, acts, rng, L, obs)
            for k, i in acts:
                log.append((st.t - 1, k, i, bool(st.learned[i] and not before[i])))
            return out
        return orig(st, acts, rng, L, obs)
    ms.apply_day = rec
    ms.run(POL, DAYS, seed)
    ms.apply_day = orig
    learned_day = {i: d for d, k, i, new in log if new}
    rows = []
    for i, d0 in learned_day.items():
        if DAYS - d0 < 7: continue
        rev = [d for d, k, j, _ in log if j == i and k == 'review' and d > d0]
        les = sum(1 for d, k, j, _ in log if j == i and k == 'lesson')
        rows.append((d0, les, [sum(1 for d in rev if d - d0 <= w) if DAYS - d0 >= w else None for w in WINDOWS]))
    return rows

ms.B = B; ms._init(GRAPH, B)
rows = [r for s in range(SEEDS) for r in one(s)]
print(f"policy={POL} graph={GRAPH} budget={B} days={DAYS} learners={SEEDS} topics_counted={len(rows)}")
print(f"lesson attempts per topic: mean {np.mean([r[1] for r in rows]):.2f}, max {max(r[1] for r in rows)}")
for wi, w in enumerate(WINDOWS):
    xs = [r[2][wi] for r in rows if r[2][wi] is not None]
    if xs:
        print(f"reviews within {w:3d} days of learning: mean {np.mean(xs):.2f}, median {np.median(xs):.0f}, max {max(xs)}  (n={len(xs)})")
