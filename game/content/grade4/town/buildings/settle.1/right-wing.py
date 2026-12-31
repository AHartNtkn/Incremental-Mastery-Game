"""A third cheese on the right, rind on top, with a window of its own."""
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
    wing(k, 1)
    k.window(3.35, 0, .55, 1.0, .95)
    for x, z, r in ((4.35, 1.3, .24), (2.45, .45, .3)):
        k.disc("cheese", x, -.02, z, r, .04, colour="#f08c20")
