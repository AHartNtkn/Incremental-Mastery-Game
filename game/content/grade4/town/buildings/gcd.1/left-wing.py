"""The left end of the sharpener, two storeys of it."""


def draw(k):
    s = -1
    k.box("red", s * 2.5, 0, 0, 1.4, 3.4, 4.8)
    for z in (2.45, 4.42):
        k.box("cream", s * 2.5, -.08, z, 1.4, 3.56, .28)
    k.rod("red", s * 2.5, 1.7, 4.8, 1.7, 1.4)
    k.rod("metal", s * 3.05, 1.7, 4.8, 1.78, .3)
    k.window(s * 2.5, 0, 3.05, .62, 1.2)
    for side in (-1, 1):
        k.box("yellow", s * 2.5 + side * .55, -.1, 2.95, .2, .12, 1.4)
    k.box("cream", s * 2.5, -.08, .45, 1.3, .12, 1.7)
    k.box("window", s * 2.5, -.14, .6, 1.06, .1, 1.4)
    k.box("cream", s * 2.5, -.18, .6, .14, .1, 1.4)
