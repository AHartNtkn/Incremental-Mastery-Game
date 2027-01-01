"""A teal edge along the landing, strung with lights."""


def draw(k):
    k.box("teal", 0, -.16, 2.65, 6.8, .3, .36)
    for i in range(8):
        k.ball("lamp", -2.95 + i * .843, -.24, 3.02, .19, no_shadow=True)
