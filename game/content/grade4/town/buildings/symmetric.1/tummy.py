"""The butterfly's stripes, and an upstairs window between them."""


def draw(k):
    for z, h in ((2.05, .42), (1.05, .42)):
        k.cyl("purple", 0, .9, z, 1.204, h)
    k.window(0, -.32, 2.55, .9, .7)
    k.box("cream", 0, -.5, 2.55, .2, .04, .7)
