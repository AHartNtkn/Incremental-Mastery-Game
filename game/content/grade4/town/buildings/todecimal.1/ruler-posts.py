"""A little ruler standing at each end of the house, with a little blue cap."""


def draw(k):
    for s in (-1, 1):
        x = s * 4.66
        k.box("yellow", x, -.1, 0, .62, .8, 3.5, colour="#ffe13a")
        for i in range(1, 6):
            k.box("darkwood", x - .1, -.14, i * .56, .42, .06, .14)
        k.box("cream", x, -.16, 3.5, .66, .9, .22)
        k.pyramid("blue", x, -.16, 3.72, .66, .9, .55)
