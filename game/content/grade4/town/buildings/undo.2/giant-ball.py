"""The great blue ball, resting behind the beam."""


def draw(k):
    k.ball("blue", 0, 2.97, 8.4, 1.15, no_shadow=True)
    for dx, dz in ((-.78, .42), (-.55, .72), (-.34, .46)):
        y = 2.97 - (1.15 ** 2 - dx * dx - dz * dz) ** .5
        k.disc("black", dx, y - .05, 8.4 + dz, .13, .12, no_shadow=True)
