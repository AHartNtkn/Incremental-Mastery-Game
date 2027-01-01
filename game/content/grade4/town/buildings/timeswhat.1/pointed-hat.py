"""A tall pointed roof on the lookout, with a giant pink flower on its tip."""
import math

U = 1.4                               # one flowerpot's height
XS = (2.1, 3.2, 4.3, 5.4)               # the stacks, from the tower outward
TOP = 4 * U


def draw(k):
    k.box("cream", 0, -.3, TOP + 2.05, 3.3, 1.2, .25)
    k.gable("teal", 0, -.2, TOP + 2.3, 3.0, .9, 1.9)
    k.cyl("leaf", 0, .1, TOP + 4.0, .14, .4)
    for a in range(6):
        k.ball("pink", .5 * math.cos(a * math.pi / 3), .5, TOP + 4.65 + .5 * math.sin(a * math.pi / 3), .36)
    k.ball("yellow", 0, .15, TOP + 4.65, .35)
