"""A sea-green scalloped frill all round the fan."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for i in range(S["PLEATS"]):
        S["pleat"](k, i, "teal", S["RIM"], S["R"], .58, "#55c8c0" if i % 2 else "#3a9c97", scallop=True)
