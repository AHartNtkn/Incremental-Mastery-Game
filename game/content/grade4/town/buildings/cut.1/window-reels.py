"""Little reels of coloured ribbon set out in the two shop windows."""


def draw(k):
    for x in (-2.5, 2.5):
        for i, mat in enumerate(("red", "yellow", "green")):
            a = x + (i - 1) * .55
            k.box("lightwood", a, -.18, .8, .45, .05, .15)
            k.box(mat, a, -.18, .95, .35, .05, .65)
            k.box("lightwood", a, -.18, 1.6, .45, .05, .15)
