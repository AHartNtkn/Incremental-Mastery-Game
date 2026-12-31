"""The front door's post is painted, with a glowing window over a red door."""


def draw(k):
    k.box("purple", 0, -.06, 0, 1.7, .04, 2.85)
    k.door(0, -.06, w=1.2, h=1.8, mat="red", step=False)
    k.box("cream", 0, -.19, 2.08, 1.16, .04, .74, no_shadow=True)
    k.box("lamp", 0, -.21, 2.18, .96, .02, .54, no_shadow=True)
    k.box("purple", 0, -.23, 2.18, .1, .02, .54, no_shadow=True)
