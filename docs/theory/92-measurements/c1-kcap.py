"""Note 92 §4.2: the exact Markov chain of the I3 review model under a cap of K review rounds (K = None is the
status quo, review until a round is clean). J(K, lam, d, iota, mu0, cp, cr, cf) returns (expected correct parts
accepted, expected time). Run with no argument for §4.2's table at d = 0.9; with --d 0.5 0.7 for the recheck at
lower detection (M7, note 94 §1)."""
import math, itertools
from functools import lru_cache
def pois(l,n): return math.exp(-l)*l**n/math.factorial(n)
def binom(n,k,p): return math.comb(n,k)*p**k*(1-p)**(n-k)
DMAX=40; NMAX=25
def J(K, lam, d, io, mu0, cp, cr, cf):
    # returns P(correct at acceptance), E[effort]
    dist={D:pois(mu0,D) for D in range(DMAX)}
    pc=0.0; eff=cp; k=0
    while dist and k< (K if K else 400):
        k+=1; nd={}
        for D,pD in dist.items():
            if pD<1e-12: continue
            eff+=pD*cr
            for X in range(D+1):
                px=binom(D,X,d)
                if px<1e-12: continue
                for N in range(NMAX):
                    pn=pois(lam,N)
                    if pn<1e-12: continue
                    p=pD*px*pn; M=X+N
                    if M==0:
                        if D==0: pc+=p
                        continue
                    eff+=p*cf*M
                    for I in range(M+1):
                        pi=binom(M,I,io)
                        if pi<1e-12: continue
                        D2=min(D-X+I,DMAX-1); nd[D2]=nd.get(D2,0)+p*pi
        dist=nd
    if K and dist:  # accept after K rounds
        pc+=dist.get(0,0)
    return pc, eff
import sys
ds=[float(x) for x in sys.argv[sys.argv.index('--d')+1:]] if '--d' in sys.argv else [0.9]
for d in ds:
  for cp in (3,10,30):
    for io in ((0.5,0.58) if d==0.9 else (0.55,)):
      row=[]
      for K in (1,2,3,4,6,None):
        pc,e=J(K,0.5,d,io,4.5/0.9,cp=cp,cr=1,cf=0.3)
        row.append(f"{'inf' if K is None else K}:{pc/e:.4f}")
      print(f"d={d} tp={cp} iota={io}"," ".join(row))
