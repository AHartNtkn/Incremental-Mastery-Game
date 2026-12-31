"""Red banners with a gold mark at the ends of the wings' walls."""


def draw(k):
    for s in (-1, 1):
        for dx in (-.71, .71):
            x = s * 2.9 + dx
            k.box("red", x, .3, .5, .38, .1, 1.35)
            for side in (-.12, .12):   # its swallow tail
                k.box("red", x + side, .3, .22, .14, .1, .28)
            k.box("yellow", x, .24, 1.2, .18, .06, .32)
            k.box("yellow", x, .24, 1.75, .38, .06, .14)
