"""Big Blue Gate: tall double doors in a frame of red blocks."""


def draw(k):
    for x in (-2.78, -1.22):
        k.box("redblock", x, -.2, 0, .42, .2, 1.9)
    k.box("redblock", -2.0, -.2, 1.9, 1.98, .2, .45)
    for x in (-2.29, -1.71):
        k.box("blue", x, -.22, 0, .55, .1, 1.9)
    for x in (-2.12, -1.88):
        k.box("brass", x, -.27, .85, .12, .05, .2)
