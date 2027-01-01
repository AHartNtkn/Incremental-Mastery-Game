"""Two great caterpillar tracks."""


def draw(k):
    for x in (-3.95, -.85):
        k.box("black", x, -.8, 0, .6, .9, 1.3)
        for side in (-1, 1):
            a = x + side * .3
            k.disc("black", a, -.8, .65, .65, .9)
            k.disc("metal", a, -.9, .65, .4, .1)
            k.disc("black", a, -.95, .65, .14, .1)
