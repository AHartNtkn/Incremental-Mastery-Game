"""The great dial on the middle of the beam, its needle dead upright."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    z, Y = P["BEAM"] + .2, P["Y"]
    k.disc("brass", 0, Y - .6, z, 1.12, .35)
    k.disc("white", 0, Y - .7, z, .92, .12)
    for x, dz in ((-.75, 0), (.75, 0), (-.53, .53), (.53, .53), (-.53, -.53), (.53, -.53), (0, -.75)):
        k.box("black", x, Y - .76, z + dz - .1, .2, .06, .2)
    k.box("red", 0, Y - .78, z - .15, .22, .06, 1.1)
    k.disc("red", 0, Y - .82, z, .24, .1)
