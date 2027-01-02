"""A painted band of diamonds along the top of the walls."""


def draw(k):
    for side in (-1, 1):
        k.box("cream", side * 3.19, -.1, 2.0, 2.5, .1, .75)
        for i, mat in enumerate(("red", "teal", "red")):
            x = side * (2.37 + i * .82)
            for j, w in enumerate((.2, .5, .7, .5, .2)):
                k.box(mat, x, -.16, 2.04 + j * .134, w, .06, .134)
