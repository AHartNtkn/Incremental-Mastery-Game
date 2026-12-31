"""A red front door with a porthole and a brass lintel."""

def draw(k):
    k.box("cream", 0, -.2, 0, 1.6, .04, 2.0)
    k.box("red", 0, -.24, 0, 1.2, .04, 1.8)
    k.disc("brass", 0, -.28, 1.25, .36, .04)
    k.disc("window", 0, -.31, 1.25, .24, .04)
