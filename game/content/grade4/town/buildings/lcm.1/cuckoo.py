"""The cuckoo comes out."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    z = P["DOOR"]
    k.box("black", 0, -.2, z - .5, 1.28, .05, 1.05)
    k.ball("yellow", -.12, -.45, z - .05, .45)
    k.ball("yellow", .08, -.55, z + .34, .34)
    k.box("red", .5, -.72, z + .2, .38, .2, .24, no_shadow=True)
    k.box("black", .16, -.92, z + .38, .14, .06, .16, no_shadow=True)
