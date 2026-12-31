"""The left booth's striped tent roof."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    s["roof"](k, -1)
