"""The ground floor painted teal, with a striped awning over the door and shutters at the windows."""


def draw(k):
    X = -.4
    for left, right in ((-2.4, -.4 - 1.3 - .55), (X - 1.3 + .55, X - .8), (X + .8, X + 1.3 - .55), (X + 1.3 + .55, 1.6)):
        k.box("teal", (left + right) / 2, -.05, 0, right - left, .05, 2.02)
    for x in (X - 1.3, X + 1.3):
        k.box("teal", x, -.05, 0, 1.1, .05, .36)
        k.box("teal", x, -.05, 1.64, 1.1, .05, .38)
        for side in (-.66, .66):
            k.box("red", x + side, -.16, .45, .24, .1, 1.1)
    k.awning(X, -.1, 2.0, 1.7, "red", "cream", d=.5)
