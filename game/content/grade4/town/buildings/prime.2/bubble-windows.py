"""A big round window each side of the door."""
import math


def oval(k, mat, x, y, z, r, **kw):
    """A window that looks round: taller than wide, since we see heights foreshortened."""
    rz = r * 1.38
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + .08)]
    for i in range(24):
        a = i * math.pi / 12
        nx, nz = math.cos(a) / r, math.sin(a) / rz
        n = math.hypot(nx, nz)
        planes.append(((nx / n, 0, nz / n), (nx * x + nz * z + 1) / n))
    k.poly(mat, planes, (x - r, y, z - rz), (x + r, y + .08, z + rz), **kw)


def draw(k):
    for x in (-1.42, 1.42):
        oval(k, "cream", x, -.1, 1.36, .48)
        oval(k, "white", x, -.14, 1.36, .32, colour="#5596c4")
        oval(k, "white", x - .11, -.18, 1.5, .11)
