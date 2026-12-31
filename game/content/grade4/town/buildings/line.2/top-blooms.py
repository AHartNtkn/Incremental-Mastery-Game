"""Three great flowers on the top step."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for p in S["UPPER"]:
        S["bloom"](k, *p)
