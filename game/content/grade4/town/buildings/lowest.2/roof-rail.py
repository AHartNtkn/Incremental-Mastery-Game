"""A cream rail with red knobs round the back of the roof."""


def draw(k):
    for x in (-1.93, 1.93):
        k.box("cream", x, 3.45, 7.35, 1.14, .16, .24)
    for x in (-2.42, 2.42):
        k.box("cream", x, 1.65, 7.35, .24, 1.85, .2)
        for y in (1.65, 2.55, 3.45):
            k.box("cream", x, y, 6.79, .22, .16, .6)
            k.ball("red", x, y + .06, 7.66, .19, no_shadow=True)
    for x in (-1.55, 1.55):
        k.box("cream", x, 3.45, 6.79, .22, .16, .6)
