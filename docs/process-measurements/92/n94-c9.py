"""Note 94 §3: the I3 review model (note 92 §2.3) at the operating point of note 92 §4.2, under the status
quo F0 (author fixes, next full review checks) and F3 (the fix's diff and what it touches is checked, at
time t_d with detection d_f, until a diff check is clean, then the full review as before). Times in units
of t_r. Prints F0's time and accepted defects, and for each d_f the t_d/t_r at which F3's expected time
equals F0's (the time cut), with F3's accepted defects there. With M7's values, run
    n94-c9.py <d_f> <t_d/t_r> <lambda_d>
to get both options' time and accepted defects at one point (descriptive; the decision uses --i1).
    n94-c9.py --i1 <d> <t_p> <lambda_d> <t_d/t_r> <d_f> [<d_f> ...]
prints I1 = P(no defect accepted) / (t_p + review and fix time) for F0 and F3 with E[D0] = 4.5/d (note 92
§4.2's d*E[D0] = 4.5), and so the d_f at which F3 overtakes F0 (review 4 of note 94)."""
import sys
import numpy as np
def run(policy, td=0.3, df=0.9, lamd=None, d=0.9, lam=0.5, iota=0.55, D0=5.0, tf=0.3, N=60000, seed=1):
    if lamd is None: lamd=lam*td                # a diff check's non-defect findings; M7 measures it
    rng=np.random.default_rng(seed); T=0.0; A=0; C=0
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
        T+=t; A+=D; C+=(D==0)
    run.correct=C/N
    return T/N, A/N
if '--i1' in sys.argv:
    v=[float(x) for x in sys.argv[sys.argv.index('--i1')+1:]]; d,tp,ld,td=v[:4]
    t0,_=run('F0',d=d,D0=4.5/d); c0=run.correct; i0=c0/(tp+t0)
    print(f"d {d}, t_p {tp}: F0 I1 {i0:.4f} (P correct {c0:.3f}, time {t0:.2f})")
    for df in v[4:]:
        t3,_=run('F3',d=d,D0=4.5/d,td=td,df=df,lamd=ld); c3=run.correct; i3=c3/(tp+t3)
        print(f"  F3 d_f {df}: I1 {i3:.4f} (P correct {c3:.3f}, time {t3:.2f}) -> {'F3' if i3>i0 else 'F0'}")
    sys.exit()
f0,a0=run('F0'); print(f"F0: time {f0:.2f} t_r, defects accepted {a0:.3f}")
if len(sys.argv)==4:
    df,td,ld=map(float,sys.argv[1:]); t,a=run('F3',td=td,df=df,lamd=ld)
    print(f"F3 at d_f {df}, t_d/t_r {td}, lambda_d {ld}: time {t:.2f} t_r, defects accepted {a:.3f}")
    print("(time and accepted defects only; the decision is on I1 across d: use --i1, note 94 §1)")
    sys.exit()
for df in (0.5,0.7,0.9):
    lo,hi=0.05,1.0
    for _ in range(9):
        mid=(lo+hi)/2; t,a=run('F3',td=mid,df=df,N=20000)
        lo,hi=(mid,hi) if t<f0 else (lo,mid)
    t,a=run('F3',td=lo,df=df,N=20000)
    print(f"d_f {df}: cut t_d/t_r = {lo:.2f} (F3 accepts {a:.3f} defects there)")
