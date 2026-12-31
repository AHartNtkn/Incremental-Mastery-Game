"""The front of the ground floor painted teal, leaving the stone round the door."""
import runpy
from pathlib import Path

m = runpy.run_path(str(Path(__file__).with_name("parts.py")))
P = m["P"]


def draw(k):
    top = P(m["GROUND"]) - .03
    holes = [(-1.2, 1.2, 0, top)]
    holes += [(x - .45, x + .45, .35, 1.85) for x in m["WINDOWS"]]
    xs = sorted({-3.9, 3.9, *(v for h in holes for v in h[:2])})
    for a, b in zip(xs, xs[1:]):
        z = 0
        for _, _, low, high in sorted((h for h in holes if h[0] < (a + b) / 2 < h[1]), key=lambda h: h[2]):
            if low > z:
                k.box("teal", (a + b) / 2, -.02, z, b - a, .02, low - z)
            z = max(z, high)
        if top > z:
            k.box("teal", (a + b) / 2, -.02, z, b - a, .02, top - z)
