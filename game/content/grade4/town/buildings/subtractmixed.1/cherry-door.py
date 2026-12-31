"""A cherry-red door with a round window in it."""

def draw(k):
    k.box("red", -2.4, -.19, 0, 1.2, .03, 1.52)
    k.disc("white", -2.4, -.23, 1.02, .36, .04)
    k.disc("window", -2.4, -.25, 1.02, .24, .02)
    k.box("yellow", -2.0, -.22, .65, .16, .03, .16)
