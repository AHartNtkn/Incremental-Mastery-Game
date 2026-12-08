"""Simulator comparing mastery schedulers on a toy 4th-grade skill graph.

Model (docs/theory/01, 04, 06, 09):
- Each topic introduces one component; a topic's task exercises its component
  set K(T) (own component plus encompassed ones).
- Per-component memory: FSRS-6 (fixed difficulty), stability capped at
  S_MAX. Outcomes per component are observed.
- Lessons: a frontier topic (all prerequisite topics mastered: a review on a
  later day passed since the last failed one; lessons are taught, so a lesson
  alone never masters) succeeds with
  probability RHO * prod of recalls of its encompassed components (a strictly
  positive noisy-AND gate). A lesson also exercises those components.
- Daily time budget B (minutes). Rewards: each day, sum over learned topics of
  P_T = prod_{u in K(T)} R_u (probability the learner can do topic T today).

Run: python3 archive/sim/mastery_sim.py  (see --help)
"""
import argparse, math, time
import numpy as np
from scipy.optimize import linprog

# ---------------------------------------------------------------- graph
# name: (prerequisite topics, encompassed topics whose components K includes)
TOPICS = {
    'place_value':      ([], []),
    'rounding':         (['place_value'], ['place_value']),
    'add_multi':        (['place_value'], ['place_value']),
    'sub_multi':        (['add_multi'], ['add_multi']),
    'mult_facts':       ([], []),
    'mult_1digit':      (['mult_facts', 'add_multi'], ['mult_facts', 'add_multi']),
    'mult_2digit':      (['mult_1digit'], ['mult_1digit']),
    'div_facts':        (['mult_facts'], ['mult_facts']),
    'div_remainder':    (['div_facts', 'sub_multi'], ['div_facts', 'sub_multi']),
    'long_division':    (['div_remainder', 'mult_1digit'], ['div_remainder', 'mult_1digit']),
    'factors':          (['mult_facts', 'div_facts'], ['div_facts']),
    'equiv_fractions':  (['factors'], ['factors']),
    'compare_frac':     (['equiv_fractions'], ['equiv_fractions']),
    'add_frac_like':    (['equiv_fractions', 'add_multi'], ['add_multi']),
    'mixed_numbers':    (['add_frac_like', 'div_remainder'], ['add_frac_like', 'div_remainder']),
    'frac_times_whole': (['add_frac_like', 'mult_1digit'], ['add_frac_like', 'mult_facts']),
    'decimals':         (['equiv_fractions', 'place_value'], ['equiv_fractions', 'place_value']),
    'compare_dec':      (['decimals'], ['decimals']),
    'word_problems':    (['mult_2digit', 'long_division'], ['mult_2digit', 'long_division']),
    'area_perimeter':   (['mult_1digit'], ['mult_1digit']),
    'angles':           (['add_multi'], ['add_multi']),
    'unit_conversion':  (['mult_1digit', 'decimals'], ['mult_1digit']),
}


def synthetic_topics(n, seed=0, width=8):
    """Layered random DAG: each topic has 1-2 prerequisites from the previous
    two layers and encompasses one of them (a larger stand-in for a course)."""
    g = np.random.default_rng(seed)
    topics, layers = {}, []
    for i in range(n):
        layer = i // width
        name = f't{i}'
        pool = [m for l in layers[max(0, layer - 2):layer] for m in l]
        pre = list(g.choice(pool, size=min(len(pool), int(g.integers(1, 3))), replace=False)) if pool else []
        enc = [pre[0]] if pre and g.random() < 0.8 else []
        topics[name] = ([str(p) for p in pre], [str(e) for e in enc])
        if layer == len(layers):
            layers.append([])
        layers[layer].append(name)
    return topics


def build(topics):
    global TOPICS, NAMES, IDX, N, PREREQ, K, KARR, OLD
    TOPICS = topics
    NAMES = list(TOPICS)
    IDX = {n: i for i, n in enumerate(NAMES)}
    N = len(NAMES)
    PREREQ = [[IDX[p] for p in TOPICS[n][0]] for n in NAMES]
    K = []  # component sets (components indexed like topics)
    for n in NAMES:
        k = {IDX[n]}
        for e in TOPICS[n][1]:
            k |= K[IDX[e]]
        K.append(frozenset(k))
    KARR = [np.array(sorted(k)) for k in K]
    OLD = [np.array(sorted(K[i] - {i})) for i in range(N)]  # encompassed components


build(TOPICS)

# ---------------------------------------------------------------- memory model
# FSRS-6, the current published version: fsrs 6.3.4's DEFAULT_PARAMETERS w0..w20 (decision 2026-12-06
# "The memory model is FSRS-6"). w20 is the curve's decay; FACT makes R(S, S) = 0.9 exactly.
W = [0.212, 1.2931, 2.3065, 8.2956, 6.4133, 0.8334, 3.0194, 0.001, 1.8722, 0.1666, 0.796,
     1.4835, 0.0614, 0.2629, 1.6483, 0.6014, 1.8729, 0.5425, 0.0912, 0.0658, 0.1542]
DECAY = -0.1542
FACT = 0.9 ** (1 / DECAY) - 1
DIFF = 5.0
S_MAX = 3650.0     # stability cap (docs/theory/09: cap growth)
STABILITY_MIN = 0.001  # FSRS-6's floor: every stability is clamped to at least this (fsrs 6.3.4 STABILITY_MIN)
# a new skill's lesson (note 146): first rating Again (w0), then two same-day reviews at Good
S0 = W[0]
for _ in range(2):
    S0 = S0 * max(1.0, math.exp(W[17] * W[18]) * S0 ** (-W[19]))
RHO = 0.9          # lesson success ceiling
B = 20.0           # minutes per day


def recall(s, age):
    return (1 + FACT * np.maximum(age, 0) / s) ** DECAY


def s_success(s, r):
    return np.minimum(S_MAX, s * (1 + math.exp(W[8]) * (11 - DIFF) * s ** (-W[9])
                                  * (np.exp(W[10] * (1 - r)) - 1)))


def s_lapse(s, r):
    return np.maximum(STABILITY_MIN, np.minimum(s / math.exp(W[17] * W[18]), W[11] * DIFF ** (-W[12]) * ((s + 1) ** W[13] - 1)
                      * np.exp(W[14] * (1 - r))))


def review_cost(i):
    return 1.5 + 0.5 * len(K[i])


def lesson_cost(i):
    return 8.0 + 0.5 * len(K[i])


class State:
    __slots__ = ('learned', 'mastered', 's', 'last', 't')

    def __init__(self):
        self.learned = np.zeros(N, bool)
        # mastered: a later-day review passed since the last failed one (design.md, mastery learning)
        self.mastered = np.zeros(N, bool)
        self.s = np.ones(N)
        self.last = np.zeros(N)
        self.t = 0

    def copy(self):
        c = State.__new__(State)
        c.learned = self.learned.copy(); c.mastered = self.mastered.copy(); c.s = self.s.copy()
        c.last = self.last.copy(); c.t = self.t
        return c

    def R(self, t=None):
        t = self.t if t is None else t
        return np.where(self.learned, recall(self.s, t - self.last), 0.0)

    def topic_P(self, t=None):
        r = self.R(t)
        return np.array([np.prod(r[KARR[i]]) if self.learned[i] else 0.0 for i in range(N)])

    def frontier(self):
        return [i for i in range(N) if not self.learned[i]
                and all(self.mastered[p] for p in below(i))]


def below(i):
    """Every topic under i: its prerequisites, transitively."""
    out, stack = set(), list(PREREQ[i])
    while stack:
        p = stack.pop()
        if p not in out:
            out.add(p); stack.extend(PREREQ[p])
    return out


def score(st):
    return st.topic_P().sum()


class Learner:
    """True learner parameters; the scheduler always assumes DEFAULT."""
    def __init__(self, gain=1.0, s0=1.0, lapse=1.0, rho=RHO, eta=1.0):
        self.gain, self.s0, self.lapse, self.rho, self.eta = gain, s0, lapse, rho, eta


DEFAULT = Learner()
PLAN_L = DEFAULT   # the scheduler's model of the learner (adaptive runs refit it)
LEARNERS = {
    'default': DEFAULT,
    'slow': Learner(gain=0.5, s0=0.5, lapse=0.7, rho=0.75),
    'fast': Learner(gain=1.5, s0=1.5, rho=0.95),
    'weak_implicit': Learner(eta=0.3),
}


def apply_day(st, actions, rng, L=DEFAULT, obs=None):
    """actions: list of ('review', i) or ('lesson', i). Advances one day.

    Without obs, samples outcomes from learner L and returns them. With obs
    (outcomes observed on the real learner), replays them under model L: this
    is how the scheduler's belief state is updated.
    """
    t = st.t
    r = st.R(t + 1)  # practice is placed at the day's end: judged at t + 1, stamped t + 1
    explicit, implicit, lessons = set(), set(), []
    for kind, i in actions:
        if kind == 'review':
            if st.learned[i]:
                explicit.add(i)
            implicit |= set(int(u) for u in OLD[i] if st.learned[u])
        else:
            implicit |= set(int(u) for u in OLD[i])
            lessons.append(i)
    implicit -= explicit
    out = {'lesson': {}, 'comp': {}, 'did': {}}
    # lesson outcomes use recall at the day's end, before today's exercises update it
    for i in lessons:
        if st.learned[i]:
            continue
        if obs is None:
            p = L.rho * (float(np.prod(r[OLD[i]])) if len(OLD[i]) else 1.0)
            ok = rng.random() < p
        else:
            ok = obs['lesson'][i]
        out['lesson'][i] = ok
        if ok:
            st.learned[i] = True; st.s[i] = S0 * L.s0; st.last[i] = t + 1
    for u in explicit | implicit:
        if u in lessons or not st.learned[u] or st.last[u] == t + 1:
            continue
        if obs is None:
            ok = rng.random() < r[u]
            did = u in explicit or rng.random() < L.eta
        else:
            ok, did = obs['comp'][u], True
        out['comp'][u] = ok
        if not did:
            continue
        if ok:
            s_new = s_success(st.s[u], r[u])
            st.s[u] = min(S_MAX, st.s[u] + L.gain * (s_new - st.s[u]))
        else:
            st.s[u] = max(STABILITY_MIN, min(st.s[u], s_lapse(st.s[u], r[u]) * L.lapse))
        st.mastered[u] = ok
        st.last[u] = t + 1
    st.t = t + 1
    return out


# ---------------------------------------------------------------- policies
def readiness(st, i, r):
    return PLAN_L.rho * (float(np.prod(r[OLD[i]])) if len(OLD[i]) else 1.0)


def add_lessons(st, r, budget, acts, min_ready=0.45):
    """Shared lesson rule: best-ready frontier lesson; if not ready, remediate."""
    reviewed = {i for k, i in acts if k == 'review'}
    tried = set()
    while True:
        fr = [i for i in st.frontier() if i not in tried]
        if not fr:
            break
        i = max(fr, key=lambda j: readiness(st, j, r))
        tried.add(i)
        if readiness(st, i, r) < min_ready:
            # remediation: review weakest encompassed prerequisite topic
            weak = min(PREREQ[i], key=lambda p: st.topic_P()[p])
            if weak not in reviewed and review_cost(weak) <= budget:
                acts.append(('review', weak)); reviewed.add(weak); budget -= review_cost(weak)
            continue
        if lesson_cost(i) <= budget:
            acts.append(('lesson', i)); budget -= lesson_cost(i)
    return budget


def ma_reviews(st, r, budget, target=0.9):
    """Math Academy-style: cover due components, preferring compressing tasks."""
    r_tom = st.R(st.t + 1)
    due = {u for u in range(N) if st.learned[u] and r_tom[u] < target}
    acts = []
    while due:
        best, bv = None, 0.0
        for i in range(N):
            if not st.learned[i] or review_cost(i) > budget or ('review', i) in acts:
                continue
            cov = len(due & K[i])
            if cov == 0:
                continue
            v = cov / review_cost(i)
            if v > bv:
                best, bv = i, v
        if best is None:
            break
        acts.append(('review', best)); budget -= review_cost(best); due -= K[best]
    return acts, budget


def policy_ma(st, rng, target=0.9, lessons_first=False, min_ready=0.45):
    r = st.R()
    if lessons_first:
        acts = []
        budget = add_lessons(st, r, B, acts, min_ready)
        more, budget = ma_reviews(st, r, budget, target)
        return acts + more
    acts, budget = ma_reviews(st, r, B, target)
    add_lessons(st, r, budget, acts, min_ready)
    return acts


def lp_review_rates(st, budget):
    """LP of docs/theory/08 (bounded lifetime range), stationary task rates."""
    tasks = [i for i in range(N) if st.learned[i] and review_cost(i) <= budget]
    comps = [u for u in range(N) if st.learned[u]]
    if not tasks or budget <= 0:
        return tasks, np.zeros(len(tasks))
    vu = {u: sum(1 for i in range(N) if st.learned[i] and u in K[i]) for u in comps}
    groups = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512]
    nt = len(tasks)
    zidx = {}
    c = list(np.zeros(nt))
    for u in comps:
        b = st.s[u]
        for h in groups:
            coef = float(recall(b, h - 1) - recall(b, 2 * h - 1)) * vu[u]
            zidx[(u, h)] = len(c); c.append(-coef)
    nz = len(c)
    A, bb = [], []
    row = np.zeros(nz); row[:nt] = [review_cost(i) for i in tasks]; A.append(row); bb.append(budget)
    for (u, h), j in zidx.items():  # z <= h * sum_{a containing u} y_a
        row = np.zeros(nz); row[j] = 1
        for a, i in enumerate(tasks):
            if u in K[i]:
                row[a] = -h
        A.append(row); bb.append(0.0)
    bounds = [(0, 1)] * nz
    res = linprog(c, A_ub=np.array(A), b_ub=np.array(bb), bounds=bounds, method='highs')
    return tasks, (res.x[:nt] if res.success else np.zeros(nt))


def round_rates(tasks, y, rng):
    """Randomized pairwise rounding at constant cost, then the fair coin (08)."""
    y = y.copy(); costs = np.array([review_cost(i) for i in tasks])
    eps = 1e-9
    while True:
        frac = [j for j in range(len(y)) if eps < y[j] < 1 - eps]
        if len(frac) < 2:
            break
        a, b = frac[0], frac[1]
        # move y_a by +d*cb, y_b by -d*ca keeps cost constant
        ca, cb = costs[a], costs[b]
        up = min((1 - y[a]) / cb, y[b] / ca)       # direction 1
        dn = min(y[a] / cb, (1 - y[b]) / ca)        # direction 2
        if rng.random() < dn / (up + dn):
            y[a] += up * cb; y[b] -= up * ca
        else:
            y[a] -= dn * cb; y[b] += dn * ca
        y = np.clip(y, 0, 1)
    integral = [tasks[j] for j in range(len(y)) if y[j] >= 1 - eps]
    frac = [j for j in range(len(y)) if eps < y[j] < 1 - eps]
    if rng.random() < 0.5:
        return integral
    return [tasks[frac[0]]] if frac and rng.random() < y[frac[0]] else []


def policy_lp(st, rng):
    r = st.R()
    fr = st.frontier()
    reserve = min((lesson_cost(i) for i in fr), default=0.0)
    tasks, y = lp_review_rates(st, B - reserve)
    acts = [('review', i) for i in round_rates(tasks, y, rng)] if len(tasks) else []
    spent = sum(review_cost(i) for _, i in acts)
    add_lessons(st, r, B - spent, acts)
    return acts


def evaluate_plan(st, first, base, H, rollouts, seed, terminal='decay'):
    tot = 0.0
    for k in range(rollouts):
        rng = np.random.default_rng(seed * 1000 + k)  # common random numbers
        sim = st.copy()
        v = 0.0
        apply_day(sim, first, rng, PLAN_L)
        for h in range(1, H):
            v += score(sim)
            apply_day(sim, base(sim, rng), rng, PLAN_L)
        # terminal value: knowledge held over the next 30 days if nothing more is done
        if terminal == 'maintained':
            # assume learned topics will be kept up: blend current recall with
            # a maintained-retention value, so slow forgetting models don't
            # undervalue new topics
            P = sim.topic_P()
            v += 3 * sum((0.5 * P.sum() + 0.5 * 0.9 * sim.learned.sum()) * 0.97 ** d
                         for d in range(0, 30, 3))
        else:
            v += 3 * sum(sim.topic_P(sim.t + d).sum() * 0.97 ** d for d in range(0, 30, 3))
        tot += v
    return tot / rollouts


def policy_rollout(st, rng, H=10, rollouts=8, base=None, gate_free=False, terminal='decay'):
    if base == 'lp':
        fr = st.frontier()
        reserve = min((lesson_cost(i) for i in fr), default=0.0)
        tasks, y = lp_review_rates(st, B - reserve)

        def base_fn(sim, rg):
            acts = [('review', i) for i in round_rates(tasks, y, rg)] if len(tasks) else []
            add_lessons(sim, sim.R(), B - sum(review_cost(i) for _, i in acts), acts)
            return acts
    else:
        base_fn = policy_ma
    cands = {}
    cands['ma'] = policy_ma(st, rng)
    cands['ma_lessons_first'] = policy_ma(st, rng, lessons_first=True)
    cands['ma_t80'] = policy_ma(st, rng, target=0.8)
    cands['ma_t95'] = policy_ma(st, rng, target=0.95)
    acts, _ = ma_reviews(st, st.R(), B)
    cands['reviews_only'] = acts
    if gate_free:
        # no absolute readiness gate: let the rollouts decide lesson vs. prep
        cands['ungated'] = policy_ma(st, rng, min_ready=0.0)
        cands['ungated_first'] = policy_ma(st, rng, lessons_first=True, min_ready=0.0)
        cands['gate_0.25'] = policy_ma(st, rng, min_ready=0.25)
    cands['lp'] = policy_lp(st, rng)
    # prep bundle: review all prerequisites of the best frontier topic, then lesson
    fr = st.frontier()
    if fr:
        r = st.R()
        i = max(fr, key=lambda j: readiness(st, j, r))
        bundle = [('review', p) for p in PREREQ[i]]
        if sum(review_cost(p) for p in PREREQ[i]) + lesson_cost(i) <= B:
            cands['prep_bundle'] = bundle + [('lesson', i)]
    seen, best, bv = set(), None, -1e18
    seed = int(rng.integers(1 << 30))
    for name, plan in cands.items():
        key = tuple(sorted(plan))
        if key in seen:
            continue
        seen.add(key)
        v = evaluate_plan(st, plan, base_fn, H, rollouts, seed, terminal)
        if v > bv:
            best, bv = plan, v
    return best


POLICIES = {'ma': policy_ma, 'ma95': lambda st, rng: policy_ma(st, rng, target=0.95),
            'lp': policy_lp, 'rollout': policy_rollout,
            'rollout_lp': lambda st, rng: policy_rollout(st, rng, base='lp'),
            'rollout_h20': lambda st, rng: policy_rollout(st, rng, H=20),
            'rollout_gf': lambda st, rng: policy_rollout(st, rng, gate_free=True),
            'rollout_tm': lambda st, rng: policy_rollout(st, rng, terminal='maintained')}


def _init(graph, budget):
    global B
    B = budget
    if graph.startswith('synthetic'):
        parts = graph.split(':')
        build(synthetic_topics(int(parts[1]), seed=int(parts[2]) if len(parts) > 2 else 0))


GRID = [Learner(gain=g, s0=g, rho=r) for g in (0.5, 0.7, 1.0, 1.4) for r in (0.75, 0.9, 0.95)]


def loglik(history, L):
    """Log-likelihood of observed outcomes under learner model L (replay)."""
    st, ll = State(), 0.0
    for acts, obs in history:
        r = st.R()
        for i, ok in obs['lesson'].items():
            p = L.rho * (float(np.prod(r[OLD[i]])) if len(OLD[i]) else 1.0)
            p = min(max(p, 1e-6), 1 - 1e-6); ll += math.log(p if ok else 1 - p)
        for u, ok in obs['comp'].items():
            p = min(max(r[u], 1e-6), 1 - 1e-6); ll += math.log(p if ok else 1 - p)
        apply_day(st, acts, None, L, obs)
    return ll


def run(policy, days, seed, learner='default'):
    global PLAN_L
    adapt = policy.endswith('+adapt')
    pol = POLICIES[policy.replace('+adapt', '')]
    PLAN_L = DEFAULT
    rng = np.random.default_rng(seed)
    truth, belief = State(), State()
    L = LEARNERS[learner]
    scores, history = [], []
    t0 = time.time()
    for day in range(days):
        scores.append(score(truth))
        acts = pol(belief, rng)
        obs = apply_day(truth, acts, rng, L)
        apply_day(belief, acts, None, PLAN_L, obs)
        history.append((acts, obs))
        if adapt and day % 14 == 13:
            PLAN_L = max(GRID, key=lambda M: loglik(history, M))
            belief = State()
            for a_, o_ in history:
                apply_day(belief, a_, None, PLAN_L, o_)
    return dict(avg=float(np.mean(scores)), learned=int(truth.learned.sum()),
                final=float(score(truth)), sec=time.time() - t0,
                ret=float(score(truth) / max(1, truth.learned.sum())),
                fit=(PLAN_L.gain, PLAN_L.rho))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--days', type=int, default=120)
    ap.add_argument('--seeds', type=int, default=10)
    ap.add_argument('--policies', default='ma,lp,rollout')
    ap.add_argument('--graph', default='toy', help="'toy' or 'synthetic:<n>[:<graph seed>]'")
    ap.add_argument('--budget', type=float, default=20.0)
    ap.add_argument('--jobs', type=int, default=4)
    ap.add_argument('--learner', default='default', help=','.join(LEARNERS))
    a = ap.parse_args()
    B = a.budget
    _init(a.graph, B)
    print(f"graph={a.graph} topics={N} budget={B} min/day days={a.days} learners={a.seeds} learner_type={a.learner}")
    from multiprocessing import Pool
    for p in a.policies.split(','):
        with Pool(a.jobs, initializer=_init, initargs=(a.graph, B)) as pool:
            rs = pool.starmap(run, [(p, a.days, s, a.learner) for s in range(a.seeds)])
        f = lambda k: (np.mean([r[k] for r in rs]), np.std([r[k] for r in rs]) / math.sqrt(len(rs)))
        print(f"{p:8s} avg_daily_score {f('avg')[0]:.2f}±{f('avg')[1]:.2f}  "
              f"learned {f('learned')[0]:.1f}±{f('learned')[1]:.1f}  "
              f"final_score {f('final')[0]:.2f}±{f('final')[1]:.2f}  "
              f"final_retention {f('ret')[0]:.3f}  sec/run {f('sec')[0]:.1f}", flush=True)
        if p.endswith('+adapt'):
            print('   fitted (gain, rho):', [r['fit'] for r in rs], flush=True)
