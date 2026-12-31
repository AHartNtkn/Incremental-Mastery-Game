"""A games room built on at the side, with a railed balcony on top."""


def draw(k):
    k.box("teal", 2.35, 0, 0, 3.0, .8, 1.85)
    k.box("cream", 2.35, -.08, 1.8, 3.1, .95, .2)
    k.windows((1.65, 3.05), 0, .45, .9, 1.0)
    for x in (1.0, 1.9, 2.8, 3.7):
        k.box("red", x, 0, 2.0, .14, .14, .6)
    k.box("red", 2.35, -.02, 2.55, 2.9, .18, .16)
