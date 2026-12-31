"""Divide and see what is left: an octopus on its wooden lab, sharing eight gumballs among eight arms, one each and none left."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    w = 2 * P["HALF"]
    # the lab, still bare
    k.box("lightwood", 0, 0, 0, w, 3.0, 3.4)
    k.box("metal", 0, -.2, 3.4, w + .3, 3.2, .45)
    k.door(0, 0, w=1.0, h=1.6, mat="door")
    for side in (-1, 1):
        x, v = side * P["PORT"][0], P["PORT"][1]
        k.disc("cream", x, -.1, v + .1, .55, .1)
        k.disc("window", x, -.16, v + .16, .38, .1)
    for side in (-1, 1):
        for jar, pts in P["ARMS"]:
            for i in range(101):
                x, v, y, r = P["along"](side, jar, pts, i / 100)
                k.ball("purple", x, y, max(r, v - y), r, no_shadow=True)
    # one gumball in every arm
    for side in (-1, 1):
        for (x, v, y), _ in P["ARMS"]:
            k.ball("orange", side * (x - .1), y + .8, v - .15 - y - .8, .48)
    # the head
    k.ball("purple", *P["H"], P["R"])
    face = P["face"]
    for s in (-1, 1):
        face(k, "white", s * .72, -.15, .6)
        face(k, "black", s * .66, -.3, .34, .5)
        face(k, "white", s * .66 - .1, -.18, .11, .85)
        face(k, "pink", s * 1.3, -.95, .27, -.1)
    for x, v in ((-.4, -.98), (-.21, -1.15), (0, -1.2), (.21, -1.15), (.4, -.98)):
        face(k, "black", x, v, .13)
