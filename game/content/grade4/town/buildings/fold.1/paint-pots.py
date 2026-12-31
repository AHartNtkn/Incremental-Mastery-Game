"""Giant Paintbrushes: a pot of paint at each end, its brush standing in it."""
import math
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for side in (-1, 1):
        x, y = side * 3.53, -.9
        k.cyl("purple", x, y, 0, .43, .8)
        k.cyl("pink", x, y, .8, .37, .06)
        k.box("pink", x - side * .12, y - .45, .42, .22, .08, .45)
        k.box("red", x, y - .08, .8, .24, .16, .95)
        k.box("metal", x, y - .14, 1.7, .48, .24, .34)

        def hair(mat, z0, z1, w0, w1, a, b, out=0.0):
            """A slab of the brush's head, w0 wide at z0 and w1 at z1, from a to b across it (0 to 1)."""
            pts = [(x + (a - .5) * w0, z0), (x + (b - .5) * w0, z0), (x + (b - .5) * w1, z1), (x + (a - .5) * w1, z1)]
            planes = [((0, -1, 0), -(y - .14 - out)), ((0, 1, 0), y + .06)]
            for (x0, u0), (x1, u1) in zip(pts, pts[1:] + pts[:1]):
                length = math.hypot(x1 - x0, u1 - u0)
                n = ((u1 - u0) / length, 0, -(x1 - x0) / length)
                planes.append((n, n[0] * x0 + n[2] * u0))
            k.poly(mat, planes, (x - .45, y - .2, z0), (x + .45, y + .1, z1))
        hair("bread", 2.04, 2.7, .5, .84, 0, 1)
        for a in (.25, .5, .75):
            hair("crust", 2.08, 2.7, .5, .84, a - .03, a + .03, .03)
        hair("pink", 2.7, 3.05, .84, .8, 0, 1)
        hair("pink", 3.05, 3.3, .8, .3, 0, 1)
