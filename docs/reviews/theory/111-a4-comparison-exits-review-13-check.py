#!/usr/bin/env python3
"""Reproduce the computations and quotes of theory review 13 of note 111 (round 7, reader A).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-13-check.py [commit]

Reads git objects only (default commit 564781a7: notes 111 and 109 at the end of round 7).
Implements round 7's cases on finite tables (readings are pairs (f, m): f the open facts' value,
m a measured input; no infinite family). An answer has an act when case 2 or 3 holds on the
readings it leaves; a two-cell split passes when both cells have an act; several passing splits
must give equal values at every reading, else case 7. Splits are contiguous cuts of the fact's
ordered values (mode "cut") or every bipartition of its values (mode "any", item 3). Prints:
  0. the tables of reviews 5 to 12 under round 7 (with what measuring m gives where case 4 fires);
  1. exhaustive and random searches: the case counts, the claim "the two acts differ", passing
     splits that disagree (B1), and case 7's claim that each value has an act or is undecided only
     across a measured input (B1);
  2. B1: among disagreeing splits, whether one ask's act profile dominates the other's;
  3. B3: how many positions change case between the two readings of "two-cell split";
  4. B2's family example and E3's tied restart;
  5. the quotes the findings rest on.
"""
import itertools, collections, random, re, subprocess, sys
C = sys.argv[1] if len(sys.argv) > 1 else "564781a7"
def show(path, c=C):
    return subprocess.run(["git", "show", f"{c}:{path}"], capture_output=True, text=True).stdout
def find(text, pat, width=300):
    m = re.search(pat, text, re.S)
    print("    NOT FOUND: " + pat if not m else "    ..." + text[m.start():m.end() + width].replace("\n", " ") + "...")
def ge(a,b): return all(p>=q for p,q in zip(a,b))
def at(X,Y,r):
    a,b=ge(X[r],Y[r]),ge(Y[r],X[r])
    return "eq" if a and b else "X" if a else "Y" if b else "to"
def kind(X,Y,rs):
    s={at(X,Y,r) for r in rs}
    if "to" in s: return "to"
    if "X" in s and "Y" in s: return "unsep"
    return "Xdom" if "X" in s else "Ydom" if "Y" in s else "tie"
def base(T,rs,ex,S="S"):
    live=[k for k in T if k not in ex]
    if not live: return dict(case="1")
    dom={y for y in live for x in live if x!=y and kind(T[x],T[y],rs)=="Xdom"}
    classes=[]
    for k in [k for k in live if k not in dom]:
        for c in classes:
            if kind(T[c[0]],T[k],rs)=="tie": c.append(k); break
        else: classes.append([k])
    s_out = S in ex or S in dom
    if S in ex: cs=classes
    elif s_out: cs=[c for c in classes if kind(T[c[0]],T[S],rs)=="Xdom"]
    else: cs=[]
    o=dict(classes=classes,S_out=s_out,C_S=cs,live=live,dom=dom)
    if len(classes)==1 and len(classes[0])==1: o.update(case="2",act=tuple(classes[0]))
    elif s_out and len(cs)==1: o.update(case="3",act=tuple(cs[0]))
    else: o["case"]=None
    return o
def six_pos(T,rs,ex,S="S"):
    o=base(T,rs,ex,S)
    if o["case"]: return False
    cl=o["classes"]
    if not o["S_out"]:
        if len(cl)==1 and len(cl[0])>1: return True
        return any(kind(T[a[0]],T[b[0]],rs)=="to" for a,b in itertools.combinations(cl,2))
    return any(kind(T[a[0]],T[b[0]],rs)=="to" for a,b in itertools.combinations(o["C_S"],2))
def fvals(T,S="S"): return sorted({r[0] for r in T[S]})
def rds(T,vals,S="S"): return [r for r in T[S] if r[0] in vals]
def splits(T,mode="cut",S="S"):
    fv=fvals(T,S)
    if mode=="cut":
        for i in range(1,len(fv)): yield fv[:i],fv[i:]
    else:
        for k in range(1,len(fv)):
            for c in itertools.combinations(fv,k):
                if fv[0] in c: yield list(c),[v for v in fv if v not in c]
def act(T,vals,ex,S="S"):
    o=base(T,rds(T,vals,S),ex,S); return o.get("act") if o["case"] in("2","3") else None
def matters(T,ex,S="S"):
    rs=list(T[S]); o=base(T,rs,ex,S); rem=[k for k in o["live"] if k not in o["dom"]]
    ms={r[1] for r in rs}
    if len(ms)<2: return False
    for x,y in itertools.combinations(rem,2):
        for r1 in rs:
            for r2 in rs:
                if r1[0]==r2[0] and r1[1]!=r2[1] and at(T[x],T[y],r1)!=at(T[x],T[y],r2): return True
    return False
def analyse(T,ex=(),S="S",mode="cut",measurable=True):
    rs=list(T[S]); o=base(T,rs,ex,S)
    if o["case"]=="1": return dict(case="1")
    if o["case"]: return dict(case=o["case"],act=o["act"])
    if measurable and matters(T,ex,S): return dict(case="4")
    passing=[]
    for a,b in splits(T,mode,S):
        xa,xb=act(T,a,ex,S),act(T,b,ex,S)
        if xa and xb: passing.append(((tuple(a),xa),(tuple(b),xb)))
    if passing:
        def actat(sp,r):
            for cell,x in sp:
                if r[0] in cell: return T[x[0]][r]
        agree=all(actat(p,r)==actat(q,r) for p,q in itertools.combinations(passing,2) for r in rs)
        return dict(case="5" if agree else "7", passing=passing, agree=agree)
    if any(six_pos(T,rds(T,[v],S),ex,S) for v in fvals(T,S)): return dict(case="6")
    return dict(case="7",passing=[])
def t(d,R): return {k:dict(zip(R,v)) for k,v in d.items()}

print('0. Earlier tables under round 7')
F2=[(0,0),(1,0)]; F3=[(0,0),(1,0),(2,0)]; P4=[(1,1),(1,2),(2,1),(2,2)]; RP=[(0,0),(0,1),(1,0),(1,1)]
N2d=t({"S":[(0.5,0.5)]*2,"A":[(3,3),(1,1)],"B":[(1,1),(3,3)],"D":[(4,0)]*2},F2)
tabs=[
("r5 2a",t({"S":[(0,),(0,)],"A":[(2,),(1,)],"B":[(1,),(2,)],"D":[(3,),(-1,)]},F2),(),"5 (note)"),
("r5 2b",t({"S":[(0,0)]*2,"A":[(2,2),(1,1)],"B":[(1,1),(2,2)],"D":[(3,-1),(3,-1)]},F2),(),"?"),
("r6 B2 S excl 3 classes",t({"S":[(9,)]*3,"A":[(3,),(2,),(1,)],"B":[(1,),(3,),(2,)],"D":[(2,),(1,),(3,)]},F3),("S",),"?"),
("r6 B1 placement",{"S":{(0,0):(0,0)},"X":{(0,0):(2,0)},"Y":{(0,0):(0,2)}},(),"?"),
("r6 B1 restart X as S",{"S":{(0,0):(2,0)},"Y":{(0,0):(0,2)}},(),"6"),
("r6 B3 all excl",{"S":{(0,0):(0,0)},"X":{(0,0):(2,0)},"Y":{(0,0):(0,2)}},("S","X","Y"),"1"),
("r7 T1",t({"S":[(0,0)]*2,"A":[(3,3),(1,1)],"B":[(1,1),(3,3)],"D":[(2,2),(4,-1)]},F2),(),"?"),
("r7 T2",t({"S":[(0,0)]*2,"A":[(3,3),(1,1)],"B":[(1,1),(3,3)],"D":[(4,4),(-1,-1)],"E":[(5,0),(-1,-1)]},F2),(),"?"),
("r8 2a",t({"S":[(0,0)]*2,"A":[(2,2),(1,1)],"B":[(1,1),(2,2)],"D":[(0.5,0.5),(3,-1)]},F2),(),"?"),
("r8 2b",t({"S":[(0,0)]*2,"A":[(2,2),(1,1)],"B":[(1,1),(2,2)],"D":[(3,3),(3,-1)]},F2),(),"?"),
("r9 N1 S out",t({"S":[(0,)]*4,"A":[(2,),(1,),(1,),(2,)],"B":[(1,),(2,),(2,),(1,)]},P4),(),"4"),
("r9 N1 S=A in",t({"S":[(2,),(1,),(1,),(2,)],"B":[(1,),(2,),(2,),(1,)]},P4),(),"4"),
("r9 N2 S dominated",N2d,(),"5"),
("r9 N2 S excluded",N2d,("S",),"6"),
("r10 U1",t({"S":[(2,2),(1,1)],"B":[(1,1),(2,2)],"D":[(0.5,0.5),(3,-1)]},F2),(),"5"),
("r10 U2",t({"S":[(2,2),(1,1)],"B":[(1,1),(3,3)],"D":[(1.5,1.5),(2,2)]},F2),(),"5"),
("r10 B1 correlated",t({"S":[(0,0)]*2,"A":[(0,0),(0,1)],"B":[(0,1),(0,0)]},[(0,0),(1,1)]),(),"?"),
("n105 r20 S,D,E",t({"S":[(1,0)],"D":[(2,1)],"E":[(0,3)]},[(0,0)]),(),"3"),
("n105 r20 restart",t({"S":[(2,1)],"E":[(0,3)],"S0":[(1,0)]},[(0,0)]),(),"6"),
("r11 V1",t({"S":[(2,2),(1,1)],"B":[(1,1),(2,2)],"D":[(3,0),(3,1.5)]},F2),(),"6"),
("r11 X1",t({"S":[(1,1)]*2,"A":[(3,3),(2,2)],"B":[(2,2),(3,3)],"D":[(4,2),(0,0)]},F2),(),"6"),
("r11 W1",t({"S":[(3,),(3,),(0,)],"B":[(2,),(1,),(5,)],"D":[(1,),(2,),(5,)]},F3),(),"5"),
("r11 B2 ex (unmeasurable)",t({"S":[(1,),(0,),(0,),(0,)],"A":[(0,),(0,),(0,),(1,)]},RP),(),"5"),
("r12 W1",t({"S":[(1,),(1,)],"B":[(2,),(0,)],"D":[(0,),(2,)]},F2),(),"5"),
("r12 W2",t({"S":[(1,),(1,)],"X":[(3,),(1,)],"Y":[(0,),(3,)],"Z":[(1,),(2,)]},F2),(),"5"),
("r12 W3",t({"S":[(1,),(1,),(1,)],"B":[(2,),(0,),(1,)],"D":[(2,),(1,),(0,)]},F3),(),"5"),
("r12 B1 S-in",t({"S":[(0,0),(0,1)],"B":[(0,1),(0,0)],"D":[(1,0),(1,0)],"A":[(-1,-1),(-1,-1)]},F2),(),"?"),
]
for name,T,ex,want in tabs:
    meas = not name.endswith("(unmeasurable)")
    r=analyse(T,ex,measurable=meas)
    extra=""
    if r["case"] in("5","7") and r.get("passing"): extra=" splits="+str([[ (c,x) for c,x in p] for p in r["passing"]])
    if r["case"]=="4":
        r2=analyse(T,ex,measurable=False); extra=f" | unmeasurable: {r2['case']} {r2.get('passing','')}"
        for m in sorted({x[1] for x in T['S']}):
            Tm={k:{rr:v[rr] for rr in v if rr[1]==m} for k,v in T.items()}
            rm=analyse(Tm,ex); extra+=f" | m={m}: {rm['case']} {rm.get('passing','')}"
    print(f"  {name}: case {r['case']} (note 111 or its review: {want}; ? = not stated) {r.get('act','')}{extra}")

print("\n1. Searches (no measured input, so case 4 never fires)")
F3 = [(0, 0), (1, 0), (2, 0)]
F2 = [(0, 0), (1, 0)]
def prof(T, p, rs):
    return [next(T[x[0]][r] for cell, x in p if r[0] in cell) for r in rs]
def pdom(a, b):
    return all(ge(x, y) for x, y in zip(a, b)) and a != b
def run(label, tables):
    c = collections.Counter(); ex1 = {}
    for T, ex in tables:
        r = analyse(T, ex, measurable=False)
        c[r["case"]] += 1
        rs = list(T["S"])
        if r["case"] == "5":
            for p in r["passing"]:
                (c1, x1), (c2, x2) = p
                if set(x1) & set(x2) or all(T[x1[0]][q] == T[x2[0]][q] for q in rs):
                    c["5 with equal acts on both cells"] += 1
        if r["case"] == "7":
            bad = [v for v in fvals(T) if not act(T, [v], ex) and six_pos(T, rds(T, [v]), ex)]
            if r.get("passing"):
                c["7 by disagreeing splits"] += 1
                P = [prof(T, p, rs) for p in r["passing"]]
                und = [i for i in range(len(P)) if not any(pdom(P[j], P[i]) for j in range(len(P)) if j != i)]
                k = "  of which one ask's acts dominate the others'" if len({tuple(P[i]) for i in und}) == 1 else "  of which the asks are traded off"
                c[k] += 1
                ex1.setdefault(k, (T, ex, r["passing"], P))
                if bad:
                    c["  of which a value is a case-6 position"] += 1
                    ex1.setdefault("six", (T, ex, r["passing"], bad))
            elif bad:
                c["7 (no split) with a case-6 value (should be 0)"] += 1
    print(f"  {label}:")
    for k, v in c.items():
        print(f"    {k}: {v}")
    return ex1
tabs1 = [({n: dict(zip(F3, cc)) for n, cc in zip("SBD", combo)}, ex)
         for combo in itertools.product(itertools.product([(a,) for a in range(3)], repeat=3), repeat=3)
         for ex in ((), ("S",))]
e1 = run("exhaustive S, B, D; one coordinate, values 0..2; fact values f0 < f1 < f2; S feasible or excluded", tabs1)
tabs2 = [({n: dict(zip(F2, cc)) for n, cc in zip("SBD", combo)}, ex)
         for combo in itertools.product(itertools.product([(a, b) for a in range(3) for b in range(3)], repeat=2), repeat=3)
         for ex in ((), ("S",))]
run("exhaustive S, B, D; two coordinates, values 0..2; two fact values", tabs2)
random.seed(7)
tabs3 = []
for _ in range(300000):
    n = random.choice([3, 4])
    tabs3.append(({k: {r: (random.randint(0, 2), random.randint(0, 2)) for r in F3} for k in "SABD"[:n]}, random.choice([(), ("S",)])))
e3 = run("random 300,000: 3 or 4 options, two coordinates, values 0..2, three fact values", tabs3)

print("\n2. B1 examples")
for k, v in list(e1.items()) + list(e3.items()):
    T, ex, p, extra = v
    print(f"  [{k.strip()}] {'; '.join(f'{o}=' + ', '.join(str(T[o][r]) for r in T[o]) for o in T)} excluded={ex}")
    print(f"    splits and acts: {p}; {'profiles' if k != 'six' else 'case-6 values'} {extra}")

print("\n3. B3: positions whose case depends on which bipartitions count as two-cell splits")
c = collections.Counter(); exm = None
for T, ex in tabs1:
    a = analyse(T, ex, measurable=False)["case"]; b = analyse(T, ex, mode="any", measurable=False)["case"]
    if a != b:
        c[(a, b)] += 1; exm = exm or T
print("  (contiguous cuts, any bipartition):", dict(c), "of", len(tabs1))
T = t({"S": [(1,), (0,), (1,)], "B": [(0,), (2,), (0,)]}, F3)
print("  S = 1, 0, 1; B = 0, 2, 0: cuts", analyse(T, measurable=False)["case"], "| any", analyse(T, mode="any", measurable=False))
R = [((0, 0), 0), ((0, 1), 0), ((1, 0), 0), ((1, 1), 0)]
T = t({"S": [(1,)] * 4, "B": [(0,), (0,), (0,), (2,)]}, R)
fv = fvals(T)
for name, cell in (("P", [v for v in fv if v[0] == 1]), ("Q", [v for v in fv if v[1] == 1])):
    rest = [v for v in fv if v not in cell]
    print(f"  two propositions P, Q; S = 1 everywhere, B = 2 iff P and Q: split on {name} alone, acts",
          act(T, cell, ()), act(T, rest, ()))
print("  P and Q conjoined:", analyse(T, mode="any", measurable=False)["passing"])

print("\n4. Case 4 on review 10's correlated table, and E3's tied restart")
T = t({"S": [(0, 0)] * 2, "A": [(0, 0), (0, 1)], "B": [(0, 1), (0, 0)]}, [(0, 0), (1, 1)])
print("  r10 B1 (readings (f0, m0), (f1, m1)): round 7 case", analyse(T)["case"], "; measuring m alone fixes the fact")
T = t({"S": [(1,), (1,)], "X": [(2,), (2,)], "Y": [(2,), (2,)], "Z": [(3,), (0,)], "W": [(0,), (3,)]}, F2)
print("  S = 1, 1; X = Y = 2, 2; Z = 3, 0; W = 0, 3:", analyse(T))
T2 = {"S": T["X"], "Y": T["Y"], "Z": T["Z"], "W": T["W"], "S0": T["S"]}
print("  restart with X as S:", analyse(T2))

print("\n5. Quotes")
n111 = show("docs/theory/111-a4-comparison-exits-resolution.md")
n109 = show("docs/theory/109-held-status-quo-resolution.md")
n105 = show("docs/theory/105-usable-answers-resolution.md")
n103 = show("docs/theory/103-rounds-per-note-resolution.md")
find(n111, r"Where several splits pass, they give acts equal", 260)
find(n111, r"7\. \*\*Held\.\*\* Otherwise", 520)
find(n111, r"\*\*Case 7\*\* holds what one unknown cannot carry", 160)
find(n111, r"A \*\*two-cell split\*\*", 160)
find(n105, r"An ask has \*\*one unknown\*\*\. Several facts", 200)
find(n111, r"Note 105 R4 already limits an ask to one unknown", 160)
find(n111, r"4\. \*\*A2's exit, measure\.\*\*", 200)
find(n111, r"and its records against outside options in both directions, as conditions on its parameters, each stated", 200)
find(n111, r"Exclusions\.\*\* Each option is checked", 300)
find(n105, r"Where A4 leaves more than one comparison unseparated, the construction stops", 120)
find(n105, r"It does limit an ask to one unknown \(R4\)", 160)
find(n105, r"A5's, for more than one unseparated comparison", 40)
find(n111, r"\*\*Note 105 R4 is amended\*\*", 900)
find(n111, r"Which member is not decided by it", 200)
find(n109, r"where no two-cell question has an act on each cell", 120)
find(n111, r"Review 11's B2 example", 120)
find(n103, r"\*\*R3 \(measurements M14 and M15\)\.\*\*", 300)
