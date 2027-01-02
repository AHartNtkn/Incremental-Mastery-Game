"""A great golden pennant for the winner."""


def draw(k):
    x, a = -2.55, 6.6
    for i, w in enumerate((.55, 1.15, 1.8, 1.15, .55)):
        k.box("yellow", x + .1 + w / 2, .97, a + 2.75 + i * .29, w, .1, .29, colour="#ffdc20", no_shadow=True)
    k.ball("brass", x, 1.05, a + 4.4, .2)
