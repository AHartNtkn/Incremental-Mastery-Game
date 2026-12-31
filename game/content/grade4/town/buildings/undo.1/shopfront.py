"""The front painted cherry red, with a window and a striped awning on each side of the door."""


def draw(k):
    for s in (-1, 1):
        k.box("red", s * 1.76, -.04, 0, 1.88, .04, 1.3)
        k.box("cream", s * 1.76, -.08, 1.2, 1.88, .04, .12)
        k.window(s * 1.75, -.06, .3, 1.1, .7)
        k.awning(s * 1.75, -.06, 1.34, 1.5, "yellow", "white", d=.4)
