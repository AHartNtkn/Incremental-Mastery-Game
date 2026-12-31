"""An arch of blocks to walk under."""


def draw(k):
    for side, mat in ((-1, "blueblock"), (1, "redblock")):
        k.box(mat, side * 2.2, 1.2, 0, 1.4, 1.4, 2.62)
        k.bush(side * 3.4, .7, mat="lightleaf")
    k.box("yellowblock", 0, 1.1, 2.62, 6.1, 1.6, .88)
    k.gable("green", 0, 1.1, 3.5, 2.8, 1.6, 1.2)
    k.tree(-.1, 4.6, kind="round", size=.9)
