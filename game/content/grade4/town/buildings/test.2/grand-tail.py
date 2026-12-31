"""The tail grows tall, with a great 5, a ring of lights and a flag."""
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


def half(k, mat, x, y, z, r, tall, cut, side, rx=None):
    """A round room, or one cut off flat at x = cut so that its neighbour fits against it: side 1 keeps what is left of it."""
    rx = rx or r
    planes = [((side, 0, 0), side * cut)]
    for i in range(1, 16):
        b = math.pi * i / 16 - math.pi / 2
        for j in range(32):
            a = 2 * math.pi * j / 32
            u = (math.cos(b) * math.cos(a), math.cos(b) * math.sin(a), math.sin(b))
            n = (u[0] / rx, u[1] / r, u[2] / (r * tall))
            L = math.hypot(*n)
            n = (n[0] / L, n[1] / L, n[2] / L)
            planes.append((n, n[0] * x + n[1] * y + n[2] * z + 1 / L))
    lo, hi = x - rx, x + rx
    lo, hi = (lo, min(hi, cut)) if side > 0 else (max(lo, cut), hi)
    k.poly(mat, planes, (lo, y - r, z - r * tall), (hi, y + r, z + r * tall))


def number(k, c, x, y, z):
    """A big digit of blocks, eight pixels by twelve, on a white round."""
    rows = {"3": "111 001 111 001 111", "7": "111 001 010 010 010"}[c].split()
    oval(k, "white", x, y, z, .72, 1.18, .12)
    top, heights, widths = z + 6 / 7, (2, 3, 2, 3, 2), (3, 2, 3)
    for row, h in zip(rows, heights):
        top -= h / 7
        left = x - .4
        for w, b in zip(widths, row):
            if b == "1":
                k.box("navy", left + w / 20, y - .06, top, w / 10, .08, h / 7, no_shadow=True)
            left += w / 10


def draw(k):
    half(k, "orange", 2.55, .2, 4.1, 1.45, 1.2, 1.3, -1)
    oval(k, "white", 2.55, -1.42, 4.1, 1.02, 1.46, .12)
    k.box("white", 2.55, -1.46, 3.0, 1.3, .1, 2.2, text="5", ink="navy", letter=3)
    for i in range(12):
        a = 2 * math.pi * i / 12 + .26
        k.ball("yellow", 2.55 + 1.14 * math.cos(a), -1.48, 4.1 + 1.65 * math.sin(a), .17, no_shadow=True)
    k.flag(2.55, .2, 5.7, "red", 1.2)
