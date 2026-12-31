"""A tall wafer stick at each corner, with a cherry on top."""


def draw(k):
    for x in (-4.62, 4.62):
        k.box("bread", x, -.4, 0, .55, .45, 7.4)
        for i in range(8):
            k.box("card", x, -.44, .5 + .9 * i, .57, .06, .25)
        k.ball("red", x, -.2, 7.75, .36)
