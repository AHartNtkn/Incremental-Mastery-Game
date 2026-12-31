"""Both poles boxed into stout teal towers with white bands."""

def draw(k):
    for x in (-3.45, 3.45):
        k.box("teal", x, 0, 0, .9, .6, 6.15)
        for z in (2.0, 4.0):
            k.box("white", x, -.06, z, 1.0, .7, .35)
