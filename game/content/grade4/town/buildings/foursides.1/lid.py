"""The round red lid with its white handle."""
import runpy
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    z = s["H"]
    s["rounded"](k, "red", 0, z, 2.66, 1.3, -.25, 2.7)
    k.box("cream", 0, -.3, z, 2.66, .08, .22)
    for x in (-.45, .45):
        k.box("cream", x, 1.0, z + 1.3, .35, .4, .55)
    k.box("cream", 0, 1.0, z + 1.75, 1.25, .4, .35)
