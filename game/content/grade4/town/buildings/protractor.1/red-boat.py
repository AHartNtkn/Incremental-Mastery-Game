"""The plain boat becomes a great red swing boat with curled ends, gold knobs and lamps."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    W["boat"](k, "red", True)
