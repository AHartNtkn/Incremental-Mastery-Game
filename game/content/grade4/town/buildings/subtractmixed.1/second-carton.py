"""A second whole carton on the roof."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["carton"](k, S["SECOND"])
    S["label"](k, S["SECOND"])
