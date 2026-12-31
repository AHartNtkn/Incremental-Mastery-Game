"""A ring of jewels set round the window's edge, the hanging pane's among them."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    mats = ("yellow", "pink")
    i = 0
    for angles, lift in (((138, 161, 184, 207, 230, 253, 282, 308, 331, 354, 17, 42), 0), ((72, 90, 108), H["LIFT"])):
        for a in angles:
            x, z = H["at"](2.14, a, lift)
            H["spot"](k, mats[i % 2], x, z, .2, .14, lift, no_shadow=True)
            i += 1
