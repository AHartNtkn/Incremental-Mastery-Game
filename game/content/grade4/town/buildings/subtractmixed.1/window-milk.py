"""Pink gingham curtains and bottles of milk in both windows."""

def draw(k):
    for x in (-3.8, -1.0):
        k.box("pink", x, -.16, 1.33, 1.0, .03, .22)
        for side in (-.4, .4):
            k.box("pink", x + side, -.16, .8, .2, .03, .55)
        for a in (-.18, .18):
            k.box("white", x + a, -.19, .5, .26, .03, .45)
            k.box("pink", x + a, -.21, .5, .26, .02, .3)
            k.box("red", x + a, -.19, .95, .16, .03, .12)
