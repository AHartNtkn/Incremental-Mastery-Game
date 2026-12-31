"""Firs, and a little slate to write on."""


def draw(k):
    k.tree(-2.4, 1.8, kind="fir")
    k.tree(2.5, 2.6, kind="fir")
    k.box("lightwood", 0, 1, .7, 2.9, .2, 2.1)
    k.box("board", 0, .94, .9, 2.5, .1, 1.7, text="1+1", ink="chalk")
    for side in (-1, 1):
        k.leaning("lightwood", side * 1.2, 0, side * .9, 1, 1.05, .2, .2)
    k.bush(3.2, .5, r=.45)
