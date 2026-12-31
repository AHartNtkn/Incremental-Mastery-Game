"""What the detective's house and its upgrades share: ovals facing us, digits of blocks, and where the big glass is."""
import math
from scene import GLYPHS

CX, CZ, R = 1.9, 4.55, 2.5      # the magnifying glass
DIGITS = tuple(zip("753", (-4.3, -2.85, -1.4)))


def oval(k, mat, x, y, z, rx, rz, d, **kw):
    """A flat oval facing us: seen from above at 45 degrees, rz = 10/7 rx looks round."""
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for i in range(48):
        a = 2 * math.pi * i / 48
        n = (math.cos(a) / rx, 0, math.sin(a) / rz)
        L = math.hypot(n[0], n[2])
        planes.append(((n[0] / L, 0, n[2] / L), (n[0] * x + n[2] * z + 1) / L))
    k.poly(mat, planes, (x - rx, y, z - rz), (x + rx, y + d, z + rz), **kw)


def digit(k, c, x, y, z, px, mat="navy"):
    """A digit built of blocks, `px` pixels to a dot, its middle at (x, z)."""
    w, h = px / 10, px / 7
    for r, row in enumerate(GLYPHS[c]):
        for i, b in enumerate(row):
            if b == "1":
                k.box(mat, x + (i - 1) * w, y, z + (1.5 - r) * h, w, .1, h, no_shadow=True)
