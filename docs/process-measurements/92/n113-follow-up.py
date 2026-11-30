"""Note 113 §3: does a review round of a theory note fail on findings with no live instance (M18 class C)?

Note 103's I3 model (n103-two-kind.py, n107-minor-pass.py run()) with three kinds taken from M18:
  V  classes A and D: a defect on the question at the operating point (an act on stored or in-flight work,
     or the decision's support there). An accepted V defect makes the note count zero (note 92 §2.1).
  B  class B: text about the record or a source; blocks a round (note 107 R1) but changes no act.
  H  class C: the note acts wrongly only at positions no stored or in-flight work reaches.
Options:
  S   (status quo): a round passes only when both readers report nothing; every found item is fixed.
  F   (follow-up):  H items never fail a round; each found H item is recorded in the note's residual and
                    not fixed, so it makes no children. A round passes when it finds no V and no B item.
  F2  as F, but a round that finds only H items still fails (the note is read again), its items recorded.
Each found item is fixed (except H under F and F2) and its fix makes children of each kind, Poisson with
the fitted means. P = probability the note is accepted with no V defect. Every H defect left at acceptance
(recorded, or undetected) is charged h t_r, the expected cost of fixing it if work later reaches its
position; every accepted V defect note is charged M3's c (1 and 42 t_r; note 92 §2.1, note 103 §3).
I1 = P / (t_p + time + (1 - P) c + h H_left). h* is the h above which S's I1 exceeds the option's
(negative: S is higher already at h = 0; inf: S's series has no expected end at these rates).

Rates: `fit()` regresses round k+1's findings of each kind on round k's over M18's round pairs (children
per item found and fixed), printed with bootstrap 5% and 95% bounds; the H->H rate e is run at its fit and
both bounds. Detection d per reader 0.32 (note 96, M9) and 0.6 (note 103), two readers. Run from the
repository root: `python3 docs/process-measurements/92/n113-follow-up.py` (about four minutes)."""
import collections, csv
import numpy as np

KIND = {"A": 0, "D": 0, "B": 1, "C": 2}


def fit(boot=2000, seed=1):
    per = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0, 0]))
    for r in csv.DictReader(open("docs/process-measurements/92/m18-findings.csv")):
        if r["round"]:
            per[int(r["note"])][int(r["round"])][KIND[r["class"]]] += 1
    X, Y = [], []
    for d in per.values():
        for k in sorted(d):
            if k + 1 <= max(d):
                X.append(d[k]); Y.append(d[k + 1] if k + 1 in d else [0, 0, 0])
    X, Y = np.array(X, float), np.array(Y, float)
    est = lambda i: np.linalg.lstsq(X[i], Y[i], rcond=None)[0]  # row: kind fixed; column: kind of child
    rng = np.random.default_rng(seed)
    bs = np.array([est(rng.integers(0, len(X), len(X))) for _ in range(boot)])
    return len(X), est(np.arange(len(X))), np.percentile(bs, 5, axis=0), np.percentile(bs, 95, axis=0)


def run(start, G, d, mode, r=2, tf=0.3, N=20000, seed=1, cap=400, big=10_000):
    """Returns (rounds, P, time, H left, share of runs that hit the cap or `big` items: no end), and V items
    found in rounds after the first round that finds no V and no B item, per run that has such later rounds,
    and the share of runs that have them (the re-read test)."""
    rng = np.random.default_rng(seed); dr = 1 - (1 - d) ** r; G = np.clip(G, 0, None)
    R = T = P = H = Z = 0; after = []
    for _ in range(N):
        x = rng.poisson(start); rec = 0; t = 0; clean = False; va = 0; more = 0
        for k in range(1, cap):
            if x.sum() > big:
                Z += 1; break
            t += r; f = rng.binomial(x, dr)
            va += f[0] if clean else 0
            more += 1 if clean else 0
            clean = clean or (f[0] + f[1] == 0)
            if f.sum() == 0 or (mode == "F" and f[0] + f[1] == 0):
                rec += f[2] if mode == "F" else 0
                break
            x = x - f
            fixed = f.copy()
            if mode != "S":
                rec += f[2]; fixed[2] = 0
            t += tf * fixed.sum()
            x = x + rng.poisson(fixed @ G)
        else:
            Z += 1
        if more:
            after.append(va)
        R += k; T += t; P += (x[0] == 0); H += x[2] + rec
    return R / N, P / N, T / N, H / N, Z / N, (np.mean(after) if after else 0.0, len(after) / N)


def hstar(S, X, tp, c):
    den = S[1] * X[3] - X[1] * S[3]
    num = X[1] * (tp + S[2] + (1 - S[1]) * c) - S[1] * (tp + X[2] + (1 - X[1]) * c)
    return num / den if den > 0 else (float("inf") if num > 0 else float("-inf"))


if __name__ == "__main__":
    n, G, lo, hi = fit()
    np.set_printoptions(precision=3, suppress=True)
    print(f"fit on {n} round pairs; rows: kind fixed (V, B, H), columns: children (V, B, H)\n{G}\n5%\n{lo}\n95%\n{hi}")
    for lab, e in [("e fit", G[2, 2]), ("e 5%", lo[2, 2]), ("e 95%", hi[2, 2])]:
        g = G.copy(); g[2, 2] = e
        for d in (0.32, 0.6):
            for start in [(2, 1, 1), (4, 1, 1), (2, 1, 3), (2, 1, 6)]:
                S, F, F2 = (run(np.array(start), g, d, m) for m in ("S", "F", "F2"))
                if S[4] > 0.01:
                    print(f"{lab} | d {d} | V,B,H {start} | S: {S[4]:.0%} of runs have no end, so S's I1 is 0;"
                          f" F rounds {F[0]:.1f} P {F[1]:.3f}, F2 rounds {F2[0]:.1f} P {F2[1]:.3f}")
                    continue
                s = (f"{lab} | d {d} | V,B,H {start} | rounds S {S[0]:.1f} F {F[0]:.1f} F2 {F2[0]:.1f} | P {S[1]:.3f} {F[1]:.3f} {F2[1]:.3f}"
                     f" | time {S[2]:.1f} {F[2]:.1f} {F2[2]:.1f} | H left {S[3]:.2f} {F[3]:.2f} {F2[3]:.2f}"
                     f" | S: V found after the first V-and-B-free round {S[5][0]:.2f} per note that reads on past one ({S[5][1]:.0%})"
                     f" | h* (c 1 / 42):")
                for tp in (3, 10, 30):
                    s += f" t_p {tp} F {hstar(S, F, tp, 1):.1f}/{hstar(S, F, tp, 42):.1f} F2 {hstar(S, F2, tp, 1):.1f}/{hstar(S, F2, tp, 42):.1f};"
                print(s)
