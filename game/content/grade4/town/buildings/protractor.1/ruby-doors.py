"""Red double doors in a golden frame."""

def draw(k):
    k.box("brass", 0, -.18, 0, 1.6, .05, 1.84)
    for x in (-.33, .33):
        k.box("red", x, -.22, 0, .6, .05, 1.7)
    for x in (-.16, .16):
        k.box("lamp", x, -.25, .8, .14, .04, .24)
