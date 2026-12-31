"""A yellow stair tower, its windows climbing step by step under a red roof."""


def draw(k):
    k.box("yellowblock", -4.05, .6, 0, 1.4, 1.7, 6.4)
    k.box("cream", -4.05, .5, 6.4, 1.5, 1.9, .2)
    k.pyramid("redblock", -4.05, .5, 6.6, 1.5, 1.9, 1.3)
    k.box("cream", -4.05, .54, 0, .95, .1, 1.45)
    k.box("door", -4.05, .5, 0, .75, .06, 1.35)
    for i, (x, z) in enumerate(((-4.35, 2.0), (-4.05, 3.45), (-3.75, 4.9))):
        k.window(x, .6, z, .55, .8)
