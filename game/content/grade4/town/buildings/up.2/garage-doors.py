"""Two big roll-up garage doors."""


def draw(k):
    for x in (-2.15, 2.15):
        k.box("cream", x, -.08, 0, 1.7, .08, 2.1)
        k.box("metal", x, -.14, 0, 1.45, .07, 1.9)
        for z in (.35, .75, 1.15):
            k.box("black", x, -.16, z, 1.45, .03, .08)
        k.box("window", x, -.17, 1.4, 1.0, .03, .35)
