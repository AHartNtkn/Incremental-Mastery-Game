"""Rows of pink polka-dot suckers down all eight arms."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for side in (-1, 1):
        for n, (jar, pts) in enumerate(P["ARMS"]):
            for t in (.3, .43, .56, .69, .82, .93):
                x, v, y, r = P["along"](side, jar, pts, t)
                if not P["jar_room"](x, v) and (abs(x) > 1.6 or v < 4.6):
                    z = max(r, v - y)
                    k.ball("pink", x, y - r * .72, z + r * .72, .14, no_shadow=True)
