"""The little balloon grows into the great one, striped red and yellow."""
import math


def draw(k):
    rx, rz, z = 1.55, 1.8, 11.0
    round_ = []
    for i in range(32):
        t = math.radians(11.25 * i)
        nx, nz = math.cos(t) / rx, math.sin(t) / rz
        n = math.hypot(nx, nz)
        round_.append(((nx / n, 0, nz / n), (1 + nz * z) / n))
    cuts = (-rx, -.95, -.32, .32, .95, rx)
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])):
        kw = {"colour": "#ffeea2"} if i % 2 else {}
        k.poly("yellow" if i % 2 else "red", round_ + [((-1, 0, 0), -a), ((1, 0, 0), b), ((0, -1, 0), 1.0), ((0, 1, 0), -.6)],
               (a, -1.0, z - rz), (b, -.6, z + rz), **kw)
