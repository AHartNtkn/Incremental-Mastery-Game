"""A yellow front door under a great pink seashell."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    top, r = P["ARCH"]
    k.door(0, -.14, mat="yellow", step=False)
    for i in range(9):   # the shell: a fan of ribs
        import math
        a = math.radians(12 + 19.5 * i)
        for j in range(9):
            d = .1 + .62 * j / 8
            x, v = d * math.cos(a), 2.15 + d * math.sin(a) * .9
            k.ball("pink" if i % 2 else "cream", x, -.4 - .003 * i, v + .4, .09 + .09 * j / 8, no_shadow=True)
    k.ball("orange", 0, -.55, 2.15 + .55, .22)
