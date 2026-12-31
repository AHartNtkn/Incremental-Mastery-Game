"""Blue and white tiles all along the front."""

def draw(k):
    def tiles():
        x0, n = -3.05, 11
        w = (4.95 - x0) / n
        for i in range(n):
            for j in range(3):
                k.box("blue" if (i + j) % 2 else "white", x0 + (i + .5) * w, -1.98 + j * .62, 0, w, .62, .16)
    k.on_ground(tiles)
