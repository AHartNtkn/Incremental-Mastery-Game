"""Yellow lips along both jaws, drawing the ">" of the open mouth."""


def draw(k):
    def line(x):
        return 6.8 - (x + 2.7) * .457 - .12

    k.leaning("yellow", -2.9, line(-2.9), 1.0, line(1.0), .38, .3, .1)
    for x, w in ((-1.5, 2.1), (2.1, 1.7)):
        k.box("yellow", x, -.08, 2.12, w, .08, .34)
    k.box("yellow", -2.85, .1, 2.02, .6, .08, .34)
