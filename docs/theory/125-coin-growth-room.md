# 125. How much price growth per purchase keeps the reference's outcomes

**Status:** research (Claude, 2026-12-02); in progress. Governs: design Part D item 3: the size of g in coin rule II.19. Update this line and the index row when it becomes a rule (CLAUDE.md, "How to settle an open question" step 4).

**The question.** Rule II.19 of the [123–124 answer](archive/123-124-consolidated-answer.md)
prices level ℓ at θ·g^U·b_ℓ after U paid upgrades, with b_ℓ Rule S's price,
and keeps every action and time of the reference (and of its traces with a
puzzle omitted). Built on grade 4 (`game/content/grade4/coin-schedule.json`),
it gives θ ≈ 1 − 2·10⁻⁶ and g − 1 ≈ 3·10⁻¹⁰ over J = 3113 paid upgrades,
so the whole course raises prices by g^J − 1 ≈ 10⁻⁶. Anthony's "each
subsequent upgrade exponentially more expensive based on what's already
purchased" is met in form and invisible in play. Is that the construction's
choice of base, or does exact replay itself leave no room?

## 1. Exact replay leaves under 0.3% for any base

Fix g and let the base b_2 ≤ … ≤ b_12 be free (b_1 = 0; increasing keeps the
cheapest-first choices and the discount for new buildings). Replaying a
trace exactly is then linear in b (answer §10.1, II.12–II.13, with monument
payments M at their fixed prices):

- each paid purchase n at return j: Σ_{m ≤ n} g^m·b_{ℓ_m} ≤ E(j) − M(j);
- each stop at an unaffordable level ℓ*: Σ_{m < U} g^m·b_{ℓ_m} + g^U·b_{ℓ*} > E(j) − M(j);
- each stop at an unaffordable monument p: Σ_{m < U} g^m·b_{ℓ_m} > E(j) − M(j) − p.

E(j) is what the trace has earned before return j's purchases. Feasibility
of this LP in b, bisected on G = g^J, gives the largest total growth that
any base allows:

| Traces kept | Largest g^J | g − 1 per purchase |
|---|---|---|
| the reference alone | 1.0080 | 2.6·10⁻⁶ |
| the reference and its puzzle-omitted trace (rule (b)) | 1.0028 | 9.1·10⁻⁷ |

So no choice of base makes the growth visible while every action and time
of the reference is kept. The cause is that the reference stops each day
with its coins just short of the next price (median stop ratio 0.9957 over
168 stops); any growth that is not cancelled by the base moves a purchase
across a day boundary.

## 2. What follows

Exact replay is stronger than the design asks. Rules (a)–(c) and O1 bind
the reference's completion date, the omitted traces' failure to finish
within δ₊ = 7 days, and that some item is affordable at each return; they
do not bind each purchase's day. With those alone as constraints, the
room for g is not yet known. And rule (P) itself sets no size: the
123–124 answer §10.4 notes that "P as stated gives no numerical lower bound
on the size of its geometric increase". The size of g is therefore a
question of what (P) is for (as q is for topics: answer Part I), and the
next step is to derive that from the goals before posing it.

## Appendix: the computation

Export the traces (run in `game/`):

```ts
import { readFileSync, writeFileSync } from "node:fs";
import { referenceRun } from "../src/core/coin-schedule";
import { COIN_RETURN_DAYS } from "../src/core/constants.generated";
const s = JSON.parse(readFileSync("content/grade4/coin-schedule.json","utf8"));
const ref = JSON.parse(readFileSync("content/grade4/reference.json","utf8")).path;
const L = s.levels.length;
const traces = [s.bonuses, ...Object.keys(s.bonuses).map((p) => ({ ...s.bonuses, [p]: 0 }))];
const fixed = { prices: s.levels.map((l: any) => l.price), monuments: s.monuments };
const out = traces.map((b) => {
  const r = referenceRun(ref, s.k, b, s.spacing, L, { lenient: true, fixed });
  return { purchases: r.purchases.map((p) => ({ t: p.t, level: p.level, mon: p.monument ? r.monumentAt[p.monument].price : undefined })),
    stops: r.stops, incomes: r.returns.map((x) => x.income), delta: COIN_RETURN_DAYS,  finish: r.finish };
});
writeFileSync(process.argv[2], JSON.stringify(out));
```

Then `python3 lp.py traces.json content/grade4/coin-schedule.json`:

```python
import json, math, numpy as np
from scipy.optimize import linprog
import sys
D=json.load(open(sys.argv[1]))
LMAX=12
def rows(tr, g):
    # returns constraints A b <= c for b = (b_2..b_12)
    inc=tr['incomes']; dl=tr['delta']
    E=[0.0]; 
    for y in inc: E.append(E[-1]+y*dl)
    A=[];c=[]
    coef=np.zeros(LMAX-1); M=0.0; U=0
    # purchases by return; stops by return order: we need stops interleaved; stops have U recorded
    stopsByU={}
    for s in tr['stops']: stopsByU.setdefault(s['U'],[]).append(s)
    # reconstruct E for stop: coins+spent+M = E_j  (Rule S ledger)
    for p in tr['purchases']:
        j=int(round(p['t']/dl))
        if p.get('mon') is not None:
            M+=p['mon']; A.append(coef.copy()); c.append(E[j]-M); continue
        l=p['level']
        if l==1: continue
        coef[l-2]+=g**U; U+=1
        A.append(coef.copy()); c.append(E[j]-M)
    # stops: need coef at U: recompute prefix coefs
    pref=[np.zeros(LMAX-1)]; levels=[p['level'] for p in tr['purchases'] if p.get('level',1)>1]
    for i,l in enumerate(levels):
        v=pref[-1].copy(); v[l-2]+=g**i; pref.append(v)
    for s in tr['stops']:
        U=s['U']; Eminus = s['coins']+s['spent']   # = E - M at the stop
        v=pref[U].copy()
        if 'level' in s and s['level'] is not None:
            l=s['lv']
            v[l-2]+=g**U
            A.append(-v); c.append(-(Eminus)*(1+1e-9))
        else:
            A.append(-v); c.append(-(Eminus-s['monument'])*(1+1e-9) if Eminus-s['monument']>0 else 0)
    return A,c
S=json.load(open(sys.argv[2]))
P=[l['price'] for l in S['levels']]
for tr in D:
    for s in tr['stops']:
        if s.get('level') is not None: s['lv']=P.index(s['level'])+1
def feasible(g, traces=D):
    A=[];c=[]
    for tr in traces:
        a,b=rows(tr,g); A+=a; c+=b
    for l in range(LMAX-2):
        v=np.zeros(LMAX-1); v[l]=1; v[l+1]=-1; A.append(v); c.append(0)
    A=np.array(A); c=np.array(c)
    # scale columns
    r=linprog(np.zeros(LMAX-1),A_ub=A,b_ub=c,bounds=[(0,None)]*(LMAX-1),method='highs')
    return r.status==0, (r.x if r.status==0 else None)
J=S['inflation']['J']
print("g=1 (Rule S base):", feasible(1.0)[0])
for G in [1+1e-6,1.0001,1.001,1.01,1.1,2,10]:
    g=G**(1/J); ok,x=feasible(g); print(G, ok, None if x is None else np.round(x,1))
lo,hi=math.log(1.001),math.log(1.01)
for _ in range(30):
    m=(lo+hi)/2
    if feasible(math.exp(m/J))[0]: lo=m
    else: hi=m
print("max total growth g^J over the course:", math.exp(lo), " per purchase g-1:", math.exp(lo/J)-1)
print("reference only:", end=" ")
lo,hi=math.log(1.001),math.log(2)
for _ in range(30):
    m=(lo+hi)/2
    if feasible(math.exp(m/J),D[:1])[0]: lo=m
    else: hi=m
print(math.exp(lo))
```
