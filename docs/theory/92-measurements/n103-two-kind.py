"""Note 103 §3: the I3 model with defects on the question (D) and side/citation items (N) kept apart,
two readers per round at d = 0.6, review until a round is clean. run() is review 1's (reader B) of note 103.
A defect fix makes a defect w.p. a and a side item w.p. b; a side fix makes c and e. A0 uses the measured
c, e (review 2 of note 103: least-squares split by the class of the item fixed; the one-class-round rates of
note 98 are kept as a bound); A1 (side claims deleted, labels corrected in place) sets c = e = 0. Prints rounds, P(no defect on the
question accepted), time (t_r), and I1 = P / (t_p + time) for t_p = 3, 10, 30, and c*: the later cost of an
accepted defect (note 92 §2.1's I1 = P / (t_p + time + (1 - P) c), M3) above which A0's I1 exceeds A1's
(review 4 of note 103, G1). Then c* at t_p 30 as the side-fix defect rate s (c here) varies over what M13
allows (review 5, H1)."""
import numpy as np
def run(D0, N0, a, b, c, e, d=0.6, r=2, tf=0.3, N=40000, seed=1):
    """rounds.py's run() with defects (D) and side/citation items (M) kept apart:
    a defect fix makes a defect w.p. a and a side item w.p. b; a side fix makes c and e."""
    rng = np.random.default_rng(seed); dr = 1 - (1 - d) ** r; R = T = C = 0
    for _ in range(N):
        Dd = rng.poisson(D0); M = rng.poisson(N0); t = 0
        for k in range(1, 400):
            t += r; fd = rng.binomial(Dd, dr); fn = rng.binomial(M, dr)
            if fd + fn == 0:
                break
            Dd -= fd; M -= fn; t += tf * (fd + fn)
            Dd += rng.binomial(fd, a) + rng.binomial(fn, c); M += rng.binomial(fd, b) + rng.binomial(fn, e)
        R += k; T += t; C += (Dd == 0)
    return round(R / N, 1), round(C / N, 3), round(T / N, 1)

for lab,(a,b,c,e) in [("pooled 97-101",(0.53,0.42,0.05,0.22)),("notes 98+101",(0.78,0.64,0.03,0.16)),("note 98 one-class rounds (bound)",(0.875,1.0,0.0,0.5))]:
    for D0,N0 in [(2,1),(4,1),(2,3)]:
        A0=run(D0,N0,a,b,c,e); A1=run(D0,N0,a,b,0,0)
        print(f"{lab} D0 {D0} N0 {N0}: A0 {A0} A1 {A1} | I1 x1e-4 "+" ".join(f"tp{tp}: {1e4*A0[1]/(tp+A0[2]):.0f}->{1e4*A1[1]/(tp+A1[2]):.0f}" for tp in (3,10,30))
              +" | c* "+" / ".join(f"{(A1[1]*(tp+A0[2])-A0[1]*(tp+A1[2]))/(A0[1]-A1[1]):.1f}" for tp in (3,10,30)))

print("c* at t_p 30 by s (rate a side fix makes a defect), other rates as measured")
for lab,(a,b,c,e) in [("pooled 97-101",(0.53,0.42,0.05,0.22)),("notes 98+101",(0.78,0.64,0.03,0.16))]:
    for sv in (0.0,0.02,0.03,0.05):
        out=[]
        for D0,N0 in [(2,1),(4,1),(2,3)]:
            A0=run(D0,N0,a,b,sv,e); A1=run(D0,N0,a,b,0,0); tp=30
            out.append(f"{(A1[1]*(tp+A0[2])-A0[1]*(tp+A1[2]))/(A0[1]-A1[1]):.0f}" if A0[1]!=A1[1] else "tie")
        print(f"{lab} s {sv}: c* (D0,N0)=(2,1),(4,1),(2,3): "+" / ".join(out))
