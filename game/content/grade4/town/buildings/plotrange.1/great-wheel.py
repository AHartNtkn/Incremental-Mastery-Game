"""The lift's frame painted purple, and a great brass wheel on top of it."""


def draw(k):
    s = .5
    for x in (s - 1.45, s + 1.45):
        k.box("purple", x, 1.38, 3.0, .45, .6, 5.3)
    k.box("purple", s, 1.36, 7.9, 3.36, .62, .5)
    k.disc("brass", s, 1.3, 9.15, 1.15, .3)
    k.disc("navy", s, 1.2, 9.15, .82, .1)
    for dx, dz in ((1.6, .18), (.18, 1.6)):
        k.box("brass", s, 1.1, 9.15 - dz / 2, dx, .1, dz)
    k.disc("brass", s, 1.0, 9.15, .3, .12)
    for x in (s - .95, s + .95):
        k.box("black", x, .8, 6.9, .14, .14, 2.2, no_shadow=True)
