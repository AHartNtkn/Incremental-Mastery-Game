"""What the hall of mirrors' drawings share: its measures, and the shape friends who stand in a row on its roof."""
import math

H = 2.8              # the top of the walls
R = .95              # the looking-glass: half its width
LOW, HIGH = H + .3 + R, 7.7
WINDOWS = ((2.5, "circle"), (3.7, "triangle"))   # from the door outward, the same order as on the roof
HALF = 4.45          # half the first day's house
# The row from the mirror outward: where each stands, how far from the middle.
CIRCLE, TRIANGLE, SQUARE = 1.95, 3.65, 5.22


def oval(k, mat, x, y, z, a, b, d, **kw):
    """Upright and facing us: `a` half as wide, `b` half as tall, about (x, z)."""
    planes = [((math.cos(t), 0, math.sin(t)), math.cos(t) * x + math.sin(t) * z + math.hypot(a * math.cos(t), b * math.sin(t))) for t in (math.pi * i / 24 for i in range(48))]
    k.poly(mat, planes + [((0, -1, 0), -y), ((0, 1, 0), y + d)], (x - a, y, z - b), (x + a, y + d, z + b), **kw)


def eyes(k, x, side, z, apart=.38, y=-.06):
    """Two big eyes, both looking toward the mirror."""
    for dx in (-apart, apart):
        oval(k, "white", x + dx, y, z, .32, .47, .1)
        k.box("black", x + dx - side * .1, y - .08, z - .3, .26, .1, .52)


def circle(k, side):
    x = side * CIRCLE
    oval(k, "red", x, 0, H + 1.25, .87, 1.25, .2)
    eyes(k, x, side, H + 1.45)


def triangle(k, side):
    x = side * TRIANGLE
    k.gable("yellow", x, 0, H, 1.75, .25, 4.2, colour="#ffe000")
    eyes(k, x, side, H + 1.3, apart=.34)
