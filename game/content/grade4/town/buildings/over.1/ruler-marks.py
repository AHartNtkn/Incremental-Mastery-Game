"""The ruler's marks, cut along the front edge of the roof."""


def draw(k):
    for i in range(17):
        x = -4 + i * .5
        k.box("darkwood", x, -.12, 5.1, .12, .55 if i % 3 == 2 else .3, .04, no_shadow=True)
