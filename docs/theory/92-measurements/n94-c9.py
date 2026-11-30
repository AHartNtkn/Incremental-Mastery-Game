"""Note 94 §3: the I3 review model (note 92 §2.3) at the operating point of note 92 §4.2, under the status
quo F0 (author fixes, next full review checks) and F3 (the fix's diff and what it touches is checked, at
time t_d with detection d_f, until a diff check is clean, then the full review as before). Times in units
of t_r. Prints F0's time and accepted defects, and for each d_f the t_d/t_r at which F3's expected time
equals F0's (the time cut), with F3's accepted defects there. With M7's values, run
    n94-c9.py <d_f> <t_d/t_r> <lambda_d>
to get both options' time and accepted defects at the measured point (note 94 §1, Application)."""
import sys
import numpy as np
def run(policy, td=0.3, df=0.9, lamd=None, d=0.9, lam=0.5, iota=0.55, D0=5.0, tf=0.3, N=60000, seed=1):
    if lamd is None: lamd=lam*td                # a diff check's non-defect findings; M7 measures it
    rng=np.random.default_rng(seed); T=0.0; A=0
    for _ in range(N):
        D=rng.poisson(D0); t=0.0
        for _r in range(200):
            t+=1.0; f=rng.binomial(D,d); n=rng.poisson(lam)
            if f+n==0: break
            D-=f; new=rng.binomial(f+n,iota); t+=tf*(f+n)
            if policy=='F3':
                while True:
                    t+=td; g=rng.binomial(new,df); m=rng.poisson(lamd)
                    if g+m==0: break
                    new-=g; t+=tf*(g+m); new+=rng.binomial(g+m,iota)
            D+=new
        T+=t; A+=D
    return T/N, A/N
f0,a0=run('F0'); print(f"F0: time {f0:.2f} t_r, defects accepted {a0:.3f}")
if len(sys.argv)==4:
    df,td,ld=map(float,sys.argv[1:]); t,a=run('F3',td=td,df=df,lamd=ld)
    print(f"F3 at d_f {df}, t_d/t_r {td}, lambda_d {ld}: time {t:.2f} t_r, defects accepted {a:.3f}")
    print("F3 adopted" if t<=f0 and a<=a0 else "F0 stands (F3 is not at least as good on both terms)")
    sys.exit()
for df in (0.5,0.7,0.9):
    lo,hi=0.05,1.0
    for _ in range(9):
        mid=(lo+hi)/2; t,a=run('F3',td=mid,df=df,N=20000)
        lo,hi=(mid,hi) if t<f0 else (lo,mid)
    t,a=run('F3',td=lo,df=df,N=20000)
    print(f"d_f {df}: cut t_d/t_r = {lo:.2f} (F3 accepts {a:.3f} defects there)")
