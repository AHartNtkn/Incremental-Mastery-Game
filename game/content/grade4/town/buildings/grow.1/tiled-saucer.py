"""The saucer the pot stands in, tiled in equal squares."""


def draw(k):
    k.on_ground(lambda: k.box("terracotta", 0, -1.75, 0, 7.8, 1.15, .14))
    for i in range(-3, 4):
        k.on_ground(lambda i=i: k.box("cream" if i % 2 else "pink", i * 1.08, -1.64, .14, 1.04, .96, .05))
