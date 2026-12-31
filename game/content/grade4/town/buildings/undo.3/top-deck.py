"""Undo multiplying: the tram's top deck, with its own blind, rounded roof and tall trolley pole."""


def draw(k):
    k.box("lightwood", 0, .55, 3.6, 7.2, 2.3, 1.95)
    k.windows((-2.8, -1.7, 1.7, 2.8), .55, 3.95, .75, 1.1)
    k.box("red", 0, .4, 5.55, 7.0, 2.6, .3)
    k.rod("lightwood", 0, 1.7, 5.85, .95, 6.4)
    for s in (-1, 1):
        k.ball("lightwood", s * 3.2, 1.7, 5.85, .95)
    k.sign("\u00f73", 0, .35, 3.65, 2.0, 1.7, mat="board", ink="chalk", letter=2)
    k.cyl("metal", 0, 1.7, 6.6, .42, .5)
    k.cyl("metal", 0, 1.7, 7.0, .22, 2.6)
    k.leaning("metal", -1.1, 8.3, 0, 9.3, 1.6, .24, .2)
    k.leaning("metal", 1.1, 8.3, 0, 9.3, 1.6, .24, .2)
    k.box("metal", 0, 1.55, 9.55, 3.0, .35, .3)
    for s in (-1, 1):
        k.ball("lamp", s * 1.55, 1.65, 9.7, .34)
