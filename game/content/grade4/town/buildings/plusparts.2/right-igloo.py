"""An igloo beside the house, on the right."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    runpy.run_path(str(Path(__file__).with_name("igloo.py")))["igloo"](k, 3.36, S)
