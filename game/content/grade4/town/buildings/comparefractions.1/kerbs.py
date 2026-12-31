"""Red and white kerbs along both lanes, as on a racing track."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    n = 9
    w = 6.48 / n
    for y, z in ((-.16, B["H1"] - .02), (1.54, B["H2"] - .02)):
        for i in range(n):
            k.box("red" if i % 2 == 0 else "white", -3.38 + (i + .5) * w, y, z, w, .14, .22, no_shadow=True)
