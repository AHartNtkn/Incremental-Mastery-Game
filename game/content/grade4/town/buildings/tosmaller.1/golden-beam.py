"""The beam and its end knobs, turned to gold."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for s in P["SIDES"]:
        P["arm"](k, s, "yellow", .04)
