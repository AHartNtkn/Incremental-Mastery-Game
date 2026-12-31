"""Golden honey running down from the iron, either side of the door."""


def draw(k):
    for x, a, b in ((-1.45, 1.0, .55), (1.45, .6, .95)):
        k.box("cheese", x, -.46, 2.95, .5, .1, .2)
        for dx, d in ((-.12, a), (.13, b)):
            k.box("cheese", x + dx, -.46, 3.1 - d, .24, .1, d)
            k.ball("cheese", x + dx, -.46, 3.1 - d, .15)
