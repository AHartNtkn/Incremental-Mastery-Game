"""Undo multiplying: a rounded driver's cab on one end of the eraser tram."""
import math

S = -1   # -1 the left end, 1 the right


def end(k, mat, r, z, h):
    """Half a drum beyond the body's end."""
    planes = [((-S, 0, 0), -3.85), ((0, 0, -1), -z), ((0, 0, 1), z + h)]
    for i in range(-6, 7):
        n = (S * math.cos(i * math.pi / 12), math.sin(i * math.pi / 12), 0)
        planes.append((n, n[0] * S * 3.8 + n[1] * 1.35 + r))
    lo, hi = sorted((S * 3.85, S * (3.8 + r)))
    k.poly(mat, planes, (lo, 1.35 - r, z), (hi, 1.35 + r, z + h))


def draw(k):
    end(k, "eraser", 1.3, .55, 2.65)
    end(k, "red", 1.4, 3.2, .4)
    k.window(S * 4.45, .08, 1.55, .75, 1.15)
