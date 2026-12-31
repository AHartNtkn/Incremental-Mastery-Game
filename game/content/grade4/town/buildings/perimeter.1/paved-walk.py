"""The whole walk paved in pale stone, all four sides, with a blue tile at each turn and the silver trail on top."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
STONE = "#b4abc2"
HALF = 4.4                  # clear of the towers
EDGE = .55                  # its front, behind the porch's roof and the battlements' teeth


def draw(k):
    H, D = B["H"], B["D"]
    lay = lambda x, y, w, d: k.box("cream", x, y, H, w, d, .03, colour=STONE, no_shadow=True)
    lay(0, EDGE, 2 * HALF, 1.1 - EDGE)
    lay(0, D - 1.3, 2 * HALF, 1.3)
    for s in (-1, 1):
        lay(s * (HALF + 3.6) / 2, 1.1, HALF - 3.6, D - 2.4)
    x, near, far = B["TRAIL"]
    for a in (-x, x):
        for b in (near, far):
            k.box("blue", a, max(EDGE, b - .3), H + .03, .66, .6, .02, no_shadow=True)
    B["trail"](k, H + .06)
