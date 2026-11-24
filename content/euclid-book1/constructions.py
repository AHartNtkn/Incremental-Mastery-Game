"""Construction programs with exact branch semantics, replayed on fresh givens.

Implements note 15 §7.9 item 9: each circle-circle intersection records a
sign sigma = sign det(Q - P, X - P) for ordered centres P, Q, so the chosen
point is defined for every placement of the givens away from tangency.
Correctness is checked by replay on m fresh random givens, with
m = ceil(log(1/delta) / -log(1 - eps)) giving failure rate below eps at
confidence 1 - delta when no replay fails. Run from the repo root:
    python3 content/euclid-book1/constructions.py
"""
import math, random, pathlib

def cc(P, r1, Q, r2, sigma):
    dx, dy = Q[0] - P[0], Q[1] - P[1]; d = math.hypot(dx, dy)
    if d < 1e-12 or d > r1 + r2 or d < abs(r1 - r2): raise ValueError("circles do not meet")
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d); h = math.sqrt(max(0.0, r1 * r1 - a * a))
    if h < 1e-12: raise ValueError("tangent")
    mx, my = P[0] + a * dx / d, P[1] + a * dy / d
    for s in (1, -1):
        X = (mx - s * h * dy / d, my + s * h * dx / d)
        if math.copysign(1, dx * (X[1] - P[1]) - dy * (X[0] - P[0])) == sigma: return X
def ll(P, Q, R, S):
    d = (Q[0]-P[0])*(S[1]-R[1]) - (Q[1]-P[1])*(S[0]-R[0])
    if abs(d) < 1e-12: raise ValueError("parallel")
    t = ((R[0]-P[0])*(S[1]-R[1]) - (R[1]-P[1])*(S[0]-R[0])) / d
    return (P[0] + t*(Q[0]-P[0]), P[1] + t*(Q[1]-P[1]))
dist = lambda P, Q: math.hypot(P[0]-Q[0], P[1]-Q[1])
close = lambda x, y: abs(x - y) < 1e-7 * max(1.0, abs(x), abs(y))

# Each program: givens -> points, recorded as named steps; check -> bool.
def equilateral(g, sigma=+1):
    A, B = g["A"], g["B"]; r = dist(A, B)
    C = cc(A, r, B, r, sigma)                                   # circle A through B, circle B through A
    return dist(A, C), dist(B, C), r
def check_equilateral(g):
    a, b, c = equilateral(g); return close(a, c) and close(b, c)

def bisect_segment(g):
    A, B = g["A"], g["B"]; r = dist(A, B)
    C, D = cc(A, r, B, r, +1), cc(A, r, B, r, -1)               # both intersections, by sign
    return ll(A, B, C, D)
def check_bisect(g):
    M = bisect_segment(g); A, B = g["A"], g["B"]
    return close(dist(A, M), dist(B, M)) and close(dist(A, M) + dist(M, B), dist(A, B))

def perpendicular_at_point(g):                                   # point A on line PQ
    P, Q, A = g["P"], g["Q"], g["A"]
    r = 0.5 * min(dist(A, P), dist(A, Q))
    ux, uy = (Q[0]-P[0]) / dist(P, Q), (Q[1]-P[1]) / dist(P, Q)
    D, E = (A[0] - r*ux, A[1] - r*uy), (A[0] + r*ux, A[1] + r*uy)   # cut off equal lengths (tool.cut)
    F = cc(D, dist(D, E), E, dist(D, E), +1)                     # apex of equilateral triangle on DE
    return F
def check_perp(g):
    P, Q, A = g["P"], g["Q"], g["A"]; F = perpendicular_at_point(g)
    return abs((F[0]-A[0])*(Q[0]-P[0]) + (F[1]-A[1])*(Q[1]-P[1])) < 1e-7 * dist(F, A) * dist(P, Q)

def same_side_bisect(g):                                         # looks wrong, is valid: two equal-radius pairs, same side
    A, B = g["A"], g["B"]; r = dist(A, B)
    C = cc(A, r, B, r, +1); D = cc(A, 0.9 * r, B, 0.9 * r, +1)
    M = ll(A, B, C, D); return close(dist(A, M), dist(B, M))
def unequal_radii_bisect(g):                                     # a real error: radii differ, works only by coincidence
    A, B = g["A"], g["B"]; r = dist(A, B)
    C = cc(A, r, B, 0.8 * r, +1); D = cc(A, r, B, 0.8 * r, -1)
    M = ll(A, B, C, D); return close(dist(A, M), dist(B, M))

def rand_pt(rng): return (rng.uniform(-100, 100), rng.uniform(-100, 100))
def givens_AB(rng):
    while True:
        A, B = rand_pt(rng), rand_pt(rng)
        if dist(A, B) > 1: return {"A": A, "B": B}
def givens_line_point(rng):
    while True:
        P, Q = rand_pt(rng), rand_pt(rng)
        if dist(P, Q) > 1:
            t = rng.uniform(0.1, 0.9); return {"P": P, "Q": Q, "A": (P[0]+t*(Q[0]-P[0]), P[1]+t*(Q[1]-P[1]))}

eps, delta = 0.001, 0.001
m = math.ceil(math.log(1 / delta) / -math.log(1 - eps))
rng = random.Random(1)
cases = [("equilateral on a segment", check_equilateral, givens_AB),
         ("bisect a segment", check_bisect, givens_AB),
         ("perpendicular at a point on a line", check_perp, givens_line_point),
         ("bisect with two same-side intersections (unusual but valid)", same_side_bisect, givens_AB),
         ("bisect with unequal radii (invalid)", unequal_radii_bisect, givens_AB)]
out = ["# Construction replay report", "", f"Replays per construction m = {m} (failure rate < {eps} at confidence {1-delta} if none fail).", "",
       "| construction | failures | verdict |", "|---|---:|---|"]
for name, chk, gen in cases:
    fails = 0
    for _ in range(m):
        try: ok = chk(gen(rng))
        except ValueError: ok = False
        fails += not ok
    out.append(f"| {name} | {fails} | {'certified at ε' if fails == 0 else 'rejected'} |")
pathlib.Path(__file__).with_name("constructions_report.md").write_text("\n".join(out) + "\n")
print("\n".join(out))
