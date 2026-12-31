"""A brick strip along the front of the shop, stamped with big pale bootprints: where new boots get walked in."""


def draw(k):
    def walk():
        k.box("terracotta", 0, -1.95, 0, 7.4, 1.0, .03)
        for i in range(5):
            x, y = -2.9 + i * 1.45, -1.82 if i % 2 else -1.56
            k.box("cream", x - .36, y, .03, .26, .46, .03)                 # heel
            k.box("cream", x + .1, y, .03, .42, .46, .03)                  # sole
            k.cyl("cream", x + .31, y + .23, .03, .25, .03)                # round toe
    k.on_ground(walk)
