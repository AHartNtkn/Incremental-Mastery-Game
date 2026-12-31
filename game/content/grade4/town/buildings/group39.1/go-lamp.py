"""The great green light with a tick: yes, that is enough."""


def draw(k):
    x = 2.8
    k.box("black", x, .55, 3.0, .26, .26, 1.6)
    k.disc("black", x, .45, 5.1, .62, .3)
    k.disc("green", x, .34, 5.1, .53, .1, colour="#a5da74", no_shadow=True)
    for i, up in enumerate((0, -1, -2, -1, 0, 1, 2)):      # the tick, a pixel a column
        k.box("white", x - .35 + i * .1, .2, 5.07 + up * .1414, .1, .02, .283, no_shadow=True)
