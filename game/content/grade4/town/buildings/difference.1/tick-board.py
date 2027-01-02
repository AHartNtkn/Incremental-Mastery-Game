"""One lamp board above the spectacles, with a tick over each eye."""


def draw(k):
    z = 6.88
    k.box("greenblock", 0, .1, z, 5.6, .14, 1.05)
    k.box("cream", 0, .08, z + .96, 5.7, .18, .12)
    for x in (-1.9, 1.9):
        for dx, dz in ((-.5, .35), (-.4, .25), (-.3, .15), (-.2, .05), (-.1, .15), (0, .25), (.1, .35), (.2, .45), (.3, .55), (.4, .65)):
            k.box("white", x + dx, .04, z + dz, .2, .04, .26, no_shadow=True)
