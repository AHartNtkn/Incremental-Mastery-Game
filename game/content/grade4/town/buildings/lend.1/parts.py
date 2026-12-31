"""The pizzeria's shared shapes: round slabs, the pizzas and where they lie, and the baker's paddle."""
import math

H = 3.1                      # half the house's width
ROOF_Y, TOP = 1.45, 4.05      # where the pizzas on the roof lie
R = 1.2
PADDLE_Z = 6.18
CX, CY = -.3, 2.45            # the paddle's middle


def slab(k, mat, x, y, z, r, h, a0=0, a1=360, **kw):
    """A round slab lying flat, or a quarter of one from angle a0 to a1 (0 is right, 90 is away)."""
    if a1 - a0 >= 360:
        angles, edges = [i * math.pi / 12 for i in range(24)], ()
    else:
        p, q = math.radians(a0), math.radians(a1)
        angles = [p + (q - p) * i / 6 for i in range(7)]
        edges = ((math.sin(p), -math.cos(p), 0), (-math.sin(q), math.cos(q), 0))
    planes = [((math.cos(t), math.sin(t), 0), math.cos(t) * x + math.sin(t) * y + r) for t in angles]
    planes += [(n, n[0] * x + n[1] * y) for n in edges]
    k.poly(mat, planes + [((0, 0, -1), -z), ((0, 0, 1), z + h)], (x - r, y - r, z), (x + r, y + r, z + h), **kw)


def pizzas():
    """Each quarter of pizza in the picture, as (its corner x, y, z, its first angle). On the roof: a whole and two quarters.
    On the paddle: the whole and the one quarter taken away."""
    out = [(-1.4, ROOF_Y, TOP, q) for q in range(4)] + [(1.4 - .04, ROOF_Y, TOP, q) for q in (1, 2)]
    z = PADDLE_Z + .3
    out += [(CX - 1.25, CY, z, q) for q in range(4)] + [(CX + .4, CY - .6, z, 0)]
    return [(x, y, z, q * 90) for x, y, z, q in out]


def dough(k):
    for x, y, z, a in pizzas():
        kw = dict(no_shadow=True) if z > 5 else {}
        slab(k, "crust", x, y, z, R, .3, a, a + 90, **kw)
        m = math.radians(a + 45)
        inset = .17
        slab(k, "cheese", x + inset * (1 if math.cos(m) > 0 else -1), y + inset * (1 if math.sin(m) > 0 else -1), z + .1, R - .36, .28, a, a + 90, **kw)


def topping(k, mat, far, turn, size, lift):
    """A dab on every quarter, `far` of the way out and `turn` degrees from its first edge."""
    for x, y, z, a in pizzas():
        kw = dict(no_shadow=True) if z > 5 else {}
        m = math.radians(a + turn)
        slab(k, mat, x + R * far * math.cos(m), y + R * far * math.sin(m), z + .2, size, lift, **kw)


def paddle(k, mat, grow, z, h):
    """The baker's paddle: round at the far end, drawn in to the handle at the right."""
    left, mid, right, half = CX - 1.2, CX + 1.3, CX + 2.65, 1.28 + grow
    pts = [(left + half * math.cos(math.radians(t)), CY + half * math.sin(math.radians(t))) for t in range(90, 271, 15)]
    pts += [(mid, CY - half), (right + grow, CY - .4 - grow), (right + grow, CY + .4 + grow), (mid, CY + half)]
    planes = []
    for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
        l = math.hypot(bx - ax, by - ay)
        if l < 1e-6:
            continue
        n = ((by - ay) / l, (ax - bx) / l, 0)
        planes.append((n, n[0] * ax + n[1] * ay))
    k.poly(mat, planes + [((0, 0, -1), -z), ((0, 0, 1), z + h)], (left - half, CY - half, z), (right + grow, CY + half, z + h), no_shadow=True)
