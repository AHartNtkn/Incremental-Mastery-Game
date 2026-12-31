"""A red lacquer edge along the roof, with gold corners."""


def draw(k):
    k.box("red", 1.4, -.2, 3.35, 4.2, .12, .65)
    for x in (-.5, 3.35):
        k.box("brass", x, -.26, 3.35, .45, .1, .65)
