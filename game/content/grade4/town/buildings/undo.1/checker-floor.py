"""A red and cream checked floor across the whole front, on each side of the path."""


def draw(k):
    def floor():
        for s in (-1, 1):
            for i in range(5):
                for j in range(3):
                    k.box("red" if (i + j) % 2 else "cream", s * (.95 + .61 * i + .305), -1.35 + .43 * j, 0, .61, .43, .08)
    k.on_ground(floor)
