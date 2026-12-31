"""The sharp red nose, with a gold star on its point."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.cyl("metal", 0, P["CY"], P["TOP"], P["R"] + .05, .2)
    k.cone("red", 0, P["CY"], P["TOP"] + .2, P["R"], .06, 2.4)
    k.ball("yellow", 0, P["CY"], P["TOP"] + 2.65, .24)
