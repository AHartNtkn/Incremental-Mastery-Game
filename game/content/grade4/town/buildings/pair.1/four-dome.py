"""A tall round dome for the next hole, with its domino four."""


def draw(k):
    x = 2.2
    k.box("teal", x, 0, 5.3, 2.2, 1.2, 1.0)
    k.disc("teal", x, 0, 6.3, 1.1, 1.2)
    k.box("white", x, -.35, 5.9, 1.55, .15, 1.3)
    for a, b in ((-.36, .31), (.36, .31), (-.36, -.31), (.36, -.31)):
        k.box("navy", x + a, -.41, 6.55 + b - .2, .38, .05, .4)
