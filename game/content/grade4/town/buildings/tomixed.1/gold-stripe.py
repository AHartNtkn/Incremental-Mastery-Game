"""The bar's label: one gold band across the wrapper."""


def draw(k):
    k.box("yellow", 0, -.05, 2.0, 5.2, .08, .5, colour="#ffeea2")
    for z in (2.0, 2.4):
        k.box("cream", 0, -.08, z, 5.2, .06, .1, colour="#ffeea2")
