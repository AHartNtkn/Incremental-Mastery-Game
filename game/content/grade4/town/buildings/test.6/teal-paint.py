"""The front painted pond-teal, round the windows and the door."""


def draw(k):
    for a, b in ((-2.3, -2.0), (-1.1, -.8), (.8, 1.1), (2.0, 2.3)):
        k.box("teal", (a + b) / 2, -.03, .5, b - a, .03, 1.55)
    for x in (-1.55, 1.55):
        k.box("teal", x, -.03, 1.82, .9, .03, .23)
