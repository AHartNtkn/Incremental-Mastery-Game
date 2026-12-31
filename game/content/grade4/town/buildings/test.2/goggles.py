"""Lab goggles round both eyes."""
import math


def oval(k, mat, x, y, z, rx, rz, d, **kw):
    """A flat oval facing us: rz = 10/7 rx looks round."""
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for i in range(40):
        a = 2 * math.pi * i / 40
        n = (math.cos(a) / rx, 0, math.sin(a) / rz)
        L = math.hypot(n[0], n[2])
        planes.append(((n[0] / L, 0, n[2] / L), (n[0] * x + n[2] * z + 1) / L))
    k.poly(mat, planes, (x - rx, y, z - rz), (x + rx, y + d, z + rz), **kw)


def draw(k):
    k.box("blue", -2.55, -1.3, 3.85, 2.55, .1, .24)
    for x in (-3.08, -2.02):
        oval(k, "blue", x, -1.5, 3.95, .54, .78, .1)
        oval(k, "white", x, -1.56, 3.95, .36, .54, .06)
        k.ball("black", x + .06, -1.66, 3.9, .19, 1.25, no_shadow=True)
