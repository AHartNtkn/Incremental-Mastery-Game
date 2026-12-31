"""A mosaic path: a half sun of coloured stones before the door."""
import math
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    def stones():
        mats = ("teal", "blue", "purple", "teal", "blue", "purple")
        for i in range(11):
            for j, mat in enumerate((("yellow", "orange", mats[i % 6]))):
                r0, r1 = (0, .9, 1.75)[j], (.8, 1.65, 2.55)[j]
                a0, a1 = math.radians(i * 180 / 11 + 2), math.radians((i + 1) * 180 / 11 - 2)
                pts = [(r * math.cos(a), -.5 - r * .55 * math.sin(a)) for r, a in ((r0, a0), (r1, a0), (r1, a1), (r0, a1))]
                pts = [p for n, p in enumerate(pts) if math.dist(p, pts[n - 1]) > 1e-6]
                area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))
                if area < 0:
                    pts = pts[::-1]
                planes = [((0, 0, -1), 0), ((0, 0, 1), .1)]
                for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
                    L = math.hypot(x1 - x0, y1 - y0)
                    n = ((y1 - y0) / L, (x0 - x1) / L, 0)
                    planes.append((n, n[0] * x0 + n[1] * y0))
                k.poly(mat, planes, (min(p[0] for p in pts), min(p[1] for p in pts), 0), (max(p[0] for p in pts), max(p[1] for p in pts), .1))
    k.on_ground(stones)
