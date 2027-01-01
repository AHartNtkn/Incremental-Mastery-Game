"""A black and white checked patio before the door."""

def draw(k):
    w, d = .775, .8
    for i in range(8):
        for j in range(2):
            k.box("black" if (i + j) % 2 else "white", -3.1 + (i + .5) * w, -1.95 + j * d, 0, w, d, .06 + .001 * j)
