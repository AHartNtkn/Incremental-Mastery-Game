"""A yellow submarine surfaces on the top tank, blowing bubbles."""


def draw(k):
    x, z = -2.35, 7.45                                      # it has surfaced on the top tank
    k.box("yellow", x, .3, z, 1.3, .5, .75, colour="#ffeea2")
    for side in (-.65, .65):
        k.disc("yellow", x + side, .3, z + .38, .42, .5, colour="#ffeea2")
    k.box("yellow", x + .35, .35, z + .5, .6, .4, .65, colour="#ffeea2")        # its tower and periscope
    k.box("red", x + .5, .4, z + .5, .24, .14, .95)
    for dx in (-.55, 0, .55):
        k.disc("white", x + dx, .24, z + .4, .2, .06)
        k.disc("navy", x + dx, .2, z + .4, .1, .04)
    for a, up, r in ((-.98, .15, .11), (-.85, .5, .16)):
        k.ball("white", x + a, .5, z + up, r, no_shadow=True, colour="#ffffff")
