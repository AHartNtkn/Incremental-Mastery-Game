"""One great wave rears up from the entrance and breaks over the tanks."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    x = P["TOWER"]
    k.box("blue", x, .16, 5.0, 2.04, 2.04, .45)
    path = ((2.9, 6.0, .95), (2.9, 6.2, .95), (2.35, 6.75, .95), (1.2, 7.6, .9), (.1, 8.15, .7), (-.6, 7.9, .45), (-.75, 7.65, .2))
    steps = []
    for (x0, z0, r0), (x1, z1, r1) in zip(path, path[1:]):
        steps += [(x0 + (x1 - x0) * t / 6, z0 + (z1 - z0) * t / 6, r0 + (r1 - r0) * t / 6) for t in range(6)]
    for a, z, r in steps:
        k.disc("blue", a, .2, z, r, .8)
    for a, z, r in steps[3:-3]:
        k.disc("water", a - .12, .12, z - .12, r * .42, .1, colour="#7bb4e0")       # light inside the wave
    for a, z, r in ((3.6, 6.2, .28), (3.3, 6.9, .3), (2.6, 7.45, .24), (1.65, 8.2, .3), (.6, 8.75, .3), (-.3, 8.65, .28), (-.95, 8.05, .25), (-.75, 7.75, .14)):
        k.ball("white", a, .1, z, r)
