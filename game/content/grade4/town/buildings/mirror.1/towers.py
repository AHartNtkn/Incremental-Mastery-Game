"""A lookout turret at each end, with a pointed red roof."""


def draw(k):
    for x in (-4.45, 4.45):
        k.box("teal", x, -.05, 0, .8, .8, 4.9)
        k.box("white", x, -.1, 4.9, .95, .9, .25)
        k.cone("red", x, .3, 5.15, .5, 0, 1.6)
        for z in (1.4, 3.3):
            k.box("window", x, -.1, z, .35, .05, .6)
