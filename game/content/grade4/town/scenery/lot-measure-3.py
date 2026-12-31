"""A tape measure, pulled out along the ground."""


def draw(k):
    k.disc("yellow", -1.6, 1.2, 1.5, 1.5, 1.4)
    k.disc("black", -1.6, 1.1, 1.5, .95, .2)
    k.disc("yellow", -1.6, 1.02, 1.5, .4, .2)
    k.box("ruler", 1, 1.4, .06, 5.2, 1, .12)
    k.box("metal", 3.6, 1.35, 0, .2, 1.1, .5)
    k.bush(2.6, 3.2, r=.55)
    k.tree(.8, 3.4, kind="tall", size=.8)
