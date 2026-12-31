"""A round mat in front of the door, in quarters, to spin round on."""
import math
import runpy
from pathlib import Path



H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.at(0, -H["FWD"])
    for i, mat in enumerate(("red", "red", "red", "yellow")):
        a0 = i * math.pi / 2
        # a quarter of an oval lying on the ground, clockwise from the back
        pts = [(0.0, 0.0)] + [(math.sin(a0 + j * math.pi / 16), math.cos(a0 + j * math.pi / 16)) for j in range(9)]
        pts = [(1.25 * u, -.96 + .46 * v) for u, v in pts]
        planes = [((0, 0, -1), 0.0), ((0, 0, 1), .1)]
        cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            nx, ny = y1 - y0, x0 - x1
            L = math.hypot(nx, ny)
            nx, ny = nx / L, ny / L
            if nx * (cx - x0) + ny * (cy - y0) > 0:
                nx, ny = -nx, -ny
            planes.append(((nx, ny, 0), nx * x0 + ny * y0))
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        k.poly(mat, planes, (min(xs), min(ys), 0), (max(xs), max(ys), .1), no_shadow=True)
    # the lines between its quarters
    k.box("white", 0, -.96 - .45, .1, .14, .9, .03, no_shadow=True)
    k.box("white", 0, -1.03, .1, 2.4, .14, .03, no_shadow=True)
