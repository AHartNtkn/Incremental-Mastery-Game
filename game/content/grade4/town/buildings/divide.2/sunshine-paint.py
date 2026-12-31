"""The box painted yellow, round everything that goes on it."""
import runpy
from pathlib import Path

p = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    W, H, FRONT = p["W"], p["H"], p["FRONT"]
    steps = [(0, W / 2, FRONT)] + [(x0, x1, FRONT + up) for x0, x1, up in p["NOTCH"]]
    holes = [(-.8, .8, 0, 2.0), (-1.4, 1.4, 2.12, 3.9), (-W, W, 0, .55)]
    for s in (-1, 1):
        for a, b, z0, z1 in ((.86, 1.45, 0, 2.15), (1.5, 3.22, 1.0, 2.7), (1.5, 3.2, 2.6, 3.5), (1.95, 3.5, H - .52, H)):
            holes.append((min(s * a, s * b), max(s * a, s * b), z0, z1))
    xs = sorted({x for r in holes for x in r[:2] if abs(x) <= W / 2} | {s * e for a, b, _ in steps for e in (a, b) for s in (-1, 1)})
    zs = sorted({z for r in holes for z in r[2:]} | {top for _, _, top in steps} | {0})
    for x0, x1 in zip(xs, xs[1:]):
        x = (x0 + x1) / 2
        top = max(t for a, b, t in steps if a <= abs(x) <= b)
        for z0, z1 in zip(zs, zs[1:]):
            z = (z0 + z1) / 2
            if z < top and x1 - x0 > .01 and not any(a < x < b and c < z < d for a, b, c, d in holes):
                k.box("yellow", x, -.04, z0, x1 - x0, .04, z1 - z0, colour=p["YELLOW"])
