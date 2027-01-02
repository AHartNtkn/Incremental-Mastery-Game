"""A curtain half drawn across the bottom bunk, on a brass rail, with somebody peeking round it."""


def draw(k):
    k.box("purple", -2.2, -.16, .9, 1.5, .1, 1.85)
    for i in range(3):
        k.cyl("purple", -2.7 + i * .5, -.16, .9, .24, 1.85)
    k.box("yellow", -1.62, -.44, 1.5, .36, .04, .3, no_shadow=True)
    k.rod("brass", -1.92, -.2, 2.82, .09, 2.08)
