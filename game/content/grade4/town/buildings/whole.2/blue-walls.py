"""The bare depot wall painted sky-delivery blue, with a yellow band."""


def draw(k):
    for x, w in ((-1.55, 1.3), (1.55, 1.3)):
        k.box("blue", x, -.02, 0, w, .02, 1.75)
        k.box("yellow", x, -.035, .12, w, .02, .2)
    for s in (-1, 1):
        k.box("blue", s * .85, -.02, 0, .12, .02, .9)
