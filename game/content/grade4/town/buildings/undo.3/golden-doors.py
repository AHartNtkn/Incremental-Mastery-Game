"""Undo multiplying: wide golden doors with two little panes."""


def draw(k):
    k.door(0, -.02, .55, w=1.5, h=1.9, mat="yellow", step=False)
    for x in (-.36, .36):
        k.box("window", x, -.22, 1.65, .4, .1, .75)
    k.box("darkwood", 0, -.22, .55, .1, .1, 1.9)
