"""Note 138's numbers, computed from the course and the memory model alone (no player is simulated).

    python3 docs/theory/138-coins-on-the-memory-clock.py

The content ends when the last lesson passes (the last skill's first good rating, the project lead 12-07 00:30, about a
day after the last lesson on FSRS-6). A player whose lessons are spread evenly over T days ends at day T. Each building
produces g(S)·min(1, R/0.9) a day, S the stability after its skill's last review and R its recall now; the
player returns every `delta` days and reviews each skill at the first return at or after it falls due. Every
puzzle at its best multiplies all income by F; missing one of P equal bonuses multiplies it by 1 − δ_p,
δ_p = (F − 1)/(P·F). Levels are left out: buying them makes later income larger against earlier income, so it
can only shorten the walls computed here.

C is the least, over the courses in the class, of what a full player has earned a week after its own end
(completion: every full player can buy everything within 7 days of its end). The wall W(T) is how many days
past its own end a player whose lessons take T days, missing one puzzle, waits before it has earned C.
"""
import json
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
# The memory model, read from the game's generated constants (FSRS-6; game/src/core/memory.ts):
# recall R = (S/(S + FACT·a))^(−DECAY); a passed review at recall R sets S to
# min(S_MAX, S·(1 + e^w8·(11 − DIFF)·S^(−w9)·(e^(w10·(1 − R)) − 1))); a passed lesson leaves S0.
def _constants():
    import re
    src = (ROOT / "game/src/core/constants.generated.ts").read_text()
    num = lambda name: float(re.search(rf"export const {name} = ([-0-9.e]+);", src).group(1))
    W = [float(x) for x in re.search(r"export const W = \[([^\]]*)\];", src).group(1).split(",")]
    return W, num("DECAY"), num("FACT"), num("DIFF"), num("S0"), num("S_MAX")


W, DECAY, C, DIFF, S0, SMAX = _constants()
# Grade 4's standard lesson minutes on the 273-skill DAG (the DAG now on main has no lesson minutes yet).
LESSON_MINUTES = 2845
# His playtime examples (11-24 16:51, 12-01 20:18): 15 minutes, an hour, and "or more" (three hours) a day.
COURSES = {"15 min": LESSON_MINUTES / 15, "1 hour": LESSON_MINUTES / 60, "3 hours": LESSON_MINUTES / 180}
COMPLETE, WALL = 7.0, 30.0       # completion within a week of the end (11-27); a month's wall (12-03 01:59)
HORIZON = 4000.0                 # days searched past the end; a wall beyond it is reported as None


def recall(S, a):
    return (S / (S + C * a)) ** (-DECAY)


def review(S, R):
    return min(SMAX, S * (1 + math.exp(W[8]) * (11 - DIFF) * S ** (-W[9]) * (math.exp(W[10] * (1 - R)) - 1)))


def ladder(delta=1):
    """(review time, stability after it) for a skill learned at 0, reviewed at the first return after it is due."""
    t, S, out = 0.0, S0, [(0.0, S0)]
    while S < SMAX:
        tr = math.ceil((t + S) / delta) * delta
        S = review(S, recall(S, tr - t))
        t = tr
        out.append((t, S))
    return out


# Per-building production rules g(S). "ln(1+S)" is the current one (note 76's amplifier); the others fall with S,
# as the project lead's "rates ... based on something like the time till next review" (11-24 16:47) would.
# "first interval" pays at rate 1 until the first review and eps after it (§5's existence check).
def first_interval(eps):
    return lambda S: 1.0 if S <= S0 + 1e-9 else eps


PRODUCTION = {"ln(1+S)": lambda S: math.log(1 + S), "1": lambda S: 1.0,
              "1/sqrt(S)": lambda S: S ** -0.5, "1/S": lambda S: 1 / S}


def building(g, delta=1, step=0.25):
    """Cumulative production of one building by age a, as a function of a."""
    L, cum, a, j = ladder(delta), [0.0], 0.0, 0
    while a < HORIZON + max(COURSES.values()) + 10:
        a += step
        while j + 1 < len(L) and L[j + 1][0] <= a:
            j += 1
        tr, S = L[j]
        cum.append(cum[-1] + step * g(S) * min(1.0, recall(S, a - tr) / 0.9))
    return lambda A: cum[min(max(int(round(A / step)), 0), len(cum) - 1)]


def walls(g, P, Fmax=math.inf, Ts=None, delta=1):
    """W(T) for each course in Ts (default: COURSES), in days past the player's own end; None beyond HORIZON."""
    Ts = Ts or list(COURSES.values())
    N = len(json.loads((ROOT / "content/grade4/dag.json").read_text())["nodes"])
    X = building(g, delta)
    E = lambda T, t: sum(X(t - T * i / (N - 1)) for i in range(N))
    dp = 1 / P if Fmax == math.inf else (Fmax - 1) / (P * Fmax)
    C_ = min(E(T, T + COMPLETE) for T in Ts)
    out = {}
    for T in Ts:
        lo, hi = 0.0, HORIZON
        if (1 - dp) * E(T, T) >= C_:
            out[T] = 0.0
            continue
        if (1 - dp) * E(T, T + hi) < C_:
            out[T] = None
            continue
        while hi - lo > 0.25:
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if (1 - dp) * E(T, T + mid) >= C_ else (mid, hi)
        out[T] = hi
    return out


def fall_needed(T, P, Fmax=math.inf):
    """§3: the least factor φ by which a town's income in the 23 days from a week to a month after its end must
    fall below its average up to a week after its end, for a month's wall: φ > 23·(1 − δ_p)/(δ_p·(T + 7))."""
    dp = 1 / P if Fmax == math.inf else (Fmax - 1) / (P * Fmax)
    return (WALL - COMPLETE) * (1 - dp) / (dp * (T + COMPLETE))


def max_puzzles_flat(T, Fmax=math.inf):
    """§3: the most puzzles a month's wall allows if income after the end does not fall below its average:
    the largest P with δ_p > 23/(T + 30)."""
    f = 1.0 if Fmax == math.inf else (Fmax - 1) / Fmax
    return math.ceil((T + WALL) * f / (WALL - COMPLETE)) - 1


def tail_needed(T, P):
    """§5, option (c): days the coin end must follow the last lesson, income flat, for a month's wall:
    L > 23·P − T − 30 (F_max → ∞)."""
    return max(0.0, (WALL - COMPLETE) * P - T - WALL)


def puzzle_count(g, Fs=(2, 5, 10, 100, 1000), Ps=range(1, 41)):
    """The most puzzles for which every course in COURSES keeps a finite wall of at least a month under the
    production rule g, over the budgets F_max in Fs. Returns (P, the F_max reaching it); (0, None) if none."""
    best = (0, None)
    for F in Fs:
        for P in Ps:
            w = walls(g, P, F)
            if P > best[0] and all(v is not None and v >= WALL for v in w.values()):
                best = (P, F)
    return best


if __name__ == "__main__":
    print("§3 bound: most puzzles with income flat after the end; fall needed for P puzzles")
    for name, T in COURSES.items():
        print(f"  {name}: T = {T:.0f} d  P ≤ {max_puzzles_flat(T)}  "
              + "  ".join(f"φ(P={P}) > {fall_needed(T, P):.1f}" for P in (5, 10, 25)))
    print("§4 walls at F_max = 10, end at the last lesson (days past own end; -: beyond the horizon)")
    for name, g in PRODUCTION.items():
        for P in (1, 2, 4, 8):
            w = walls(g, P, 10.0)
            print(f"  {name:10s} P {P:2d}: " + "  ".join(
                f"{k}: {'-' if w[T] is None else round(w[T])}" for k, T in COURSES.items()))
        print(f"  {name:10s} puzzle count (P, F_max): {puzzle_count(g)}")
    print("§5 first-interval rule, eps = S0 / ((30 + T_slow/2)·P·f)")
    Tslow = COURSES["15 min"]
    for P in (10, 25, 40):
        for f in (1.0, 1.3):
            eps = S0 / ((WALL + Tslow / 2) * P * f)
            w = walls(first_interval(eps), P)
            print(f"  P {P} f {f}: 1/eps {1 / eps:.0f}  " + "  ".join(
                f"{k}: {'-' if w[T] is None else round(w[T])}" for k, T in COURSES.items()))
    print("§5 tail needed with flat income, days")
    for name, T in COURSES.items():
        print(f"  {name}: " + "  ".join(f"P={P}: {tail_needed(T, P):.0f}" for P in (5, 10, 25)))
