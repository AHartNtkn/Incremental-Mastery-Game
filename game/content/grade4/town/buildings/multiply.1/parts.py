"""What the glasshouse's pieces share. A wing's roof slopes at 45 degrees to the eye or lies flat on the earth and is seen
on the same pixels either way, so a flower bed is an open bed on the ground and, once the glass is up, a bed seen through it.
Heights "up the slope" are counted in pixels above the wings' eaves."""
import math

D, H, Z0 = 2.6, 3.2, 11.14 / 7.071                      # the wings' front slope: run, rise, eaves
S = (D + H) * 7.071                           # its height on screen, in pixels
L = math.hypot(D, H)
N = (0, -H / L, D / L)
U = (0, D / L, H / L)
PER = 7.071                                   # pixels of screen for a unit of depth or of height
TEN, ONE = (-4.0, 0.0), (3.3, 4.5)         # ten columns and three, four pixels each
HOUSE = 1.65                                  # the middle of the porch house
PITCH = 3                                     # pixels from one row of plants to the next
LOW_ROWS, HIGH_ROWS = (2, 32), (33, 39)       # ten rows, and two


def flat(k, mat, x0, x1, p0, p1, top, **kw):
    """A level sheet with its top `top` above the ground, seen where the slope's p0 to p1 is seen."""
    k.box(mat, (x0 + x1) / 2, Z0 - top + p0 / PER, top - .02, x1 - x0, (p1 - p0) / PER, .02, no_shadow=True, **kw)


def pane(k, mat, x0, x1, p0, p1, hip=None, lift=.05):
    """A thin sheet of the roof from x0 to x1 and p0 to p1 up it; `hip` (run, side, end) slopes its outer edge in."""
    base = N[2] * Z0
    (ya, za), (yb, zb) = (D * p0 / S, Z0 + H * p0 / S), (D * p1 / S, Z0 + H * p1 / S)
    planes = [(N, base + lift), ((0, -N[1], -N[2]), -base + .03), (U, U[1] * yb + U[2] * zb), ((0, -U[1], -U[2]), -(U[1] * ya + U[2] * za)),
              ((-1, 0, 0), -x0), ((1, 0, 0), x1)]
    if hip:
        run, side, end = hip
        m = math.hypot(H, run)
        planes.append(((side * H / m, 0, run / m), side * H / m * end + run / m * Z0))
    k.poly(mat, planes, (x0, ya - .4, za - .4), (x1, yb + .4, zb + .4), no_shadow=True)


def wing(k, x0, x1, bed, hip, side):
    """A wing's glass walls and frame: everything round its two beds, which are left clear. side -1 is the left wing."""
    w, mid, end = x1 - x0, (x0 + x1) / 2, x0 if side < 0 else x1
    k.box("greenhouse", mid, -.1, .45, w, .2, Z0 - .45, no_shadow=True)
    n = max(1, int(w / 1.3))
    for i in range(n + 1):
        k.box("white", x0 + .09 + i * (w - .18) / n, -.18, .45, .18, .1, Z0 - .45, no_shadow=True)
    k.box("white", mid, -.24, Z0 - .2, w, .2, .26, no_shadow=True)
    slope = (hip, side, end)
    b0, b1 = bed
    for a, b, p0, p1 in ((x0, b0, 0, S), (b1, x1, 0, S), (b0, b1, 0, LOW_ROWS[0]), (b0, b1, LOW_ROWS[1], HIGH_ROWS[0]), (b0, b1, HIGH_ROWS[1], S)):
        if b > a and p1 > p0:
            pane(k, "greenhouse", a, b, p0, p1, slope)
    for a, b, p0, p1 in ((b0, b1, 0, LOW_ROWS[0]), (b0, b1, LOW_ROWS[1], HIGH_ROWS[0])):
        pane(k, "white", a, b, p0, p1, lift=.08)
    for a, b in ((b0 - .14, b0), (b1, b1 + .14)):
        pane(k, "white", max(a, x0), min(b, x1), 0, S, slope, lift=.1)
    # the ridge, and the two rafters down the hip
    ridge0, ridge1 = (x0 + hip, x1) if side < 0 else (x0, x1 - hip)
    k.box("white", (ridge0 + ridge1) / 2, D - .1, Z0 + H - .1, ridge1 - ridge0, .3, .25, no_shadow=True)
    for i in range(40):
        t = i / 39
        k.box("white", end - side * (hip * t + .08), D * t - .1, Z0 + H * t, .16, .2, .2, no_shadow=True)


def bed(k, x0, x1, rows, lines, colour):
    """A block of planting: leaves, and a line of flowers for every row."""
    p0, p1 = rows
    flat(k, "leaf", x0, x1, p0, p1, .36)
    for r in range(lines):
        p = p0 + r * PITCH
        flat(k, colour, x0 + .05, x1 - .05, p, p + 1, .4)
        for c in range(round((x1 - x0) / .4)):
            x = x0 + .4 * c + (.05 if r % 2 else .15)
            flat(k, colour, x, x + .2, p + 1, p + 2, .4)


def trough(k, x, w, n):
    k.box("terracotta", x, -1.1, 0, w, .7, .45)
    for i in range(n):
        k.ball("lightleaf" if i % 2 else "leaf", x - w / 2 + (i + .5) * w / n, -.8, .66, .27, 1.2)
