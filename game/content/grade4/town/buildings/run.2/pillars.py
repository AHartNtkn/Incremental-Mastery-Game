"""Two stout cream pillars at the corners of the front, each on a brass foot and under a brass head."""


def draw(k):
    for side in (-1, 1):
        k.box("cream", side * 2.48, -.08, 0, .4, .12, 2.85)
        k.box("brass", side * 2.48, -.14, 0, .42, .14, .42)
        k.box("brass", side * 2.48, -.14, 2.45, .42, .14, .42)
