"""Note 138's numbers, computed from the course and the memory model alone (no player is simulated).

    python3 docs/theory/138-coins-on-the-memory-clock.py

For one topic reviewed at the first return at or after each due moment (returns every delta days), the memory
model gives its stability ladder; a building's levels open on that ladder (note 138 §2, rule G); its production at
age a, levels bought as they open, is u·k^(ℓ(a)−1)·m(a). Course earnings to a building's age A are integrals of
that one curve, so every quantity below is a function of the course (N, ℓ_max), the memory model, delta and F_max.

E(T): what all N buildings have produced, every puzzle at its best, when the last one opened reaches its top gate,
for lessons spread evenly over a course of T days (lesson i at T·i/N). D = E(T₋)/Y_end: the course's total in days
of the final income. s(T) = E(T)/E(T₋) − 1: how much more a longer course has earned by its end (§3).
"""
import json
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
# The memory model (ask 126 §1; game/src/core memory): recall R = (S/(S + c·a))^½, a review's new stability.
C = 19 / 81
S0, SMAX = 3.7145, 3650.0


def recall(S, a):
    return (S / (S + C * a)) ** 0.5


def review(S, R):
    return min(SMAX, S * (1 + math.exp(1.6474) * 6 * S ** (-0.1367) * (math.exp(1.0461 * (1 - R)) - 1)))


def ladder(delta):
    """(review time, stability after it) for a topic reviewed at the first return at or after each due moment."""
    t, S, out = 0.0, S0, [(0.0, S0)]
    while S < SMAX:
        tr = math.ceil((t + S) / delta) * delta
        S = review(S, recall(S, tr - t))
        t = tr
        out.append((t, S))
    return out


def gates(free, lmax=12):
    """Rule G: the first `free` levels open with the lesson; the rest at stabilities spaced evenly in log S from
    S0 to S_max, the top one at S_max (every skill mastered)."""
    rest = lmax - free
    return [S0] * free + [S0 * (SMAX / S0) ** (i / rest) for i in range(1, rest + 1)]


def curve(free, k, delta):
    L, G = ladder(delta), gates(free)

    def x(a):
        tr, S = L[0]
        for t, s in L:
            if t > a:
                break
            tr, S = t, s
        level = sum(1 for g in G if S >= g - 1e-9)
        return k ** (level - 1) * math.log(1 + S) * min(1.0, recall(S, a - tr) / 0.9)
    return x, L[-1][0]


def table(free=3, delta=1, Fmax=2.0, courses=(2, 14, 60, 170, 365, 730), step=1.0):
    N = len(json.loads((ROOT / "content/grade4/dag.json").read_text())["nodes"])
    k = Fmax ** (1 / 11)                       # rule (c): k^(ℓmax − 1) = F_max
    x, M = curve(free, k, delta)
    cum, a = [0.0], 0.0
    while a < M + max(courses) + 10:
        a += step
        cum.append(cum[-1] + step * x(a))
    Cm = lambda A: cum[min(max(int(A / step), 0), len(cum) - 1)]
    E = lambda T: Fmax * sum(Cm(T + M - T * i / N) for i in range(N))
    Yend = Fmax * N * x(M + 1)
    E0 = E(courses[0])
    return {"N": N, "M_days": M, "D_days": E0 / Yend, "spread": {T: E(T) / E0 - 1 for T in courses}}


def wall(Fmax=2.0, P=7, free=3, deltas=(1, 2, 3, 4, 5, 6, 7), step=1.0):
    """§4: C is what the poorest player with every puzzle has earned at its own top gate, plus 7 days of its final
    income (every lesson at the start, each return schedule; the poorest is the least over the schedules). A player
    missing puzzle p earns at most (1 − δ_p) of the envelope E_env(t), the most any player has earned t days after
    its start (every lesson at the start, the richest return schedule at each t). It cannot buy everything before
    τ* with (1 − δ_p)·E_env(τ*) = C. Returns C's day (the poorest's completion), τ*, and the wall τ* − that day."""
    N = len(json.loads((ROOT / "content/grade4/dag.json").read_text())["nodes"])
    k = Fmax ** (1 / 11)
    dp = (Fmax - 1) / (P * Fmax)
    cums, ends = {}, {}
    for d in deltas:
        x, M = curve(free, k, d)
        c, a = [0.0], 0.0
        while a < 9000:
            a += step
            c.append(c[-1] + step * x(a))
        cums[d], ends[d] = c, (M, x(M + 1))
    full = {d: Fmax * N * (cums[d][int(M / step)] + 7 * y) for d, (M, y) in ends.items()}
    dpoor = min(full, key=full.get)
    C_, t_done = full[dpoor], ends[dpoor][0] + 7
    env = lambda t: Fmax * N * max(c[min(int(t / step), len(c) - 1)] for c in cums.values())
    t = 0.0
    while (1 - dp) * env(t) < C_:
        t += step
    return {"delta_p": dp, "complete_day": t_done, "tau_star": t, "wall_days": t - t_done, "poorest_delta": dpoor}


def own_walls(Fmax, Ps, T=0.0, delta=1, free=3, step=1.0):
    """own_wall for several puzzle counts at once (the curves do not depend on P)."""
    N = len(json.loads((ROOT / "content/grade4/dag.json").read_text())["nodes"])
    k = Fmax ** (1 / 11)
    full = []
    for d in range(1, 8):
        x, M = curve(free, k, d)
        c, a = 0.0, 0.0
        while a < M:
            a += step
            c += step * x(a)
        full.append(Fmax * N * (c + 7 * x(M + 1)))
    C_ = min(full)
    x, M = curve(free, k, delta)
    cum, a = [0.0], 0.0
    while a < M + T + 3000:
        a += step
        cum.append(cum[-1] + step * x(a))
    Cm = lambda A: cum[min(max(int(A / step), 0), len(cum) - 1)]
    E = lambda t: Fmax * sum(Cm(t - T * i / N) for i in range(N))
    tc = T + M
    out = {}
    for P in Ps:
        dp = (Fmax - 1) / (P * Fmax)
        lo, hi = -int(tc), 3000
        while lo < hi:
            mid = (lo + hi) // 2
            if (1 - dp) * E(tc + mid) >= C_:
                hi = mid
            else:
                lo = mid + 1
        out[P] = lo
    return out


def puzzle_count(T, wall, Fs=(2, 3, 5, 7, 10, 15, 20, 30), Ps=range(1, 61)):
    """Note 139: the most puzzles for which a player missing one, whose lessons take T days, still waits at
    least `wall` days past its own end, over the budgets F_max in Fs. Returns (P*, the F_max reaching it with the
    longest wall at P*)."""
    best = (0, -1, None)
    for F in Fs:
        w = own_walls(float(F), list(Ps), T)
        ok = [P for P in Ps if w[P] >= wall]
        if ok and (max(ok), w[max(ok)]) > best[:2]:
            best = (max(ok), w[max(ok)], F)
    return best[0], best[2]


def own_wall(Fmax=2.0, P=7, T=0.0, delta=1, free=3, step=1.0):
    """§5: the leave-one-out wall measured from the player's own completion. Lessons spread evenly over T days,
    returns every `delta` days; C as in wall() (the poorest full player, every lesson at the start, over δ = 1..7).
    Returns the days after its own top gate that a player missing one puzzle waits before it has C (negative: it
    has C before its top gate, so the gate binds and it buys everything at completion)."""
    N = len(json.loads((ROOT / "content/grade4/dag.json").read_text())["nodes"])
    k = Fmax ** (1 / 11)
    dp = (Fmax - 1) / (P * Fmax)
    full = []
    for d in range(1, 8):
        x, M = curve(free, k, d)
        c, a = 0.0, 0.0
        while a < M:
            a += step
            c += step * x(a)
        full.append(Fmax * N * (c + 7 * x(M + 1)))
    C_ = min(full)
    x, M = curve(free, k, delta)
    cum, a = [0.0], 0.0
    while a < M + T + 3000:
        a += step
        cum.append(cum[-1] + step * x(a))
    Cm = lambda A: cum[min(max(int(A / step), 0), len(cum) - 1)]
    E = lambda t: Fmax * sum(Cm(t - T * i / N) for i in range(N))
    tc = T + M
    lo, hi = -int(tc), 3000
    while lo < hi:                       # least W with (1 − δ_p)·E(tc + W) ≥ C
        mid = (lo + hi) // 2
        if (1 - dp) * E(tc + mid) >= C_:
            hi = mid
        else:
            lo = mid + 1
    return lo


if __name__ == "__main__":
    for delta in (1, 7):
        for Fmax in (1.5, 2.0):
            r = table(delta=delta, Fmax=Fmax)
            print(f"delta {delta}  F_max {Fmax}  N {r['N']}  top gate at age {r['M_days']:.0f} d  D {r['D_days']:.0f} d  "
                  + "  ".join(f"s({T})={100 * s:.2f}%" for T, s in r["spread"].items()))
    for Fmax in (1.1, 1.5, 2.0, 3.0):
        for P in (7, 14, 30, 60):
            w = wall(Fmax, P)
            print(f"F_max {Fmax}  P {P}  delta_p {w['delta_p']:.4f}  earliest full completion day {w['complete_day']:.0f}  "
                  f"no player missing a puzzle before day {w['tau_star']:.0f}  wall {w['wall_days']:.0f} d")
    for Fmax in (2.0, 1000.0):
        for P in (8, 30):
            print(f"F_max {Fmax:g}  P {P}  own-completion wall, daily returns: "
                  + "  ".join(f"T={T}: {own_wall(Fmax, P, T)} d" for T in (2, 60, 170, 365, 730))
                  + f"  weekly returns, T=2: {own_wall(Fmax, P, 2, 7)} d")
    # Note 142: the puzzle count from the wall, for a player whose lessons take T = 2845 / 15 days (grade 4's
    # lesson minutes on the 273-skill DAG, at 15 minutes a day).
    for wall_days in (30, 8):
        P, F = puzzle_count(2845 / 15, wall_days)
        print(f"wall ≥ {wall_days} d: at most {P} puzzles, at F_max = {F}")
