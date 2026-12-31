"""A second cheese on the left, rind on top, with Nibbles at the window of their hole."""
import math


def wing(k, s):
    """A block of cheese against the slope of the middle wedge, on the side s."""
    W, H = 3.2, 4.8
    l = math.hypot(H, W)
    nx, nz = H / l, W / l
    fall, x0, z0, x1 = .26, 1.2, 2.6, 4.8          # the top falls outward from (x0, z0)
    n = math.hypot(fall, 1)
    k.poly("cheese", [((-s * nx, 0, -nz), -nx * W), ((s * fall / n, 0, 1 / n), (fall * x0 + z0) / n), ((s, 0, 0), x1),
                      ((0, -1, 0), -.02), ((0, 1, 0), 2.0), ((0, 0, -1), 0)],
           (min(s * x0, s * x1), .02, 0), (max(s * x0, s * x1), 2.0, z0), colour="#fff020")
    a, b = 1.85, x1 - .06
    k.leaning("orange", s * a, z0 - fall * (a - x0), s * b, z0 - fall * (b - x0), -.04, .42, 2.0)


def draw(k):
    wing(k, -1)
    k.disc("cheese", -4.35, -.02, .5, .28, .04, colour="#f08c20")
    x = -3.35
    k.disc("chocolate", x, -.06, 1.3, .66, .05)
    k.ball("metal", x, -.25, 1.15, .42)
    for dx in (-.36, .36):
        k.ball("metal", x + dx, -.2, 1.75, .27)
        k.ball("pink", x + dx, -.45, 1.75, .17, no_shadow=True)
    for dx in (-.17, .17):
        k.box("black", x + dx, -.75, 1.49, .12, .05, .2, no_shadow=True)
    k.ball("apple", x, -.78, 1.27, .12, no_shadow=True)
