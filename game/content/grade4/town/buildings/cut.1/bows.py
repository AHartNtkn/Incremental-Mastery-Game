"""A great bow on top of each reel."""


def draw(k):
    for x in (-5.0, 5.0):
        for side in (-1, 1):
            k.ball("pink", x + side * .45, -.2, 6.65, .55, .8)
        k.ball("red", x, -.55, 6.5, .36)
