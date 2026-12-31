"""A serving counter under the window, with two glasses just poured."""


def draw(k):
    k.box("wood", 3.2, -.75, 0, 1.46, .7, .85)
    k.box("cream", 3.2, -.82, .85, 1.52, .8, .18)
    for x in (2.85, 3.55):
        k.cyl("red", x, -.45, 1.03, .24, .5)
        k.cyl("white", x, -.45, 1.53, .26, .08)
