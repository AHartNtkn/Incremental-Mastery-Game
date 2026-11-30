"""Note 92 C10 (why a theory note takes so many rounds): the I3 review model (note 92 §2.3) with r = 2
independent reviewers per round (decision 2026-11-30, note 96), review until a round reports nothing (C1).
Prints the expected number of rounds, P(no defect accepted) and review+fix time (units of t_r) at the
measured point and with one lever moved at a time. Each lever is a parameter of I3:
  lam   non-defect findings per reviewer per round (each still prompts a fix, and the round fails)
  iota  defects made per item fixed
  d     a reviewer's detection
  D0    defects at the start (a note with fewer claims has fewer)
    rounds.py"""
import numpy as np
def run(d=0.35, lam=0.5, iota=0.55, D0=4.5/0.35, r=2, tf=0.3, N=40000, seed=1):
    rng=np.random.default_rng(seed); R=0; T=0.0; C=0; dr=1-(1-d)**r
    for _ in range(N):
        D=rng.poisson(D0); t=0.0; k=0
        for k in range(1,400):
            t+=r; f=rng.binomial(D,dr); n=rng.poisson(lam*r)
            if f+n==0: break
            D-=f; t+=tf*(f+n); D+=rng.binomial(f+n,iota)
        R+=k; T+=t; C+=(D==0)
    return R/N, C/N, T/N
base=dict()
cases=[("measured point (d 0.35, lam 0.5, iota 0.55, D0 12.9)",{}),
       ("lam 0.1",{'lam':0.1}),("lam 0",{'lam':0.0}),
       ("iota 0.25",{'iota':0.25}),("iota 0.1",{'iota':0.1}),
       ("D0 halved",{'D0':4.5/0.35/2}),
       ("lam 0.1, iota 0.25",{'lam':0.1,'iota':0.25}),
       ("lam 0.1, iota 0.25, D0 halved",{'lam':0.1,'iota':0.25,'D0':4.5/0.35/2}),
       ("d 0.5",{'d':0.5})]
for name,kw in cases:
    r,c,t=run(**kw); print(f"{name:48s} rounds {r:5.1f}  P correct {c:.2f}  time {t:6.1f}")
