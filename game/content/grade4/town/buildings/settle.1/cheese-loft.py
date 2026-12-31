"""A little cheese upstairs, sitting on the middle of the baguette."""
import math

TILT, PIVOT = .38, 5.15


def draw(k):
    W, apex, foot = 1.1, 7.75, 5.2
    H = apex - foot
    l = math.hypot(H, W)
    nx, nz = H / l, W / l
    t = math.hypot(TILT, 1)
    k.poly("cheese", [((nx, 0, nz), nx * W + nz * foot), ((-nx, 0, nz), nx * W + nz * foot), ((0, -1, 0), -.45), ((0, 1, 0), 1.3),
                      ((TILT / t, 0, -1 / t), -(PIVOT + .45) / t), ((0, 0, 1), apex)],
           (-W, .45, 5.0), (W, 1.3, apex), colour="#fff020")
    k.disc("blue", 0, .34, 6.5, .42, .1)
    k.disc("window", 0, .3, 6.5, .26, .08)
