"""Crystals that somebody grew."""


def draw(k):
    for x, y, r, h, m in ((-.2, 2.4, .9, 3.6, "purple"), (-1.5, 1.7, .6, 2.3, "bluechalk"), (1.2, 1.8, .7, 2.7, "pinkchalk"), (.2, 1, .45, 1.4, "bluechalk"), (2.4, 1.3, .42, 1.2, "purple"), (-2.6, 1.2, .4, 1.1, "pinkchalk")):
        k.turned(m, x, y, 0, r * 1.4, r * 1.4, h, .5)
        k.cone(m, x, y, h, r * .95, .02, r * 1.3)
    k.on_ground(lambda: k.cyl("metal", 0, 1.7, 0, 3.3, .1))
