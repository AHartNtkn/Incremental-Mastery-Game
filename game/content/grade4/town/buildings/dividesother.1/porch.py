"""A candy-striped awning and a red door."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    k.door(0, 0, 0, mat="red", step=False)
    k.awning(0, -.1, 2.35, 1.7, "red", "white", .8)
