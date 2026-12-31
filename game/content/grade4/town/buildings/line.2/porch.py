"""A pointed yellow roof over the front door."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.gable("yellow", S["DOOR"], -.3, 2.12, 1.9, .3, .66)
