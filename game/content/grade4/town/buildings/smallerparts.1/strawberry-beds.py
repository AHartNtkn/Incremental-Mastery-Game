"""A strawberry bed on each side of the path, along the front of the terrace."""


def draw(k):
    for x in (-2.45, 2.45):
        k.box("wood", x, -1.9, 0, 2.5, .5, .22)
        for i in range(4):
            k.ball("leaf" if i % 2 else "lightleaf", x - .9 + i * .6, -1.65, .24, .26)
            k.ball("red", x - .9 + i * .6, -1.8, .32, .16)
