"""Two more boxes wait their turn on the cat's shelf, one on the other."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x, z, w, h in ((-.6, 6.0, 1.35, .95), (-.65, 6.95, 1.05, .8)):
        k.box("bread", x, 1.0, z, w, .2, h)
        k.box("darkwood", x, .96, z, w, .08, .14)
        k.box("red", x, .96, z + .14, .26, .08, h - .14)
