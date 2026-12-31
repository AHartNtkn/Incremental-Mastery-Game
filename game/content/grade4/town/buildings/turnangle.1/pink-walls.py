"""The cardboard walls painted strawberry pink, round the windows and the door."""


def draw(k):
    for s in (-1, 1):
        k.box("pink", s * 1.27, -.04, .45, .42, .1, 2.0)        # between door and window
        k.box("pink", s * 2.93, -.04, .45, .36, .1, 2.0)        # the corner
        k.box("pink", s * 2.11, -.04, .45, 1.28, .1, .56)       # under the window
        k.box("pink", s * 2.11, -.04, 2.19, 1.28, .1, .26)      # over it
    k.box("pink", 0, -.04, 2.1, 2.12, .1, .35)
