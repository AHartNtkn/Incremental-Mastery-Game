"""A great silk tassel hanging from the tip of the fan."""
import math
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    a, b = S["at"](S["R"] - .15, S["OPEN"])
    x, z = S["PX"] + a + .12, S["PZ"] + .3 + b * S["UP"] - .3
    def flat(mat, pts, colour):
        """pts: (across, up) about (x, z), anticlockwise."""
        p = [(x + i, z + j) for i, j in pts]
        planes = [((0, -1, 0), -.3), ((0, 1, 0), .34)]
        for (x0, z0), (x1, z1) in zip(p, p[1:] + p[:1]):
            n = math.hypot(z1 - z0, x1 - x0)
            planes.append((((z1 - z0) / n, 0, (x0 - x1) / n), ((z1 - z0) * x0 + (x0 - x1) * z0) / n))
        k.poly(mat, planes, (min(i for i, j in p), .3, min(j for i, j in p)), (max(i for i, j in p), .34, max(j for i, j in p)), colour=colour)

    k.box("yellow", x, .3, z - .55, .14, .06, .4, colour="#fff27a")
    k.ball("yellow", x, .3, z - .72, .27, colour="#fff27a")
    flat("red", [(-.42, -1.75), (.42, -1.75), (.18, -.9), (-.18, -.9)], "#ff7a68")
    for i in (-.28, 0, .28):     # the threads, hanging loose
        flat("red", [(i - .07, -1.95), (i + .07, -1.95), (i + .07, -1.75), (i - .07, -1.75)], "#ff7a68")
