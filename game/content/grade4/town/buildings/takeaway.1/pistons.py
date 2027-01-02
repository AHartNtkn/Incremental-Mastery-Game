"""Shiny pistons that push the great arm."""


def draw(k):
    for (x0, z0), (x1, z1) in (((-.25, 4.25), (.75, 6.8)), ((1.55, 7.95), (3.45, 6.95))):
        k.leaning("white", x0, z0, x1, z1, -.12, .28, .15)
        mx, mz = (x0 + x1) / 2, (z0 + z1) / 2
        k.leaning("black", x0, z0, mx, mz, -.18, .42, .15)
        for x, z in ((x0, z0), (x1, z1)):
            k.disc("black", x, -.22, z, .24, .1)
