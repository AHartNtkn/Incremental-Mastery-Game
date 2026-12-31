"""A side from the perimeter: a portrait studio whose great frame has three sides up, 3, 5 and 3 pieces, and the last
five still hanging from the hoist. The frame leans back on the roof, so that it is drawn as it is seen: everything on it
is placed in pixels, across from the middle and up from its foot."""
import math

Y0, Z0 = .6, 3.0                    # the foot of the leaning frame


def shape(k, mat, points, lift=0.0, thick=.15, **kw):
    """A flat convex shape on the leaning plane: points are (pixels across, pixels up), anticlockwise."""
    r = math.sqrt(2)
    planes = [((0, -1 / r, 1 / r), (Z0 - Y0 + lift) / r), ((0, 1 / r, -1 / r), (Y0 - Z0 - lift + thick) / r)]
    for (a, b), (c, d) in zip(points, points[1:] + points[:1]):
        nx, nh = d - b, a - c
        n = (10 * nx, 7 * nh, 7 * nh)
        size = math.sqrt(sum(v * v for v in n))
        planes.append((tuple(v / size for v in n), (nx * a + nh * b + 7 * nh * (Y0 + Z0)) / size))
    xs, ss = [p[0] / 10 for p in points], [p[1] / 7 for p in points]
    lo = (min(xs), Y0 + (min(ss) - lift) / 2, Z0 + (min(ss) + lift - thick) / 2)
    hi = (max(xs), Y0 + (max(ss) - lift + thick) / 2, Z0 + (max(ss) + lift) / 2)
    k.poly(mat, planes, lo, hi, **kw)


def flat(k, mat, left, foot, w, h, lift=0.0, **kw):
    shape(k, mat, [(left, foot), (left + w, foot), (left + w, foot + h), (left, foot + h)], lift, **kw)


def round_(k, mat, x, h, r, lift=0.0, **kw):
    shape(k, mat, [(x + r * math.cos(i * math.pi / 8), h + r * math.sin(i * math.pi / 8)) for i in range(16)], lift, **kw)


def pieces(k, foot, mat="red"):
    """A long side: five pieces."""
    flat(k, "darkwood", -23, foot, 46, 8, -.05)
    for i in range(5):
        flat(k, mat, -22.5 + 9 * i, foot, 8, 8, no_shadow=True)


def draw(k):
    W = 6.2
    k.box("bluechalk", 0, 0, 0, W, 2.6, 2.9)
    k.box("cream", 0, -.08, 2.9, W, 2.7, .1)
    k.door(0, 0, w=1.3, h=1.9, mat="red")
    for x in (-2.05, 2.05):
        k.window(x, 0, .9, .9, 1.0)

    # the frame: its canvas, the bottom side, the two short sides of three, and four corners
    flat(k, "navy", -23, 7, 46, 29, -.1)
    pieces(k, 0)
    for x in (-30, 23):
        flat(k, "darkwood", x, 8, 7, 27, -.05)
        for j in range(3):
            flat(k, "yellow", x, 8 + 9 * j, 7, 8, no_shadow=True)
        flat(k, "white", x, 0, 7, 8, .05)
        flat(k, "white", x, 35, 7, 8, .05)
    # the hoist, and the fourth side hanging from it, ready
    for x in (-28, 24):
        flat(k, "wood", x, 43, 4, 21, -.05)
    flat(k, "wood", -28, 60, 56, 4)
    for x in (-19, 17):
        flat(k, "darkwood", x, 55, 2, 5, no_shadow=True)
    pieces(k, 47)
    bud(k)


def bud(k):
    """The first day's flower: small in its big canvas."""
    flat(k, "leaf", -1, 7, 2, 10, .02)
    round_(k, "leaf", -4, 12, 3, .03)
    for i in range(8):
        a = i * math.pi / 4
        round_(k, "yellow", 6 * math.cos(a), 21 + 6 * math.sin(a), 3.2, .03 + .002 * i)
    round_(k, "cocoa", 0, 21, 4.5, .08)
