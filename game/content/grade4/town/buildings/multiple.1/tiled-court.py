# A tiled court in front of the lab.
from pathlib import Path
import runpy

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    def tiles():
        for i in range(9):
            for j in range(2):
                k.box("teal" if (i + j) % 2 else "white", -3.2 + i * .8, -1.85 + j * .9, 0, .8, .9, .1)
    k.on_ground(tiles)
