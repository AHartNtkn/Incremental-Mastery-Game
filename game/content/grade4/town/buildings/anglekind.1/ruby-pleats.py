"""Every other fold of the fan, painted ruby red."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for i in range(0, S["PLEATS"], 2):
        S["pleat"](k, i, "red", S["INNER"], S["RIM"] - .04, .58, "#ff7a68")
