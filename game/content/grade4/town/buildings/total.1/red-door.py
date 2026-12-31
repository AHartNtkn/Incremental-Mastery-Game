"""A red double door in a round-topped frame."""


def draw(k):
    k.box("cream", 0, -.2, 0, 1.9, .2, 1.95)
    for x, w in ((0, 1.6), (0, 1.1)):
        k.box("cream", x, -.22, 1.95 if w > 1.2 else 2.12, w, .2, .18)
    k.box("red", 0, -.28, 0, 1.4, .1, 1.85)
    k.box("cream", 0, -.32, 0, .12, .06, 1.85)
    for s in (-1, 1):
        k.ball("yellow", s * .24, -.34, .9, .13)
