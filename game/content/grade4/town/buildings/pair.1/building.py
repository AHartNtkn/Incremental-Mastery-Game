"""Not a factor, go on: a mouse's maze house. One hole is crossed out, and in the next one along a nose and whiskers show
that the mouse has gone on. Its upgrades add the first hole's whole tunnel, the domino domes that number the holes, and
the mouse itself."""


def draw(k):
    k.box("teal", 1.15, 0, 0, 4.5, 3, 2.5)
    k.box("navy", 1.2, -.08, 2.4, 4.6, 3.1, .25)
    k.door(0, 0, 0)
    for x in (0, 2.2):
        k.box("teal", x, 0, 2.5, 2.2, 1.2, 2.2)
        k.disc("teal", x, 0, 4.5, 1.1, 1.2)
        k.box("navy", x, -.1, 2.65, 1.62, .12, 1.85, no_shadow=True)
        k.disc("navy", x, -.1, 4.5, .81, .12, no_shadow=True)
    # not this one
    k.leaning("red", -.55, 3.35, .55, 4.45, -.32, .36, .1)
    k.leaning("red", -.55, 4.45, .55, 3.35, -.34, .36, .1)
    # gone on to the next: just two eyes, a nose and whiskers
    x = 2.2
    k.ball("white", x, -.3, 3.45, .46)
    k.ball("pink", x, -.78, 3.62, .22)
    for t in (-1, 1):
        k.ball("white", x + t * .3, -.3, 4.4, .2, no_shadow=True)
        k.ball("black", x + t * .3, -.52, 4.4, .1, no_shadow=True)
        for dz in (.35, -.15):
            k.leaning("white", x + t * .3, 3.55, x + t * .95, 3.55 + dz, -.8, .12, .06, no_shadow=True)
