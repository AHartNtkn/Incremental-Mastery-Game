"""The tanks' ends swell out into great round glass, so that the whole side ripples."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    edge, r = P["CX"] - 2.5, P["R"]                        # where the plain tanks end
    for z, out in zip(P["FOOT"], (.25, .45, .25, .45)):
        for j in range(11):                                # half a round, a row of pixels at a time
            h = (j + .5) * 2 * r / 11
            a = round((.04 + out * (1 - ((h - r) / r) ** 2) ** .5) * 10) / 10
            foot = z + j * 2 * r / 11
            k.box("water", edge - a / 2, .04, foot, a, 1.86, 2 * r / 11 + .001, colour="#a5e0f5")
            k.box("white", edge - a + .05, .0, foot, .1, .02, 2 * r / 11 + .001, colour="#ffffff")      # its shining rim
