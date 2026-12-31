"""A painted edge round the dance floor, with little lights set along its front."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    def edge():
        for side in (-1, 1):
            for i in range(len(W["OUTER"]) - 1):
                W["flat"](k, "purple", [(side * x, y) for x, y in (W["OUTER"][i], W["OUTER"][i + 1], W["INNER"][i + 1], W["INNER"][i])], .08, .02)
        for side in (-1, 1):
            for x in (.8, 2.3, 3.6):
                W["flat"](k, "lamp", W["oval"](side * x, -1.82, .3, .15, n=16), .1, .03)
    k.on_ground(edge)
