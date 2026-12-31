"""Three plump pillows, one to each pair of sleepers."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for c in P["PAIRS"]:
        k.box("white", c, 1.35, 4.0, 1.4, .35, 1.9)
        for s in (-1, 1):
            k.disc("white", c + s * .62, 1.36, 4.6, .24, .34)
            k.disc("white", c + s * .66, 1.34, 5.66, .26, .36)
