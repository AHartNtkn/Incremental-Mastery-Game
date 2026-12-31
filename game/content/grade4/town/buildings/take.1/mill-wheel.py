"""The mill wheel, on its own block wall."""
import math


def draw(k):
    x, z = 4.65, 1.75
    k.box("darkwood", x, .45, 0, 2.3, 1.6, 2.2)
    k.gable("red", x, -.05, 2.2, 2.4, 2.2, .75, ridge="x")
    for i in range(8):
        a = i * math.pi / 4 + .39
        k.box("lightwood", x + 1.22 * math.cos(a), -.2, z + 1.22 * math.sin(a) - .18, .4, .35, .36)
    k.disc("lightwood", x, -.15, z, 1.2, .25)
    k.disc("darkwood", x, -.18, z, .88, .06)
    for a in (0, math.pi / 4, math.pi / 2, 3 * math.pi / 4):
        dx, dz = math.cos(a), math.sin(a)
        k.leaning("lightwood", x - dx, z - dz, x + dx, z + dz, -.22, .2, .06)
    k.disc("red", x, -.26, z, .3, .08)
