"""The great > on the bridge, under battlements."""


def draw(k):
    k.box("cream", 0, .4, 2.84, 2.1, .6, 2.9)
    k.box("navy", 0, .32, 3.0, 1.84, .1, 2.58)
    k.leaning("yellow", -.62, 5.32, .7, 4.3, .18, .38, .14, no_shadow=True, colour="#ffdc20")
    k.leaning("yellow", -.62, 3.28, .7, 4.3, .18, .38, .14, no_shadow=True, colour="#ffdc20")
    for x in (-.8, 0, .8):
        k.box("cream", x, .4, 5.74, .45, .6, .4)
