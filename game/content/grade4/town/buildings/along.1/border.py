"""A long flower bed against the wall, all along the sum."""


def draw(k):
    k.box("terracotta", 1.0, -.76, 0, 4.2, .46, .42)
    for i in range(9):
        x = -.85 + i * .462
        k.ball("leaf", x, -.53, .46, .23)
        k.ball(("pink", "white", "yellow")[i % 3], x, -.62, .62, .18)
