"""A round roof edge of orange tiles, following the window's curve from the hoist's post down on either side."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))

POST = 1.67      # the hoist posts' outer edge: the roof runs up to it


def draw(k):
    inner = H["WALL"] + .02
    for side in (-1, 1):
        for mat, r0, r1, front, depth in ((H["ROOF"], inner, inner + .4, .02, .7), ("white", inner, inner + .12, .06, .1)):
            for a0, a1 in [(a, a + 5) for a in range(0, 55, 5)] + [(55, 65)]:     # the last reaches the post
                points = [H["at"](r0, a0), H["at"](r1, a0), H["at"](r1, a1), H["at"](r0, a1)]     # the right half, from the middle up to the post
                points = [(max(x, POST), z) for x, z in points]
                if side < 0:
                    points = [(-x, z) for x, z in points][::-1]
                points = [p for j, p in enumerate(points) if abs(p[0] - points[j - 1][0]) + abs(p[1] - points[j - 1][1]) > 1e-6]
                area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, points[1:] + points[:1])) / 2
                if area > 1e-3:
                    H["face"](k, mat, points, depth, front, no_shadow=True)
