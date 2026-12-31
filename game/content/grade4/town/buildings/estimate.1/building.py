"""A little magic theatre of bare wood: two sheets of cloth hide the last digits, so you guess from the first."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("lightwood", 0, 0, 0, 8.0, 2.6, 6.7, colour="#e4bd83")
    P["roof"](k, "card")
    P["ledge"](k, "darkwood")
    k.door(0, 0, 0)
    for x in (-2.6, 2.6):
        k.window(x, 0, .65, 1.0, 1.2)
    P["shutters"](k, "darkwood")
    P["lanterns"](k, "metal")

    # the little stage, flat on the upper floor
    k.box("darkwood", 0, -.02, 3.3, 6.3, .02, 2.4)
    for d, x in (("1", -2.5), ("5", -1.5), ("6", -.5), ("÷", .55), ("3", 1.6), ("2", 2.6)):
        k.box("white", x, -.04, 3.6, .9, .02, 1.8, text=d, ink="black", letter=2)
    for x in (-.5, 2.6):
        k.box("red", x, -.07, 3.55, 1.04, .03, 1.95, colour=P["DEEP"], no_shadow=True)
        for fold in (-.3, .2):
            k.box("red", x + fold, -.085, 3.55, .2, .02, 1.95, colour="#c34a48", no_shadow=True)
    k.box("black", 0, -.09, 5.5, 6.3, .02, .14)

    # the magician's hat
    k.cyl("black", 0, 1.1, 7.3, 1.75, .22)
    k.cyl("black", 0, 1.1, 7.5, 1.2, 1.5)
    k.cyl("black", 0, 1.1, 9.0, 1.32, .18)
