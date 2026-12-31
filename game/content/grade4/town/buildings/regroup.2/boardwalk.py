"""A wooden boardwalk along the front."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.on_ground(lambda: k.box("lightwood", 0, -1.95, 0, 6.2, 1.85, .16))
    k.on_ground(lambda: k.box("darkwood", 0, -1.98, 0, 6.3, .14, .18))
