"""The front painted basil green, under three red and white awnings."""


def draw(k):
    k.box("green", 0, -.03, 1.25, 6.2, .03, 2.15)
    k.awning(0, 0, 3.45, 2.2, "red", "white", d=.5)
    for x in (-2.05, 2.05):
        k.awning(x, 0, 3.45, 1.8, "red", "white", d=.5)
