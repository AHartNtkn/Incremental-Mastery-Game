"""Teal paint across the ground floor, with two porthole windows."""
def draw(k):
    for s in (-1, 1):
        k.box("teal", s * 1.87, -.2, .15, 1.6, .2, 1.5)
        k.disc("cream", s * 1.87, -.28, .9, .55, .1)
        k.disc("window", s * 1.87, -.34, .9, .38, .1)
