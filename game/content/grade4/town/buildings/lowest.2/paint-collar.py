"""Yellow paint round the great point, ending in scallops where the wood begins."""
import math

import numpy as np


def draw(k):
    def paint(q):
        turn = np.arctan2(q[:, 0], 2.45 - q[:, 1]) / (math.pi / 3)   # in faces of the six-sided pencil
        u = (turn + .5) % 1 - .5
        edge = 8.6 - .55 * (1 - (2 * u) ** 2)
        lit = np.select([turn < -.5, turn > .5], [.14, .0], .08)
        return (q[:, 2] > edge).astype(int), np.where(q[:, 2] > edge, 0.0, lit)

    k.cyl("yellow", 0, 2.45, 7.15, 1.255, 1.45, land=(paint, [("yellow", "#ffe830"), ("bread", None)]))
