"""Does letting the player choose the next topic cost learning?

Replaces the shared lesson rule's choice (most-ready frontier topic) with a
player's choice among the topics the rule rates ready (readiness >= 0.45):
'planner' = original rule, 'random' = uniform pick, 'worst' = least-ready pick.
Usage: python3 archive/sim/frontier_choice.py MODE POLICY GRAPH BUDGET [LEARNER]
Results: archive/sim/results/frontier_choice.txt
"""
import sys, math, random, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import mastery_sim as ms
MODE = sys.argv[1]; POL = sys.argv[2]; GRAPH = sys.argv[3]; B = float(sys.argv[4])
orig_ready = ms.readiness
def add_lessons(st, r, budget, acts, min_ready=0.45):
    reviewed = {i for k, i in acts if k == 'review'}
    tried = set(); rnd = random.Random(st.t * 7919 + len(acts))
    while True:
        fr = [i for i in st.frontier() if i not in tried]
        if not fr: break
        ok = [j for j in fr if ms.readiness(st, j, r) >= min_ready]
        if MODE == 'planner' or not ok:
            i = max(fr, key=lambda j: ms.readiness(st, j, r))
        elif MODE == 'random':
            i = rnd.choice(ok)
        elif MODE == 'worst':
            i = min(ok, key=lambda j: ms.readiness(st, j, r))
        tried.add(i)
        if ms.readiness(st, i, r) < min_ready:
            weak = min(ms.PREREQ[i], key=lambda p: st.topic_P()[p])
            if weak not in reviewed and ms.review_cost(weak) <= budget:
                acts.append(('review', weak)); reviewed.add(weak); budget -= ms.review_cost(weak)
            continue
        if ms.lesson_cost(i) <= budget:
            acts.append(('lesson', i)); budget -= ms.lesson_cost(i)
    return budget
ms.add_lessons = add_lessons
def init(): ms.B = B; ms._init(GRAPH, B); ms.add_lessons = add_lessons
if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool(4, initializer=init) as p:
        rs = p.starmap(ms.run, [(POL, 180, s, sys.argv[5] if len(sys.argv)>5 else 'default') for s in range(12)])
    a = [r['avg'] for r in rs]; l = [r['learned'] for r in rs]
    print(MODE, POL, GRAPH, f"avg {np.mean(a):.2f}±{np.std(a)/math.sqrt(12):.2f} learned {np.mean(l):.1f} ret {np.mean([r['ret'] for r in rs]):.3f}", flush=True)
