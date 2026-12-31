"""A path in the rainbow's colours."""


def draw(k):
    def path():
        for i, mat in enumerate(("apple", "lamp", "teal")):
            for side in (-1, 1):
                k.box(mat, side * (.75 - i * .3), -1.75, 0, .3, .85, .16, **({"colour": "#ffff66"} if mat == "lamp" else {}))
    k.on_ground(path)
