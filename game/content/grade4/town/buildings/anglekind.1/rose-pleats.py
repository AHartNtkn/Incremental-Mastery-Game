"""The folds between, painted rose pink."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for i in range(1, S["PLEATS"], 2):
        S["pleat"](k, i, "pink", S["INNER"], S["RIM"] - .04, .58, "#ffc2bc")
