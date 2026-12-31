"""A splashy white wave painted along the foot of the walls."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    def inside(x, v):
        return v < P["wave"](x) and not (P["doorway"](x, v) or P["porthole"](x, v))
    P["paint"](k, "bluechalk", inside, -P["HALF"], P["HALF"], 0, .9)
    P["paint"](k, "white", lambda x, v: inside(x, v) and v > P["wave"](x) - .19, -P["HALF"], P["HALF"], 0, .9, y=-.04)
