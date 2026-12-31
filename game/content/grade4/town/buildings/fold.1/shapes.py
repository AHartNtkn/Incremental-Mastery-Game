"""The fold house's measures, and flat shapes on either half of its paper: s runs out from the crease, z up, and `out`
lifts a shape off the face so that it lies over whatever is painted lower."""
import math

A = math.radians(24)         # how far each half comes forward from the crease
YC = 2.6                     # the crease
W, H, M = 3.4, 7.0, .38      # each half's width and height, and its white margin
EDGE = W - M                 # where the picture ends
SIDE = EDGE - .55            # where the sea ends and the weeds begin
LOW, HIGH = 1.35, H - 1.2    # where the sand ends and the waves begin
FISH = (1.2, 4.35)          # the middle of each fish
PORT = (1.75, 2.3, .66)     # each window
# the half turned from the sun is a little darker, but its fish and sun must still look like the other's
LIT = {"orange": "#ffa94a", "yellow": "#ffe680", "pink": "#ffb6c0", "red": "#f0605a"}


def leaf(k, mat, side, pts, out=0.0, thick=.2, **kw):
    """A convex flat shape on the face of one half, its corners (s, z)."""
    c, s = math.cos(A), math.sin(A)
    u, n = (side * c, -s, 0), (-side * s, -c, 0)
    d0 = n[1] * YC + out
    if sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1])) < 0:
        pts = pts[::-1]
    planes = [(n, d0), (tuple(-a for a in n), -(d0 - thick))]
    for (s0, z0), (s1, z1) in zip(pts, pts[1:] + pts[:1]):
        length = math.hypot(s1 - s0, z1 - z0)
        a, b = (z1 - z0) / length, -(s1 - s0) / length
        planes.append(((a * u[0], a * u[1], b), a * s0 + b * z0 + a * u[1] * YC))
    xs, ys, zs = [side * p[0] * c for p in pts], [YC - p[0] * s for p in pts], [p[1] for p in pts]
    if side < 0 and mat in LIT:
        kw.setdefault("colour", LIT[mat])
    k.poly(mat, planes, (min(xs) - .3, min(ys) - .5, min(zs)), (max(xs) + .3, max(ys) + .5, max(zs)), **kw)


def rect(k, mat, side, s0, z0, s1, z1, out=0.0, **kw):
    leaf(k, mat, side, [(s0, z0), (s1, z0), (s1, z1), (s0, z1)], out, **kw)


def oval(k, mat, side, s, z, rs, rz, out, n=20, **kw):
    leaf(k, mat, side, [(s + rs * math.cos(2 * math.pi * i / n), z + rz * math.sin(2 * math.pi * i / n)) for i in range(n)], out, **kw)


def tail(k, mat, side, out):
    s, z = FISH
    leaf(k, mat, side, [(s + .6, z), (SIDE - .06, z + 1.0), (SIDE - .06, z - 1.0)], out)


def topfin(k, mat, side, out):
    s, z = FISH
    leaf(k, mat, side, [(s - .2, z + .95), (s + .75, z + 1.38), (s + .6, z + .6)], out, thick=.05)


def window(k, side, rim, out):
    s, z, r = PORT
    oval(k, rim, side, s, z, r, r, out)
    oval(k, "window", side, s, z, r - .18, r - .18, out + .05)
    rect(k, rim, side, s - .06, z - r + .1, s + .06, z + r - .1, out + .1)
    rect(k, rim, side, s - r + .1, z - .06, s + r - .1, z + .06, out + .1)


def porch(k, roof, lift=0.0):
    """The doorway set in the crease; its roof is all that ever changes."""
    k.box("white", 0, 1.15, 0, 1.8, .5, 2.15)
    k.gable(roof, 0, 1.0 - lift, 2.15 + lift, 2.2, .65, .7, ridge="y")
