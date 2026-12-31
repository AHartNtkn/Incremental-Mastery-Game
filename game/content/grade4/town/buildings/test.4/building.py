"""The rocket's first day: a small launch hall with the white rocket on it, nine round windows in three rows, four lit
yellow and five green, and two squat fuel drums with a 4 and a 5 on them."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))
CY, R, DECK, FOOT, TOP = (P[n] for n in ("CY", "R", "DECK", "FOOT", "TOP"))


def draw(k):
    # the launch hall and its pad
    k.box("metal", 0, 0, 0, 5.2, 3.4, 2.5)
    k.box("eraser", 0, -.12, 2.5, 5.5, 3.64, .4)
    k.door(0, 0, 0, mat="red")
    for x in (-1.75, 1.75):
        k.window(x, 0, .65, .6, 1.0)
    # the drums
    for x, d in ((-P["TANK"], "4"), (P["TANK"], "5")):
        k.cyl("metal", x, .95, 0, .8, 1.75)
        k.box("white", x, .02, .2, 1.0, .2, 1.45, text=d, ink="navy", letter=2)
    # the rocket, on three short legs, with a flat cap
    for x in (-.85, .85):
        k.box("black", x, CY - .7, DECK, .3, .3, FOOT - DECK)
    k.cyl("metal", 0, CY, DECK + .2, .6, FOOT - DECK)
    k.cyl("white", 0, CY, FOOT, R, TOP - FOOT)
    k.cone("metal", 0, CY, TOP, R, .1, 2.0)
    # two little fins
    for s in (-1, 1):
        k.box("red", s * 1.45, CY - .45, DECK, .3, .4, 1.6)
    # nine windows: four filled from the left drum, five from the right
    for row in range(3):
        for col in range(3):
            i = row * 3 + col
            x, z = (col - 1) * .91, 4.85 + row * 1.33
            P["circle"](k, "navy", x, z, .41, .06)
            P["circle"](k, "lamp" if i < 4 else "teal", x, z, .29, .12, colour="#ffff50" if i < 4 else "#4fd6b8")
