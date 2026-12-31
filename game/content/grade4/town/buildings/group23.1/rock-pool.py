"""A rock pool with starfish, in front of the tanks."""


def draw(k):
    k.box("metal", -1.7, -1.9, 0, 3.8, 1.1, .3)
    k.box("water", -1.7, -1.72, .12, 3.4, .74, .2, colour="#8fd3f4")
    for x, mat in ((-2.75, "orange"), (-.65, "red")):
        for dx, dy, w, d in ((0, 0, .95, .2), (0, -.22, .25, .65), (-.28, -.32, .22, .22), (.28, -.32, .22, .22)):
            k.box(mat, x + dx, -1.35 + dy, .3, w, d, .08)
    for x, y, r in ((-3.6, -1.6, .26), (-3.35, -.95, .2), (.2, -1.6, .28), (-.05, -1.0, .18)):
        k.ball("metal", x, y, .2, r)
