"""The front of the house painted white, with a red-shuttered window each side of the door."""


def draw(k):
    for s in (-1, 1):
        k.box("white", s * 1.45, .12, 0, 1.0, .18, 1.9)
        x = s * 1.46
        k.window(x, .12, .6, .4, .95)
        for side in (-.4, .4):
            k.box("red", x + side, .04, .45, .18, .09, 1.24)
