"""White paper trim: the ledges under the tents, and the frames of the door and windows."""
import runpy
from pathlib import Path

T = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    T["repaint"](k, "trim", "cream")
