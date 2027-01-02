"""A grand cherry-red door in a white frame, with a striped canopy over it."""


def draw(k):
    k.box("white", 0, -.1, 0, 1.9, .05, 1.85)
    k.door(0, -.1, 0, mat="red", h=1.6, step=False)
    k.awning(0, -.1, 2.42, 2.3, "red", "white", d=.22)
