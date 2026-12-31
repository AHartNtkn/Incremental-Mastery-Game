"""Story Balcony: high on the left, railed with pencil stubs, with a parasol and a big open book."""

LIFE = dict(does="story", at=(-3.15, 1.4, 4.75), face="left")


def draw(k):
    k.leaning("wood", -2.55, 3.75, -3.8, 4.5, 1.6, .22, .25)
    k.box("lightwood", -3.6, .9, 4.5, 2.1, 1.7, .25)
    k.box("cream", -3.6, .86, 4.5, 2.14, .1, .25)
    for i in range(5):
        k.pencil(-4.5 + .45 * i, 1.0, 4.75, .6, "yellow", .12)
    k.box("cream", -3.6, .95, 5.1, 2.1, .1, .1)
    # a tall pile of stories
    for i, mat in enumerate(("blue", "yellow", "green")):
        x, w, z = -4.1 + (.0, .12, -.05)[i], 1.0 - .1 * i, 4.75 + .36 * i
        k.box(mat, x, 1.6, z, w, .7, .34)
        k.box("cream", x + .1, 1.55, z + .1, w - .2, .1, .14)
    k.cyl("wood", -3.7, 2.4, 4.75, .08, 2.5)
    k.cone("red", -3.7, 2.3, 7.2, .9, .08, .6)
    k.cone("cream", -3.7, 2.3, 7.18, .92, .68, .14)
