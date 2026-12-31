"""A big strawberry label on the standing carton."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["label"](k, S["FIRST"])
