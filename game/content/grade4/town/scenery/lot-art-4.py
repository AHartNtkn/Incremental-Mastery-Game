"""Three folded paper boats, drawn up as if on a beach."""
import math


def draw(k):
    def boat(x, y, hull, sail, s):
        n, a, c = math.hypot(1, .55), math.hypot(1, .25), 1.1 * s
        k.poly(hull, [((0, 0, 1), c), ((0, 0, -1), 0), ((-1 / n, 0, -.55 / n), (c - x) / n), ((1 / n, 0, -.55 / n), (c + x) / n), ((0, -1 / a, -.25 / a), -y / a), ((0, 1 / a, -.25 / a), (y + 1.2 * s) / a)],
               (x - 1.8 * s, y - .4 * s, 0), (x + 1.8 * s, y + 1.6 * s, c))
        k.gable(sail, x, y + .5 * s, c, 1.7 * s, .3 * s, 1.8 * s)

    boat(-2, 1.9, "white", "white", 1.1)
    boat(1.7, 2.3, "yellow", "yellow", 1.25)
    boat(.2, .3, "pink", "pink", .75)
    k.bush(3.5, .6, r=.42)
