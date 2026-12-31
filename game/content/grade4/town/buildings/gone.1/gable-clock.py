"""Quarter-Gone Clock: a quarter of its face has been rubbed away, and only its chalk rim is left there."""
import math

LIFE = dict(does="tell time", at=(-.45, -.95, 0), face="back")


def draw(k):
    x, z, r = -1.0, 6.05, .72
    k.disc("darkwood", x, -.12, z, r + .16, .1)
    k.disc("white", x, -.17, z, r, .1)
    k.box("black", x - .03, -.24, z - .05, .16, .08, .68)
    k.box("black", x - .24, -.24, z - .08, .55, .08, .16)
    # the missing quarter
    k.box("bluechalk", x + .55, -.27, z + .1, .85, .08, .85)
    for a in (8, 34, 60, 86):
        t = math.radians(a)
        k.box("chalk", x + (r + .08) * math.cos(t), -.34, z + (r + .08) * math.sin(t) - .1, .2, .08, .2, no_shadow=True)
