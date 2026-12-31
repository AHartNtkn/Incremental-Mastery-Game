"""What the hedgehog's house and its upgrades share: the four places, the pots and blooms, and the hedgehog at either size."""
import math

COLS = (2.65, .85, -.95, -2.75)   # the four places, the first one on the right
DOOR = 0.0
WINDOWS = (2.4, -2.4)
FLOWERS = (("red", "lamp"), ("yellow", "orange"), ("white", "yellow"))
# where each pot stands: (place, y, z, petals, middle). The hedgehog has the first place below, so they stand one along there.
UPPER = [(x, 2.5, 5.29, *f) for x, f in zip(COLS, FLOWERS)]
LOWER = [(x, .85, 3.54, *f) for x, f in zip(COLS[1:], FLOWERS)]


def pot(k, x, y, z):
    k.cone("terracotta", x, y, z, .36, .52, .62)
    k.cyl("terracotta", x, y, z + .62, .6, .16)


def sprout(k, x, y, z, petal, eye):
    pot(k, x, y, z)
    k.box("leaf", x, y, z + .78, .16, .16, .4)
    for dx in (-.24, .24):
        k.ball("lightleaf", x + dx, y - .05, z + .98, .2)
    k.ball(petal, x, y - .1, z + 1.3, .27)


def bloom(k, x, y, z, petal, eye):
    k.box("leaf", x, y, z + .78, .18, .18, .85)
    for dx in (-.34, .34):
        k.ball("lightleaf", x + dx, y - .05, z + 1.06, .26)
    for i in range(8):
        a = math.tau * i / 8 + .39
        k.ball(petal, x + .45 * math.cos(a), y - .05, z + 1.9 + .45 * math.sin(a), .28)
    k.ball(eye, x, y - .28, z + 1.9, .32)


# the sleeping faces, pixel by pixel: D spines, T fur, B shut eyes and nose, P cheeks, C muzzle
BIG = ("....DDDDDDDD....", "..DDDDDDDDDDDD..", ".DDDDDDDDDDDDDD.", ".DDTTDDDDDDTTDD.", "DDTTTTTDDTTTTTDD", "DTTTTTTTTTTTTTTD",
       "DTBTTTBTTBTTTBTD", "DTTBBBTTTTBBBTTD", "TTTTTTCCCCTTTTTT", "TPPPTCCBBCCTPPPT", ".TPPTCCBBCCTPPT.", "..TTTTCCCCTTTT..", "....TTTTTTTT....")
SMALL = ("..DDDDDD..", ".DDDDDDDD.", "DDTTDDTTDD", "DTTTTTTTTD", "TBTTTTTTBT", "TTBBTTBBTT", "TPTCBBCTPT", ".TTCCCCTT.", "...TTTT...")
INKS = {"D": "darkwood", "T": "bread", "B": "black", "P": "pink", "C": "cream"}


def face(k, rows, x, y, z):
    """Fast asleep. x is its middle, z its chin."""
    z = round((z + y) * 7) / 7 - y
    for j, row in enumerate(reversed(rows)):
        for i, c in enumerate(row):
            if c != ".":
                k.box(INKS[c], round(x * 10 - len(row) / 2) / 10 + .05 + i * .1, y, z + j / 7, .1, .03, 1 / 7, no_shadow=True)


def spines(k, x, y, z, s):
    """The curled-up back, prickly all round. z is the ground under it."""
    cz, R = z + 1.15 * s, .95 * s
    for i in range(19):
        a = -.45 + (math.pi + .9) * i / 18
        k.leaning("darkwood" if i % 2 else "soil", x + .66 * s * math.cos(a), cz + .66 * s * math.sin(a), x + 1.14 * s * math.cos(a), cz + 1.14 * s * math.sin(a), y - .1, .22 * s, .3)
    k.ball("darkwood", x, y + .2, cz, R)
    for i in range(11):
        a = -.2 + (math.pi + .4) * i / 10
        px, pz = x + .8 * s * math.cos(a), cz + .8 * s * math.sin(a)
        k.leaning("wood", px, pz, px + .2 * s * math.cos(a), pz + .2 * s * math.sin(a), y - .42 * s, .13 * s, .1)


def zed(k, x, row, n):
    """A sleepy Z, n pixels each way, floating up across the top step: its left side, its foot `row` pixels up."""
    for i in range(n):
        for dx, dz in ((i, 0), (i, n - 1), (i, i)):
            k.box("blue", x + dx * .1 + .05, (row + dz) / 7 - 5.3, 5.25, .1, 1 / 7, .05, no_shadow=True)


def paint(k, mat, cuts, x0, x1, z0, z1):
    """Paints the front wall, leaving a neat panel wherever another step goes."""
    xs = sorted({x0, x1, *(v for c in cuts for v in c[:2] if x0 < v < x1)})
    zs = sorted({z0, z1, *(v for c in cuts for v in c[2:] if z0 < v < z1)})
    for a, b in zip(xs, xs[1:]):
        for c, d in zip(zs, zs[1:]):
            if not any(l < (a + b) / 2 < r and lo < (c + d) / 2 < hi for l, r, lo, hi in cuts):
                k.box(mat, (a + b) / 2, -.03, c, b - a, .03, d - c, no_shadow=True)
