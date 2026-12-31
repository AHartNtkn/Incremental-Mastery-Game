"""The upstairs window that was taken, drawn back."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    x = B["HALF"] / 2
    for z, t in ((4.02, .2), (4.72, .17), (5.4, .22)):
        B["stroke"](k, x, -.1, z, 1.36, t)
    for dx, w in ((-.58, .2), (0, .12), (.58, .2)):
        B["stroke"](k, x + dx, -.1, 4.02, w, 1.58)
