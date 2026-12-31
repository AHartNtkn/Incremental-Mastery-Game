"""A stripy barrier at the way in."""


def draw(k):
    k.box("black", 4.65, -1.7, 0, .45, .45, 1.45)
    k.box("yellow", 4.65, -1.72, 1.45, .55, .5, .2)
    for i in range(4):
        k.box("white" if i % 2 else "redblock", 4.32 - i * .29, -1.72, .9, .3, .2, .45)
