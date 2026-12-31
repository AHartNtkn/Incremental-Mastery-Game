"""Red and white awnings over the door and the window."""


def draw(k):
    for x in (-3.0, 3.0):
        for i in range(4):
            k.box("white" if i % 2 else "red", x - .64 + .43 * i, -.55, 2.62, .43, .55, .48, no_shadow=True)
