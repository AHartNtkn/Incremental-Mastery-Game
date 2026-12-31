"""A plot whose skill can be built: cleared, pegged out and roped, with a post in the middle."""


def draw(k):
    k.on_ground(lambda: (k.box("lightwood", 0, -.1, 0, 7.4, 4.9, .05), k.box("soil", 0, .1, 0, 7, 4.5, .1)))
    for x in (-3.4, 3.4):
        for y in (.2, 4.4):
            k.box("red", x, y, 0, .3, .3, 1)
            k.box("cream", x, y, 1, .34, .34, .16)
    for y in (.3, 4.5):
        k.rope(-3.4, .95, 3.4, .95, y, "cream", .25)
    k.box("lightwood", 0, 2, 0, .24, .24, 1.6)
    k.box("yellow", 0, 1.9, 1.2, 1.9, .16, 1)
    k.box("cream", 0, 1.84, 1.65, .9, .06, .16)
    k.box("cream", 0, 1.84, 1.38, .16, .06, .68)
