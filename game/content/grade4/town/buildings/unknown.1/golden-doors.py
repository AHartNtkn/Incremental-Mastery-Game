"""Golden double doors with panels."""


def draw(k):
    k.box("cream", 0, -.12, 0, 2.3, .12, 1.85)
    for s in (-1, 1):
        k.box("yellow", s * .52, -.22, 0, .94, .12, 1.65, colour="#fffa60")
        for z in (.2, .95):
            k.box("yellow", s * .58, -.26, z, .5, .06, .5, colour="#ff9c50")
    k.box("darkwood", 0, -.28, 0, .12, .06, 1.65)
