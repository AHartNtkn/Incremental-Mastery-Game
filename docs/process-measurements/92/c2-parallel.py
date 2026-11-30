"""Note 92 C2 (how a review is done): the I3 review model (note 92 §2.3) with r independent reviewers per round,
review until a round reports nothing (the status quo of C1). Each reviewer reports each present defect with
probability d independently and lam non-defect findings; a round costs r*t_r; fixes cost t_f per item and
make a defect with probability iota. E[D0] = 4.5/d (note 92 §4.2: d*E[D0] = 4.5). Prints I1 = P(no defect
accepted)/(t_p + time), in units of 1/t_r, for r = 1, 2, 3, 4.
    c2-parallel.py <d> [<d> ...]"""
import sys
import numpy as np
def run(r, d, tp, lam=0.5, iota=0.55, tf=0.3, N=40000, seed=1):
    rng=np.random.default_rng(seed); T=0.0; C=0; D0=4.5/d; dr=1-(1-d)**r
    for _ in range(N):
        D=rng.poisson(D0); t=0.0
        for _k in range(400):
            t+=r; f=rng.binomial(D,dr); n=rng.poisson(lam*r)
            if f+n==0: break
            D-=f; t+=tf*(f+n); D+=rng.binomial(f+n,iota)
        T+=t; C+=(D==0)
    return C/N, T/N
for d in map(float,sys.argv[1:] or ['0.26','0.42']):
    for tp in (3,10,30):
        row=[]
        for r in (1,2,3,4):
            c,t=run(r,d,tp); row.append(f"r={r}: {c/(tp+t):.4f} (P {c:.2f}, t {t:.1f})")
        print(f"d={d} tp={tp} | "+" | ".join(row))
