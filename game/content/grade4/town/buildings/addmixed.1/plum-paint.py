"""The bare tin painted plum, with a window each side of the door."""
import math


def panel(k, x0, x1, z0, z1):
    """The part of the tin's face between x0 and x1 and between the heights z0 and z1, a skin over it."""
    slope = .2 / 2.6
    planes = []
    for i in range(64):
        a = 2 * math.pi * (i + .5) / 64
        n = (math.cos(a), math.sin(a), -slope)
        size = math.sqrt(1 + slope * slope)
        planes.append((tuple(v / size for v in n), (2.42 + math.sin(a) * 2.4) / size))
    planes += [((-1, 0, 0), -x0), ((1, 0, 0), x1), ((0, 0, -1), -z0), ((0, 0, 1), z1), ((0, 1, 0), 2.4)]
    k.poly("purple", planes, (x0, -.3, z0), (x1, 2.4, z1), no_shadow=True)


def draw(k):
    for x0, x1, z1 in ((-2.34, -1.12, H), (-1.12, -.86, 1.3), (.86, 1.12, 1.3), (1.12, 2.34, H)):
        panel(k, x0, x1, .65, z1)
    for x in (-1.5, 1.5):
        k.window(x, .15, 1.15, .6, .85)


H = 2.6
