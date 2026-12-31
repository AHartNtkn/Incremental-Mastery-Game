"""Both pans and their chains, turned to polished brass."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for s in P["SIDES"]:
        for side in P["SIDES"]:
            x0, z0 = s * P["PAN"], P["BEAM"] - .85
            x1, z1 = x0 + side * 1.45, P["LOW"] + .3
            for i in range(11):
                k.ball("yellow", x0 + (x1 - x0) * i / 10, 2.16, z0 + (z1 - z0) * i / 10, .15)
        P["pan"](k, s, "yellow", .04)
