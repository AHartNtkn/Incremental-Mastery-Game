"""The ground floor painted teal, with a striped awning over the door and red sills under the windows."""


def draw(k):
    X = -.85
    for x, w in ((X - 1.5, .1), (X - .82, .06), (X + .82, .06), (X + 1.5, .1)):
        k.box("teal", x, -.05, 0, w, .05, 2.02)
    for x in (X - 1.12, X + 1.12):
        k.box("teal", x, -.05, 0, .9, .05, .36)
        k.box("teal", x, -.05, 1.64, .9, .05, .38)
        k.box("red", x, -.2, .22, .86, .16, .2)
    k.awning(X, -.1, 2.0, 1.7, "red", "cream", d=.5)
