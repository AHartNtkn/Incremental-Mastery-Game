"""A big blue tiled roof over the back of the house, behind the top dog."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    z = B["H2"] + .2
    k.gable("blue", -.28, 2.4, z, 6.3, 1.9, 2.5, ridge="x", no_shadow=True)
    for i in range(1, 4):
        k.box("navy", -.28, 2.4 + .95 * i / 4 - .06, z + 2.5 * i / 4 - .02, 6.3, .1, .14, no_shadow=True)
    k.box("cream", -.28, 3.25, z + 2.36, 6.42, .22, .24, no_shadow=True)
