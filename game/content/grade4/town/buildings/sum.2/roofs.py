"""Red roofs on both towers."""
def draw(k):
    for x in (-2.9, 2.9):
        k.box("cream", x, -.14, 4.4, 2.5, 1.2, .22)
        k.box("red", x, -.08, 4.62, 2.36, 1.08, .34, colour="#e16052")
