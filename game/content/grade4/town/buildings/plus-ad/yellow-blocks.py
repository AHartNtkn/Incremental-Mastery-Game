"""The yellow paint: every other block of the arch, the standing and the hanging alike."""
import runpy
from pathlib import Path


def draw(k):
    b = runpy.run_path(str(Path(__file__).with_name("building.py")))
    for i in b["YELLOW"]:
        b["stone"](k, "yellow", i, -.05, .4, b["IN"] + .12, colour="#ffeea2")
