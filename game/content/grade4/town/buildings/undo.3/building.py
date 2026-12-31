"""Undo multiplying: a little eraser tram with a ÷3 board, ready to rub out the chalk line it came along."""


def draw(k):
    for x in (-3.0, 3.0):
        k.disc("black", x, -.15, .4, .4, .4)
        k.disc("metal", x, -.22, .4, .16, .1)
    k.box("eraser", 0, 0, .55, 7.7, 3.2, 2.45)
    k.box("cream", 0, -.06, 3.0, 7.7, 3.2, .25)
    k.box("lightwood", 0, 0, 3.25, 7.7, 3.2, .35)
    k.door(0, 0, .55, w=1.1, h=1.8, step=False)
    k.box("tape", 0, -.75, 0, 1.8, .65, .3)
    k.windows((-2.55, 2.55), 0, 1.55, .65, .9)
    k.sign("\u00f73", 0, .4, 3.65, 1.6, 1.5, mat="board", ink="chalk", letter=2)
    k.cyl("metal", 0, 1.7, 3.6, .2, 1.7)
    k.box("metal", 0, 1.55, 5.1, 1.8, .35, .25)
