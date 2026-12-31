"""Play squares all along the front."""


def draw(k):
    def squares():
        for i in range(9):
            for j in range(2):
                mat = "cream" if (i + j) % 2 else "teal"
                k.box(mat, -3.52 + i * .88, -2.0 + j * .85, 0, .88, .85, .16)
    k.on_ground(squares)
