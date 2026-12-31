"""The red velvet curtains, swept back and tied with gold."""


def draw(k):
    for s in (-1, 1):
        for x, foot in ((4.3, 3.9), (4.02, 4.25), (3.78, 4.8)):
            k.cyl("red", s * x, -.35, foot, .2, 5.6 - foot)
        for x, top in ((4.3, 3.9), (4.02, 3.3)):
            k.cyl("red", s * x, -.35, 2.5, .2, top - 2.5)
        k.box("yellow", s * 4.15, -.66, 3.65, .65, .45, .4)
