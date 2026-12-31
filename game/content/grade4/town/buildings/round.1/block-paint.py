"""The hill's front painted green on the 30 side and red on the 40 side, with an arrow pointing each way."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    xs = B["pieces"]()
    for a, b in zip(xs, xs[1:]):
        mat = "green" if a + b < 0 else "red"
        za, zb = B["hilltop"](a), B["hilltop"](b)
        slope = (zb - za) / (b - a)
        long = (1 + slope * slope) ** .5
        k.poly(mat, [((-1, 0, 0), -a), ((1, 0, 0), b), ((0, -1, 0), .03), ((0, 1, 0), 0), ((0, 0, -1), 0),
                     ((-slope / long, 0, 1 / long), (za - slope * a) / long)], (a, -.03, 0), (b, 0, max(za, zb)), no_shadow=True)
    for side in (-1, 1):   # which way each side rolls
        k.box("cream", side * 1.35, -.08, 2.14, .7, .05, .3, no_shadow=True)
        tip, back = side * 2.35, side * 1.65
        head = [((0, 0, -1), -1.86), ((0, 0, 1), 2.72), ((0, -1, 0), .08), ((0, 1, 0), 0), ((-side, 0, 0), -1.65)]
        for up in (1, -1):
            n = (.57 * side, 0, .65 * up)
            head.append((n, n[0] * tip + n[2] * 2.29))
        k.poly("cream", head, (min(tip, back), -.08, 1.86), (max(tip, back), -.03, 2.72), no_shadow=True)
