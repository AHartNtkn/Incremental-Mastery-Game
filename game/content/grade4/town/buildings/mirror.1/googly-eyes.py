"""Great round eyes on the crab's two stalks."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    z = S["TOP"] - 1.95 * S["TH"]
    for x, look in ((-.62, .12), (.62, -.12)):
        k.ball("white", x, -.1, z, .58, no_shadow=True)
        k.ball("black", x + look, -.62, z - .05, .25, no_shadow=True)
