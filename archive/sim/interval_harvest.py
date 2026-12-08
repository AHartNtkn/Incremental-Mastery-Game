"""Interval-indexed earnings on the mastery simulator. Run with NumPy and SciPy.

Usage: python3 archive/sim/interval_harvest.py > archive/sim/results/interval_harvest.txt
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product

import numpy as np
from scipy.optimize import linprog

import budget_clock as bc
import mastery_sim as ms


BUDGETS = (15, 30, 60)
MILESTONES = (25, 40)
SEEDS = range(6)
CLOCKS = ("calendar", "study-full", "study-pass")
RULES = ("1", "log1p", "sqrt", "linear")


def values(intervals):
    return np.array([np.ones_like(intervals), np.log1p(intervals),
                     np.sqrt(intervals), intervals])


def occupations(learner, budget, seed):
    """Exposure to observable interval states up to the exact n-th success."""
    ms._init("synthetic:200:0", budget)
    truth, belief = ms.State(), ms.State()
    rng = np.random.default_rng(seed)
    # Each distinct interval gets day, performed-minute and credited-minute weights.
    exposure = defaultdict(lambda: np.zeros(len(CLOCKS)))
    records = {}
    n = 0
    for day in range(400):
        # At 90% target the model's full interval is the fitted stability.
        intervals, counts = np.unique(belief.s[belief.learned], return_counts=True)
        actions = ms.policy_ma(belief, rng)
        obs = ms.apply_day(truth, actions, rng, learner)
        weights = np.array([1., 0., 0.])

        def accrue():
            for interval, count in zip(intervals, counts):
                exposure[interval] += weights * count

        assert sum(ms.lesson_cost(i) if kind == "lesson" else ms.review_cost(i)
                   for kind, i in actions) <= budget
        for kind, i in actions:
            lesson = kind == "lesson"
            cost = ms.lesson_cost(i) if lesson else ms.review_cost(i)
            success = lesson and obs["lesson"][i]
            weights[1] += cost
            if not lesson or success:
                weights[2] += cost
            if success:
                n += 1
                if n in MILESTONES:
                    accrue()
                    weights.fill(0)
                    records[n] = {k: v.copy() for k, v in exposure.items()}
                    if n == MILESTONES[-1]:
                        return records
        accrue()
        ms.apply_day(belief, actions, None, ms.DEFAULT, obs)
    raise RuntimeError(f"Milestone missed by {learner}/{budget}/{seed} after {day+1} days")


def spread(means, axis):
    return (means.max(axis=axis) / means.min(axis=axis)).max(axis=0)


def optimal_spread(tails):
    """Minimize max cohort payout with min payout >= 1 over nonnegative tail mixtures."""
    # Each column is the cumulative payout of 1{I >= threshold} across cohorts.
    # Positive column rescaling changes the units of its mixture coefficient.
    scales = tails.max(axis=0)
    A = tails[:, scales > 0] / scales[scales > 0]
    m, n = A.shape
    constraints = np.vstack([np.column_stack((-A, np.zeros(m))),
                             np.column_stack((A, -np.ones(m)))])
    bounds = np.r_[-np.ones(m), np.zeros(m)]
    c = np.r_[np.zeros(n), 1.]
    result = linprog(c, A_ub=constraints, b_ub=bounds, bounds=(0, None), method="highs")
    if not result.success:
        raise RuntimeError(result.message)
    pay = A @ result.x[:-1]
    # Feasible payouts bound the minimum spread above. A feasible dual
    # bounds it below. Check both to the solver's tolerance.
    dual = result.ineqlin.marginals
    assert np.max(dual) <= 1e-7 and np.max(constraints.T @ dual - c) <= 1e-7
    assert abs(pay.max() / pay.min() - bounds @ dual) < 1e-6
    return pay.max() / pay.min()


def joint_ability_fit(intervals, tails, types):
    """Certify a single threshold for all within-budget/milestone ability comparisons."""
    # Convert cohort means per topic back to total half-days / half-minutes:
    # all original clock weights are integers in these units.
    raw = tails * (2 * len(SEEDS) * np.asarray(MILESTONES)[:, None, None, None])
    totals = np.rint(raw).astype(np.int64)
    assert np.max(np.abs(raw - totals)) < 1e-6
    threshold = np.flatnonzero(intervals == ms.S0).item()
    pay = totals[:, :, :, threshold]
    assert np.all(pay > 0)
    largest = None
    for h in range(len(MILESTONES)):
        for b in range(len(BUDGETS)):
            cohort = pay[h, :, b]
            i, j = cohort.argmax(), cohort.argmin()
            ratio = Fraction(int(cohort[i]), int(cohort[j]))
            if largest is None or ratio > largest:
                largest = ratio
                critical = (h, b, i, j)
    h, b, i, j = critical
    # Componentwise tail dominance certifies the lower bound for every
    # nonnegative monotone mixture. Use integer products, including zero tails.
    high = totals[h, i, b]
    low = totals[h, j, b]
    difference = [int(a) * largest.denominator - int(c) * largest.numerator
                  for a, c in zip(high, low)]
    assert min(difference) == 0 and difference[threshold] == 0
    assert difference[0] > 0  # A positive baseline approaches the infimum strictly.
    budget_ratio = (pay.max(axis=2) / pay.min(axis=2)).max()
    print(f"  optimal ability spread {largest} = {float(largest):.9f}, "
          f"worst budget spread for this witness {budget_ratio:.6f}")
    print(f"  lower-bound cohort pair n={MILESTONES[h]}, B={BUDGETS[b]}, {types[i]}/{types[j]}")
    print(f"  upper-bound witness 1{{I >= {ms.S0}}}, approached by positive strictly increasing rules")


def report_fairness(learners):
    types = tuple(learners)
    cohorts = list(product(types, BUDGETS))
    runs = [[occupations(learners[t], b, s) for s in SEEDS] for t, b in cohorts]
    intervals = np.unique([k for runs_c in runs for run in runs_c for k in run[max(MILESTONES)]])
    fits = []
    for n in MILESTONES:
        data = np.zeros((len(cohorts), len(intervals), len(CLOCKS)))
        rule = values(intervals)
        seed_pay = np.zeros((len(cohorts), len(SEEDS), len(CLOCKS), len(RULES)))
        for j, runs_c in enumerate(runs):
            for s, run in enumerate(runs_c):
                d = run[n]
                idx = np.searchsorted(intervals, list(d))
                w = np.array(list(d.values())) / n
                data[j, idx] += w / len(SEEDS)
                seed_pay[j, s] = w.T @ rule[:, idx].T
        fits.append(np.cumsum(data[:, ::-1], axis=1)[:, ::-1])
        print(f"\nn={n} earnings per successful topic (mean of {len(SEEDS)} seeds)")
        print("learner        minutes clock             1       log1p        sqrt      linear")
        for j, (t, b) in enumerate(cohorts):
            for k, clock in enumerate(CLOCKS):
                mean = seed_pay[j, :, k].mean(axis=0)
                print(f"{t:14s} {b:7d} {clock:12s}" + "".join(f"{v:11.3f}" for v in mean))
        print("clock          ratio                           1   log1p    sqrt  linear")
        # Paired resampling preserves shared seeds across all cohort comparisons.
        rng = np.random.default_rng(1729)
        resamples = rng.integers(len(SEEDS), size=(1000, len(SEEDS)))
        for k, clock in enumerate(CLOCKS):
            pays = seed_pay[:, :, k].reshape(len(types), len(BUDGETS), len(SEEDS), -1)
            for axis, name in [(0, "max ability at one budget"), (1, "max budget at one ability")]:
                ratios = spread(pays.mean(axis=2), axis)
                draws = [spread(pays[:, :, sample].mean(axis=2), axis) for sample in resamples]
                low, high = np.quantile(draws, [0.025, 0.975], axis=0)
                for label, row in [(name, ratios), ("  paired bootstrap 2.5%", low),
                                   ("  paired bootstrap 97.5%", high)]:
                    print(f"{clock:14s} {label:26s}" + "".join(f"{v:8.3f}" for v in row))
            tails = fits[-1][:, :, k]
            print("empirical minimum over nonnegative nondecreasing g, max/min seed-mean payouts")
            for b, minutes in enumerate(BUDGETS):
                print(f"  {clock:12s} {minutes:2d}min, all abilities {optimal_spread(tails[b::len(BUDGETS)]):.6f}")
            print(f"  {clock:12s} all budgets and abilities {optimal_spread(tails):.6f}")

    print("\nJoint fits over both milestones and all three budgets, same g within each clock.")
    for k, clock in enumerate(CLOCKS):
        print(clock)
        tails = np.stack([d[:, :, k] for d in fits])
        tails = tails.reshape(len(MILESTONES), len(types), len(BUDGETS), len(intervals))
        joint_ability_fit(intervals, tails, types)


def root_attempt_weights(attempts):
    """Presample MA's gain-one root reviews while the second root is still unlearned.

    A row is the expected pre-action threshold payout on a day when the next
    lesson is attempted, before applying that independent lesson's stopping law.
    Each split uses the existing FSRS curve and stability transitions.
    """
    stability = np.array([ms.S0])
    age = np.array([0])
    mass = np.array([1.])
    weights = []
    for _ in range(attempts):
        due = ms.recall(stability, age + 1) < 0.9
        paying = mass * (stability >= ms.S0)
        minutes = ms.lesson_cost(1) + ms.review_cost(0) * due
        weights.append((paying.sum(), paying @ minutes))
        assert abs(mass.sum() - 1) < 1e-12
        s = stability[due]
        r = ms.recall(s, age[due])
        # Mirrors apply_day with gain=lapse=1, including its floating-point update.
        success = np.minimum(ms.S_MAX, s + (ms.s_success(s, r) - s))
        stability = np.r_[stability[~due], success, ms.s_lapse(s, r)]
        age = np.r_[age[~due] + 1, np.zeros(2 * len(s), dtype=int)]
        mass = np.r_[mass[~due], mass[due] * r, mass[due] * (1 - r)]
    return np.array(weights)


def check_two_root_prefix(p, days, weights):
    """Enumerate actual MA plans/outcomes from an empty course for a short prefix.

    The reduced trajectory starts *after* first success. Summing its payouts
    over all first-success dates yields its unconditional prefix expectation,
    which must match the full simulator, including days before the first success.
    """
    actual = np.zeros(2)
    learner = ms.Learner(rho=p)
    nodes = [(ms.State(), 1.)]
    for _ in range(days):
        children = []
        for state, mass in nodes:
            actions = ms.policy_ma(state, None)
            lessons = [i for kind, i in actions if kind == "lesson"]
            reviews = [i for kind, i in actions if kind == "review"]
            assert len(lessons) == 1 and lessons[0] == state.learned.sum()
            assert not len(ms.OLD[lessons[0]]) and reviews in ([], [0])
            minutes = ms.lesson_cost(lessons[0]) + sum(ms.review_cost(i) for i in reviews)
            actual += mass * np.count_nonzero(state.s[state.learned] >= ms.S0) * np.array([1., minutes])
            recall = state.R()[0]
            for ok, lesson_prob in [(True, p), (False, 1-p)]:
                if ok and lessons[0] == 1:
                    continue  # A successful second acquisition ends the trial.
                for review_ok in ((True, False) if reviews else (None,)):
                    review_prob = (recall if review_ok else 1-recall) if reviews else 1.
                    obs = {"lesson": {lessons[0]: ok}, "comp": {0: review_ok} if reviews else {}}
                    child = state.copy()
                    ms.apply_day(child, actions, None, learner, obs)
                    children.append((child, mass * lesson_prob * review_prob))
        nodes = children
    k = np.arange(days - 1)
    expected = ((1 - (1-p) ** (days-1-k)) * (1-p) ** k) @ weights[:days-1]
    np.testing.assert_allclose(actual, expected, rtol=1e-13, atol=1e-13)


def report_population():
    """Enclose the two-ceiling population ratio, with an analytic geometric tail."""
    ms._init("synthetic:200:0", 15)
    attempts = 24
    weights = root_attempt_weights(attempts)
    ceilings = np.array([0.75, 0.95])
    for p in ceilings:
        check_two_root_prefix(p, 8, weights)
    partial = ((1 - ceilings[:, None]) ** np.arange(attempts)) @ weights
    max_payout = np.array([1., ms.lesson_cost(1) + ms.review_cost(0)])
    tail = (((1-ceilings) ** attempts / ceilings)[:, None]) * max_payout
    lower = partial[0] / (partial[1] + tail[1])
    upper = (partial[0] + tail[0]) / partial[1]
    print("\nPopulation, first two roots under 15min MA, gain=1, ceiling 0.75 vs 0.95.")
    print("Threshold I >= S0, before each action. Geometric tail after 24 attempts; "
          "reported bounds include a 1e-12 numerical margin, without interval arithmetic.")
    for clock, lo, hi in zip(("calendar", "study-full"), lower, upper):
        print(f"  {clock:12s} slow/fast in [{lo-1e-12:.13f}, {hi+1e-12:.13f}]")


def report_budget_clock():
    """Reproduce the original end-of-session sampling and its conditional means."""
    earned = {}
    for budget in (15, 60):
        for seed in range(bc.SEEDS):
            ms._init(bc.GRAPH, budget)
            rng = np.random.default_rng(seed)
            state = ms.State()
            totals = np.zeros(len(RULES) + 1)
            for _ in range(bc.DAYS):
                actions = ms.policy_ma(state, rng)
                minutes = sum(ms.review_cost(i) if kind == "review" else ms.lesson_cost(i)
                              for kind, i in actions)
                rates = np.r_[ms.score(state), values(state.s[state.learned]).sum(axis=1)]
                totals += minutes * rates
                ms.apply_day(state, actions, rng)
                n = int(state.learned.sum())
                for c in bc.CHECK:
                    key = (budget, c, seed)
                    if n >= c and key not in earned:
                        earned[key] = totals.copy()
                if n >= max(bc.CHECK):
                    break
    print("\nOriginal budget_clock protocol, default learner, full-credit study, end of milestone session.")
    print(f"graph={bc.GRAPH}, seeds=0..{bc.SEEDS-1}, cutoff={bc.DAYS} days. Ratios are 15min/60min.")
    print(" n   reached at 15 / 60   common  cohort         recall-score        1    log1p     sqrt   linear")
    for n in bc.CHECK:
        reached = [{s for s in range(bc.SEEDS) if (b, n, s) in earned} for b in (15, 60)]
        common = set.intersection(*reached)
        for label, groups in [("all reached", reached), ("common seeds", [common, common])]:
            means = [np.mean([earned[b, n, s] for s in sorted(group)], axis=0)
                     for b, group in zip((15, 60), groups)]
            ratio = means[0] / means[1]
            print(f"{n:3d} {len(reached[0]):11d} / {len(reached[1]):2d} {len(common):8d}  {label:15s}"
                  + "".join(f"{v:9.3f}" for v in ratio))


def review_outcomes(state, action):
    """Enumerate the original simulator's true default transition on independent roots."""
    if action is None:
        result = state.copy()
        ms.apply_day(result, [], None, obs={"lesson": {}, "comp": {}})
        return [(1., result)]
    p = state.R()[action]
    outcomes = []
    for ok, prob in [(True, p), (False, 1 - p)]:
        result = state.copy()
        ms.apply_day(result, [("review", action)], None, obs={"lesson": {}, "comp": {action: ok}})
        outcomes.append((prob, result))
    return outcomes


def recall_area(state, horizon):
    # Exact integral of (1 + FACT*(age+x)/S)^(-1/2) over [0,horizon].
    age = state.t - state.last
    start = 1 + ms.FACT * age / state.s
    end = start + ms.FACT * horizon / state.s
    return np.sum(2 * horizon / (np.sqrt(start) + np.sqrt(end)))


def money_value(state, action):
    minutes = 0. if action is None else ms.review_cost(action)
    rates = values(state.s).sum(axis=1)
    return minutes * np.r_[rates, np.count_nonzero(state.s >= ms.S0)]


def strategic_case(age_b):
    # A last succeeded at age 3, B and C have their initial interval.
    state = ms.State()
    state.learned[:] = True
    state.s[:] = ms.S0
    state.s[0] = ms.s_success(ms.S0, ms.recall(ms.S0, 3))
    state.t = 40
    state.last[:] = state.t - np.array([12, age_b, 2])
    plans = []
    for today in (None, 0, 1):
        outcomes = review_outcomes(state, today)
        # Tomorrow may depend on today's outcome. Enumerate every deterministic
        # policy, including skipping either session. Random mixtures cannot improve it.
        for continuation in product((None, 2), repeat=len(outcomes)):
            money = money_value(state, today)
            learning = 0.
            for (p, tomorrow), next_action in zip(outcomes, continuation):
                money += p * money_value(tomorrow, next_action)
                learning += p * recall_area(tomorrow, 1)
                for q, after in review_outcomes(tomorrow, next_action):
                    learning += p * q * recall_area(after, 29)
            plans.append((learning, money))
    learning = np.array([v for v, _ in plans])
    cash = np.array([v for _, v in plans])
    tied = np.isclose(cash, cash.max(axis=0), rtol=1e-12, atol=1e-12)
    worst = np.where(tied, learning[:, None], np.inf).min(axis=0)
    return learning.max(), worst


def report_alignment():
    ms.build({name: ([], []) for name in ("A", "B", "C")})
    assert all(ms.review_cost(i) == 2 for i in range(ms.N))
    answers = [strategic_case(age_b) for age_b in range(3, 31)]
    best = np.mean([v for v, _ in answers])
    worst = np.mean([v for _, v in answers], axis=0)
    print("\nTwo-decision review subgame, daily budget 2 min, unit topic weights.")
    print("B age is observed then averaged uniformly from 3 through 30 days.")
    print(f"Best expected 30-day area = {best:.6f} topic-days")
    for name, w in zip((*RULES, "step-S0"), worst):
        print(f"{name:7s} worst money-optimal area {w:.6f}, relative loss {1 - w / best:.6%}")


if __name__ == "__main__":
    print("synthetic:200:0, ma, named learners, default beliefs, seeds 0..5, exact success counts")
    print("Daily arrivals; unconstrained topic purchases. All runs reach both milestones by day 400.")
    print("Full assigned interval of each topic's own component; session-start rate for the daily batch.")
    print("Calendar credits one day. Study credits standard minutes, either all or only reviews/passed lessons.")
    report_fairness(ms.LEARNERS)
    print("\nSection 10 full parameter grid, gain=initial multiplier, varying lesson success ceiling.")
    grid = {f"g{p.gain}-rho{p.rho}": p for p in ms.GRID}
    report_fairness(grid)
    report_population()
    report_budget_clock()
    report_alignment()
