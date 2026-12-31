"""A paling of colored pencils with a garden inside."""


def draw(k):
    for i in range(12):
        if i not in (5, 6):
            k.pencil(-3.4 + i * .62, .4, 0, 1.7 + .2 * (i % 2), ("red", "yellow", "green", "blue", "orange")[i % 5], r=.25)
    k.tree(-1.9, 2.8, size=.9)
    k.tree(1.9, 2.8, kind="fir", size=.95)
    k.flowers(0, 1.8, w=2)
