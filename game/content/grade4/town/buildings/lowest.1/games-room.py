"""A games room built on at the side, with a railed balcony on top."""


def draw(k):
    k.box("teal", 2.78, 0, 0, 2.2, 1.0, 1.85)
    k.box("cream", 2.78, -.08, 1.8, 2.3, 1.15, .2)
    k.window(2.78, 0, .45, 1.3, 1.0)
    for x in (1.82, 2.46, 3.1, 3.74):
        k.box("red", x, 0, 2.0, .14, .14, .6)
    k.box("red", 2.78, -.02, 2.55, 2.1, .18, .16)
