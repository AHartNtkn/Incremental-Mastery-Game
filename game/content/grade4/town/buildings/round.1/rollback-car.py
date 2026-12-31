"""Roll-Back Car: at 32, short of halfway, it rolls back down to 30."""
import runpy
from pathlib import Path
B = runpy.run_path(str(Path(__file__).with_name("building.py")))
top, DEEP, LOW = B["top"], B["DEEP"], B["LOW"]

LIFE = dict(does="push", at=(-3.3, .2, 2.5), face="right")


def draw(k):
    B["car"](k, -1.95, "32", "pink")
