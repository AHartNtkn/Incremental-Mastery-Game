"""Stout striped pillars and a heavy beam with a gold band across them."""


def draw(k):
    for x in (-2.3, 2.3):
        for i in range(7):
            k.box("yellow" if i % 2 == 0 else "red", x, .5, 3.65 + i * .45, .56, .5, .45)
    k.box("red", 0, .4, 6.8, 5.3, .8, .75)
    k.box("yellow", 0, .36, 7.03, 5.3, .06, .28)
    for x in (-2.35, 2.35):
        k.ball("yellow", x, .3, 7.18, .32)
