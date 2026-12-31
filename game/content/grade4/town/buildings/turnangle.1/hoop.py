"""A wooden hoop round the canvas, holding it tight."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.at(0, -H["FWD"])
    H["ring"](k, "wood", 2.48, H["R"], 0, 360, -.381, d=.381)
    # its brass screw, at the top
    k.box("brass", 0, -.55, H["CZ"] + 2.55 * H["TALL"], .5, .12, .28)
