"""Two round lit windows, one each side of the front door."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x in (P["MOUND"] - 15, P["MOUND"] + 11):
        P["sprite"](k, P["porthole"](x, 0), P["MOUND_Y"] - .04)
