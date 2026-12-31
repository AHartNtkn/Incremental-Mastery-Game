"""A coat of red paint over the whole front and round the brim."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    W, H = s["W"], s["H"]
    # everywhere on the front but the straps, door, awning, windows and lock: (x from, x to, z from, z to)
    holes = [(-.82, .82, 0, 2.14), (-1.05, 1.05, 2.1, 3.16), (-2.76, -1.14, .72, 2.5), (1.14, 2.76, .72, 2.5), (-2.7, -1.2, .35, .72), (1.2, 2.7, .35, .72), (2.24, 3.06, H - .66, H)]
    left, right, top = -W / 2 + .45, W / 2 - .45, H - .4
    xs = sorted({left, right, *[x for h in holes for x in h[:2] if left < x < right]})
    zs = sorted({.35, top, *[z for h in holes for z in h[2:] if .35 < z < top]})
    for a, b in zip(xs, xs[1:]):
        for c, d in zip(zs, zs[1:]):
            x, z = (a + b) / 2, (c + d) / 2
            if not any(h[0] < x < h[1] and h[2] < z < h[3] for h in holes):
                k.box("red", x, -.012, c + .012, b - a, .012, d - c)
    for side in (-1, 1):
        k.box("red", side * (W / 2 - .15), .42, H, .3, 2.58, .02)
    k.box("red", 0, 2.7, H, W - .6, .3, .02)
