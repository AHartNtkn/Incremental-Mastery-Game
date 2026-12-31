"""A watering can beside a barrel of rain."""


def draw(k):
    k.cyl("wood", -2, 2, 0, 1.2, 2.2)
    for z in (.4, 1.6):
        k.cyl("metal", -2, 2, z, 1.25, .16)
    k.cyl("water", -2, 2, 2.16, 1.05, .08)
    k.cyl("teal", 1.4, 1.6, 0, 1.1, 1.7)
    k.cyl("soil", 1.4, 1.6, 1.68, .9, .05)
    k.leaning("teal", 2.3, .5, 3.5, 2.3, 1.45, .28, .3)
    k.disc("metal", 3.6, 1.3, 2.4, .5, .3)
    k.leaning("teal", -.1, 2.1, .6, 2.1, 1.5, .2, .24)
    k.leaning("teal", -.1, .7, -.1, 2.1, 1.5, .2, .24)
    k.flowers(0, .3, w=2)
