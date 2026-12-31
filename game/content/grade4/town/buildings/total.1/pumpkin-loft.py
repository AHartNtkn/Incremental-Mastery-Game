"""The third row: a loft at the back, one place further along again, with pumpkins under a market gable."""

C, H = 1.3, 3.0


def draw(k):
    k.box("blue", C, 3.0, H, 5.4, 1.45, 1.9)
    k.box("cream", C, 2.95, H + 1.75, 5.5, .1, .15)
    # the gable behind the row
    top = H + 1.9
    k.gable("blue", C, 4.15, top, 5.4, .3, 2.7, ridge="y")
    for s in (-1, 1):
        for i in range(6):
            a, b = i / 6, (i + 1) / 6
            x0, z0, x1, z1 = C + s * 2.75 * (1 - a), top + 2.75 * a, C + s * 2.75 * (1 - b), top + 2.75 * b
            k.leaning("red" if i % 2 == 0 else "white", x0, z0, x1, z1, 4.0, .42, .2)
    k.disc("cream", C, 4.05, top + 1.6, .5, .1)
    k.disc("window", C, 4.0, top + 1.6, .34, .1)
    k.box("lightwood", C, 3.0, top, 5.3, .14, .45)
    k.box("soil", C, 3.14, top, 5.2, .8, .25)
    for i in range(4):
        x = C + (i - 1.5) * C
        k.ball("orange", x, 3.45, top + .65, .58, .82)
        k.box("leaf", x, 3.4, top + 1.0, .22, .2, .3)
    for x in (-.35, 1.3, 2.95):
        k.window(x, 3.0, 3.45, .7, .75)
