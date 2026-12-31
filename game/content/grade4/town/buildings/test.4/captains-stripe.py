"""The broad red band round the rocket under its nose, with three gold studs."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.cyl("red", 0, P["CY"], 8.3, P["R"] + .03, P["TOP"] - 8.45)
    for x in (-.8, 0, .8):
        P["circle"](k, "yellow", x, 8.55, .17, .1)
