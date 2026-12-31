"""A set of pigeonholes with rolls of paper in it."""


def draw(k):
    k.box("lightwood", 0, .4, 0, 3, 1, 3.4)
    for i, x in enumerate((-.95, 0, .95)):
        for j, z in enumerate((.25, 1.3, 2.35)):
            k.box("darkwood", x, .34, z, .78, .1, .85)
            k.disc(("cream", "purple", "teal", "white")[(i + j * 2) % 4], x - .12, .1, z + .28, .24, .3)
    k.box("darkwood", 0, .3, 3.4, 3.3, 1.2, .2)
