"""Note 107 §2: does letting a round pass when it reports only side or citation items (no defect on
the question) beat review until clean (decision 2026-11-30 'Reviews run until clean')?

Note 103's two-kind I3 model (n103-two-kind.py run()), with one option added. A0: a round passes only when
both readers report nothing (the status quo). B: a round that reports side or citation items and no defect
on the question passes; its side items are fixed without another round, and a side fix still makes a defect
with probability s, run()'s argument c (unreviewed). Rates are note 103 §1's (pooled; notes 98+101; note 98's one-class bound),
detection d = 0.6 (note 103's) and 0.32 (M9's theory d, note 96). Prints rounds, P (no defect on the question
accepted), time (t_r), I1 = P / (t_p + time) x 1e4 at t_p = 3, 10, 30, and c*: the later cost of an accepted
defect (note 92 §2.1, M3; not run()'s c) above which A0's I1 exceeds B's (negative: A0 is higher at every c >= 0)."""
import numpy as np


def run(D0, N0, a, b, c, e, d=0.6, r=2, tf=0.3, N=20000, seed=1, minors_pass=False):
    rng = np.random.default_rng(seed); dr = 1 - (1 - d) ** r; R = T = C = 0
    for _ in range(N):
        Dd = rng.poisson(D0); M = rng.poisson(N0); t = 0
        for k in range(1, 400):
            t += r; fd = rng.binomial(Dd, dr); fn = rng.binomial(M, dr)
            if fd + fn == 0:
                break
            if minors_pass and fd == 0:
                M -= fn; t += tf * fn; Dd += rng.binomial(fn, c)
                break
            Dd -= fd; M -= fn; t += tf * (fd + fn)
            Dd += rng.binomial(fd, a) + rng.binomial(fn, c); M += rng.binomial(fd, b) + rng.binomial(fn, e)
        R += k; T += t; C += (Dd == 0)
    return R / N, C / N, T / N


RATES = [("pooled 97-101", (0.53, 0.42, 0.05, 0.22)), ("notes 98+101", (0.78, 0.64, 0.03, 0.16)),
         ("note 98 one-class (bound)", (0.875, 1.0, 0.0, 0.5))]

if __name__ == "__main__":
    for d in (0.6, 0.32):
        for lab, (a, b, c, e) in RATES:
            for D0, N0 in [(2, 1), (4, 1), (2, 3)]:
                A = run(D0, N0, a, b, c, e, d=d); B = run(D0, N0, a, b, c, e, d=d, minors_pass=True)
                s = (f"d {d} | {lab} | D0 {D0} N0 {N0} | rounds {A[0]:.1f} -> {B[0]:.1f} | P {A[1]:.3f} -> {B[1]:.3f}"
                     f" | time {A[2]:.1f} -> {B[2]:.1f} |")
                for tp in (3, 10, 30):
                    iA = A[1] / (tp + A[2]); iB = B[1] / (tp + B[2])
                    cs = (B[1] * (tp + A[2]) - A[1] * (tp + B[2])) / (A[1] - B[1])
                    s += f" t_p {tp}: {1e4 * iA:.0f} -> {1e4 * iB:.0f}, c* {cs:.1f};"
                print(s)
