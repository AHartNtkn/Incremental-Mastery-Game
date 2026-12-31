"""What must be added: a toy arch of ten blocks with six set, and a hot-air balloon holding the four that are missing."""
import math

SPRING, IN, OUT = 1.3, 2.55, 4.2
STANDING, HANGING = (0, 1, 2, 7, 8, 9), (3, 4, 5, 6)
# The two paints, the same from either end of the arch.
YELLOW, RED = (0, 2, 4, 5, 7, 9), (1, 3, 6, 8)


def wedge(k, mat, mid, half, r0, r1, cz, y, d, **kw):
    """A piece of a ring about (0, cz), `half` either side of the angle `mid` (radians), from radius r0 to r1."""
    a, b = mid - half, mid + half

    def plane(nx, nz, dist):
        return ((nx, 0, nz), dist + nz * cz)
    planes = [plane(math.sin(a), -math.cos(a), 0), plane(-math.sin(b), math.cos(b), 0),
              plane(math.cos(mid), math.sin(mid), r1 * math.cos(half)), plane(-math.cos(mid), -math.sin(mid), -r0 * math.cos(half)),
              ((0, -1, 0), -y), ((0, 1, 0), y + d)]
    xs = [r * math.cos(t) for r in (r0, r1) for t in (a, mid, b)]
    zs = [cz + r * math.sin(t) for r in (r0, r1) for t in (a, mid, b)]
    k.poly(mat, planes, (min(xs), y, min(zs) - .05), (max(xs), y + d, max(zs) + .05), **kw)


def stone(k, mat, i, y=0.0, d=.35, inner=IN, **kw):
    """The i-th of the ten blocks, counted from the right. The four missing ones hang above their places, spread apart."""
    if i in HANGING:
        mid, cz = math.radians(90 + (i - 4.5) * 24.5), SPRING + 1.75
    else:
        mid, cz = math.radians(18 * i + 9), SPRING
    wedge(k, mat, mid, math.radians(8), inner, OUT, cz, y, d, **kw)


def draw(k):
    w = OUT - IN
    for s in (-1, 1):
        k.box("cream", s * (IN + OUT) / 2, 0, 0, w, 1.0, SPRING)
    # the house under the arch, as round as the arch, still bare boards
    round_top = [((math.cos(t), 0, math.sin(t)), IN + SPRING * math.sin(t)) for t in (math.radians(7.5 * i) for i in range(25))]
    k.poly("lightwood", round_top + [((0, 0, -1), 0), ((0, -1, 0), -.3), ((0, 1, 0), .55)], (-IN, .3, 0), (IN, .55, SPRING + IN))
    k.door(0, .3)
    k.windows((-1.52, 1.52), .3, .7, .45, .8)
    for i in range(10):
        stone(k, "cream", i)
    # the little balloon that holds the four
    for s in (-1, 1):
        k.rope(s * 2.25, 6.55, s * .4, 8.1, -.15, "darkwood", r=.07)
    k.box("wood", 0, -.3, 7.55, 1.05, .6, .65)
    k.box("cream", 0, -.34, 8.12, 1.2, .68, .16)
    for s in (-.3, .3):
        k.box("darkwood", s, .1, 8.2, .14, .14, .7)
    k.cone("red", 0, .3, 8.55, .25, .7, .8)
    k.ball("red", 0, .3, 9.9, .95)
