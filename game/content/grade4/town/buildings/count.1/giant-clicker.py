"""The clicker grown giant: a brass-ringed steel drum with a great red button, a finger loop and a wind-back knob."""
import math
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    cz = P["CZ"]
    k.box("metal", 0, .7, 2.9, 1.6, .8, cz - 5.0)
    k.disc("metal", 0, .35, cz, 2.6, 1.5)
    k.disc("brass", 0, .31, cz, 2.52, .1)
    k.disc("white", 0, .27, cz, 2.2, .1)
    P["three"](k, cz, 2.5, 3.5, -.1)
    k.cyl("brass", 0, 1.1, cz + 2.3, .6, .5)
    k.cyl("metal", 0, 1.1, cz + 2.8, .34, .7)
    k.cyl("red", 0, 1.1, cz + 3.4, 1.05, .55)
    k.rod("metal", 2.8, 1.0, cz, .3, .5)
    k.rod("brass", 3.25, 1.0, cz, .72, .45)
    for i in range(48):
        a = i / 48 * 2 * math.pi
        k.ball("brass", -2.9 + .7 * math.cos(a), .9, cz + .72 * math.sin(a), .2)
