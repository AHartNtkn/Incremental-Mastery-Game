"""A cobbled doorstep of round stones."""
def draw(k):
    def stones():
        for j, y in enumerate((-1.52, -1.96)):
            for i in range(6):
                k.box("cream" if (i + j) % 2 else "card", -1.3 + i * .6 + .14 * j, y, 0, .54, .38, .08)
    k.on_ground(stones)
