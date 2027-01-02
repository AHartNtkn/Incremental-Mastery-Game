"""An attic on the left: a gabled loft, joined to the rack by its own wall and roof."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    s = -1
    k.box("teal", s * 2.5, 2.2, 3.6, 1.76, 1.0, 1.4)          # the wall from the rack to the loft
    k.gable("purple", s * 2.55, 2.0, 5.0, 1.86, 1.4, .8, ridge="x")
    k.box("teal", s * 4.3, .9, 3.6, 2.2, 2.3, 1.5)
    k.gable("purple", s * 4.3, .7, 5.1, 2.7, 2.7, 1.4)
    k.disc("cream", s * 4.3, .82, 4.35, .55, .1)
    k.disc("window", s * 4.3, .76, 4.35, .38, .1)
