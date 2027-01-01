"""Two stalls by the wall, each with some of every row: everything added together."""


def draw(k):
    for x in (-2.55, 2.55):
        k.box("lightwood", x, -.95, 0, 2.4, .85, .42)
        k.box("darkwood", x, -.99, .14, 2.44, .05, .12)
        for i, mat in enumerate(("red", "lightleaf", "orange")):
            k.ball(mat, x + (i - 1) * .76, -.55, .58, .36, .85)
