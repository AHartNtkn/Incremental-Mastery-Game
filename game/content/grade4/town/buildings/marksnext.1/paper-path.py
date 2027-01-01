"""A long strip of typed paper rolling from the door to the street."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    def path():
        k.box("white", 0, -2.0, 0, 1.7, 1.15, .06, colour=P["PAPER"])
        for y, xs in ((-1.15, ((-.45, .4), (.25, .6))), (-1.5, ((-.3, .7), (.5, .3))), (-1.85, ((-.5, .3), (0, .4)))):
            for x, w in xs:
                k.box("black", x, y, .06, w, .12, .02, no_shadow=True)
    k.on_ground(path)
