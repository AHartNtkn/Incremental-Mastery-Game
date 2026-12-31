"""Two big fins swept back to the pad."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for s in (-1, 1):
        def side(x0, z0, x1, z1, inside):
            # the line through two points of the fin's edge, keeping the point `inside`
            n = (z1 - z0, x0 - x1)
            L = (n[0] ** 2 + n[1] ** 2) ** .5
            n = (n[0] / L, n[1] / L)
            d = n[0] * x0 + n[1] * z0
            if n[0] * inside[0] + n[1] * inside[1] > d:
                n, d = (-n[0], -n[1]), -d
            return (n[0], 0, n[1]), d
        pts = [(s * 1.2, 3.6), (s * 1.2, 6.4), (s * 2.6, 4.0), (s * 2.6, P["DECK"])]
        mid = (s * 1.8, 4.2)
        planes = [side(*pts[i], *pts[(i + 1) % 4], mid) for i in range(4)]
        y = P["CY"] - .5
        k.poly("red", planes + [((0, -1, 0), -y), ((0, 1, 0), y + .45)], (min(s * 1.2, s * 2.6), y, 2.9), (max(s * 1.2, s * 2.6), y + .45, 6.4))
