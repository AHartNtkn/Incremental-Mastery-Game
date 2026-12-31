"""Add column by column: a trampoline park on three block towers, the columns. A kangaroo that has just left the ones
bounces over the tens on its way to the hundreds, carrying the 1."""
import math

X = (-2.65, 0, 2.65)          # hundreds, tens, ones
B = 2.3                       # the top of the ground floors
WOOD = "#d8ab6e"
FUR, BELLY = "orange", "tape"
ROO = 6.5                     # the kangaroo's hips


def draw(k):
    for x in X:
        if x:
            k.box("yellowblock", x, 0, 0, 2.4, 1.9, B, colour=WOOD)
        else:
            k.box("redblock", x, 0, 0, 2.4, 1.9, B)
        k.box("cream", x, -.08, 0, 2.55, .15, .3)
        k.box("yellowblock", x, .02, B, 2.4, 1.85, .22, colour=WOOD)
        k.box("cream", x, -.08, B, 2.55, .2, .25)
    for x in (X[0], X[2]):
        k.window(x, 0, .85, .9, .7)
    k.door(0, 0, w=1.3, h=1.8, mat="door")
    trampoline(k, 0, B + .25)
    kangaroo(k, 0, ROO)


def eight(k, mat, x, y, z, w, d, h, **kw):
    """A flat eight-sided slab about (x, y)."""
    a, b = w / 2, d / 2
    planes = [((-1, 0, 0), a - x), ((1, 0, 0), x + a), ((0, -1, 0), b - y), ((0, 1, 0), y + b), ((0, 0, -1), -z), ((0, 0, 1), z + h)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            n = (sx / a, sy / b, 0)
            size = math.hypot(n[0], n[1])
            planes.append(((n[0] / size, n[1] / size, 0), (n[0] * x + n[1] * y + 1.55) / size))
    k.poly(mat, planes, (x - a, y - b, z), (x + a, y + b, z + h), **kw)


def trampoline(k, x, z, pad="wood"):
    """Flat and wide, on short legs."""
    for dx in (-.85, .85):
        k.box("black", x + dx, .35, z, .18, .18, .3)
    eight(k, pad, x, .95, z + .28, 2.4, 1.6, .2)
    eight(k, "navy", x, .95, z + .4, 1.75, 1.05, .12)


def springs(k, x, z):
    """A yellow safety pad, and the springs between it and the mat."""
    eight(k, "yellow", x, .95, z + .28, 2.4, 1.6, .22)
    eight(k, "black", x, .95, z + .42, 1.85, 1.15, .12)
    for i in range(12):
        a = math.tau * (i + .5) / 12
        k.ball("white", x + .8 * math.cos(a), .95 + .48 * math.sin(a), z + .55, .11, no_shadow=True)
    eight(k, "navy", x, .95, z + .47, 1.35, .7, .12)


def line(k, mat, a, b, r0, r1, y=0, n=24):
    for i in range(n + 1):
        t = i / n
        k.ball(mat, a[0] + (b[0] - a[0]) * t, y, a[1] + (b[1] - a[1]) * t, r0 + (r1 - r0) * t)


def kangaroo(k, x, z):
    k.at(0, .6)
    line(k, FUR, (x + 1.0, z + .5), (x + 3.0, z - .1), .42, .15, .3)     # tail
    line(k, FUR, (x + .9, z + .7), (x - .1, z + 1.7), .78, .6)           # body
    line(k, BELLY, (x + .5, z + .65), (x - .25, z + 1.5), .5, .35, -.55)
    k.ball(FUR, x - .4, -.1, z + 2.5, .68)                               # head
    line(k, FUR, (x - .65, z + 2.45), (x - 1.2, z + 2.2), .45, .27, -.1)
    k.ball("black", x - 1.37, -.4, z + 2.25, .2)
    for dx in (-.25, .45):
        k.leaning(FUR, x - .25 + dx * .4, z + 2.9, x - .05 + dx * 1.3, z + 3.9, -.2, .38, .3)
    k.disc("white", x - .65, -.82, z + 2.7, .24, .1)
    k.disc("black", x - .71, -.9, z + 2.7, .13, .1)
    line(k, FUR, (x + .9, z + .75), (x - .1, z + .15), .65, .35, -.65)   # thigh
    line(k, FUR, (x - .1, z + .1), (x + .8, z - .3), .3, .24, -.75)      # shin
    line(k, FUR, (x + .8, z - .35), (x - .35, z - .85), .26, .22, -.85)  # long foot
    # the 1 it carries
    k.box("yellow", x - .75, -1.4, z + .45, 1.3, .5, 1.7)
    k.box("white", x - .75, -1.48, z + .55, 1.1, .1, 1.5, text="1", ink="red", letter=2)
    line(k, FUR, (x + .15, z + 1.35), (x - .75, z + .5), .24, .2, -1.6)
    k.at(0, 0)
