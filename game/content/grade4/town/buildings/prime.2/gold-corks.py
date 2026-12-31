"""The four corks turn into golden stoppers."""


def draw(k):
    for x in (-3.38, -2.42, 2.42, 3.38):
        k.cyl("brass", x, 1.6, 7.8, .36, .3)
        k.ball("yellow", x, 1.6, 8.25, .33)
