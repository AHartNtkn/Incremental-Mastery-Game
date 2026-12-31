"""The walls painted sea teal, round the windows and the door."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    def inside(x, v):
        return not (P["porthole"](x, v) or P["doorway"](x, v) or v < P["wave"](x))
    P["paint"](k, "teal", inside, -P["HALF"], P["HALF"], 0, 3.2)
