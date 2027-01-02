"""A walk along the house on both sides of the door, its stones in the same order going out, both ways."""


def draw(k):
    def walk():
        for side in (-1, 1):
            k.box("purple", side * 3.23, -1.6, 0, 3.96, 1.6, .1)
            for i, (mat, paint) in enumerate((("red", {}), ("yellow", {"colour": "#ffe000"}), ("teal", {}))):
                k.box(mat, side * (1.25 + i * 1.32 + .65), -1.45, 0, 1.23, 1.45, .14, **paint)
    k.on_ground(walk)
