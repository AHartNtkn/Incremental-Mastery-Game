"""A bright red double door in a broad white frame, with brass knobs and a brass step."""


def draw(k):
    k.box("white", 0, -.2, 0, 2.05, .05, 2.0)
    k.box("red", 0, -.28, 0, 1.3, .1, 1.8)
    k.box("cream", 0, -.3, 0, .12, .04, 1.8)
    for s in (-1, 1):
        k.box("brass", s * .26, -.34, .8, .16, .08, .22)
    k.box("brass", 0, -.36, 0, 2.0, .16, .18)
