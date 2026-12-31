"""Flower boxes along every upper floor."""


def draw(k):
    for x, n in ((-2.55, 3), (2.55, 2)):
        for i in range(1, n):
            y, z = i * .1, i * 2.2
            k.box("cream", x, y - .3, z + .36, 2.3, .3, .16)
            for dx in (-.65, .65):
                k.box("leaf", x + dx, y - .42, z + .46, .95, .14, .16)
                for j, m in enumerate(("yellow", "pink", "yellow")):
                    k.ball(m, x + dx - .3 + j * .3, y - .42, z + .62, .18)
