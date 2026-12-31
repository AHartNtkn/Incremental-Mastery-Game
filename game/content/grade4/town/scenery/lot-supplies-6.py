"""Paper trays, stacked and full."""


def draw(k):
    for i, m in enumerate(("purple", "teal", "orange")):
        z = i * 1.15
        k.box(m, -.4, .8, z, 4.6, 2.6, .16)
        k.box("white", -.4, .9, z + .16, 4, 2.2, .3)
        for side in (-1, 1):
            k.box(m, -.4 + side * 2.25, .8, z, .16, 2.6, 1.15)
    k.box("purple", -.4, .8, 3.45, 4.66, 2.6, .14)
    k.turned("lined", -.4, 2, 3.6, 2.8, 2, .1, .2)
    k.pencil(2.9, 1.2, 0, 3.2, "teal")
    k.bush(-3.4, .7, r=.42)
