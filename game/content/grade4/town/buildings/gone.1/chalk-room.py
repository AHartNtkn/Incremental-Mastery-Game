"""The same low room on the other side, only drawn."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    B["line"](k, 3.3, 2.85, 4.82, 2.3, -.25, .3)
    B["stroke"](k, 4.74, -.1, 0, .2, 2.3)
    B["stroke"](k, 4.0, -.1, 0, 1.6, .16)
    B["drawn"](k, 4.02, -.1, .55, .95, 1.15, .14, fill=False)
    B["stroke"](k, 4.02, -.1, .55, .1, 1.15)
    B["stroke"](k, 4.02, -.1, 1.08, .95, .1)
