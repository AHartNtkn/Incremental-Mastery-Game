"""Golden Roof: yellow blocks across the roof and a red edge along the front."""


def draw(k):
    k.box("yellow", -.05, 0, 4.0, 6.6, 2.45, .02)
    k.box("redblock", -.05, -.16, 3.7, 6.6, .16, .34)
    k.box("cream", -.05, -.2, 4.0, 6.6, .2, .1)
