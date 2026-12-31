"""The wooden ground floors painted in their columns' colours, round the windows."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x, mat in ((B["X"][0], "blueblock"), (B["X"][2], "greenblock")):
        def patch(x0, x1, z0, z1):
            k.box(mat, x + (x0 + x1) / 2, -.03, z0, x1 - x0, .03, z1 - z0, no_shadow=True)
        patch(-1.2, -.73, .3, 1.75)
        patch(.73, 1.2, .3, 1.75)
        patch(-.73, .73, .3, .34)
        patch(-.73, .73, 1.66, 1.75)
