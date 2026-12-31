"""Two red pennants at the back corners of the roof."""
import runpy
from pathlib import Path



H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.at(0, -H["FWD"])
    for s in (-1, 1):
        x = s * 3.05
        k.box("darkwood", x, 2.1, 3.25, .2, .2, 3.35)
        k.ball("brass", x, 2.1, 6.7, .24)
        k.poly("red", [((0, -1, 0), -2.05), ((0, 1, 0), 2.2), ((-s, 0, 0), -3.15),
                       ((s * .55, 0, .83), .55 * 3.15 + .83 * 6.5), ((s * .55, 0, -.83), .55 * 3.15 - .83 * 4.7)],
               (min(s * 3.1, s * 5.0), 2.05, 4.7), (max(s * 3.1, s * 5.0), 2.2, 6.5))
