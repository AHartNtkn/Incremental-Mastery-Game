"""The egg box on its first day: brown card, four eggs in six cups, the other two frying in a little pan."""
import math

M = -1.45   # the carton's middle
COLS = (M - 1.65, M, M + 1.65)
WINDOWS = (M - 1.65, M + 1.65)


def draw(k):
    k.box("card", M, 0, 0, 5.0, 4.1, 2.5)
    k.box("card", M, -.08, 2.4, 5.1, .2, .22, colour="#a9713f")
    k.box("wood", M, .12, 2.4, 5.0, 3.98, .22)
    for x in (M - .825, M + .825):
        k.box("card", x, .12, 2.62, .12, 3.9, .22)
    for x in COLS:
        for y in (.95, 2.95):
            k.cyl("card", x, y, 2.62, .74, .2)
            k.cyl("black", x, y, 2.82, .56, .03, no_shadow=True, colour="#4a3328")
    for x in COLS[:2]:
        for y in (.95, 2.95):
            k.ball("bread", x, y, 2.82 + .72, .66, 1.14)
    # the lid, standing open behind, with an empty nest waiting on it
    k.box("card", M, 4.1, 0, 5.0, .4, 5.2)
    k.box("card", M, 4.02, 5.05, 5.1, .5, .25, colour="#a9713f")
    for i in range(14):
        a = i * math.tau / 14
        k.ball("yellow", M + .95 * math.cos(a), 4.3 + .7 * math.sin(a), 5.42 + .06 * (i % 2), .3, colour="#cf9d62")
    k.cyl("yellow", M, 4.3, 5.25, .85, .1, colour="#7c4d2e")
    # front
    k.box("darkwood", M, -.08, 0, 1.6, .12, 2.0)
    k.box("wood", M, -.16, 0, 1.2, .12, 1.8)
    k.on_ground(lambda: k.box("tape", M, -.85, 0, 1.7, .72, .14))
    for x in WINDOWS:
        k.window(x, 0, .85, 1.0, .95)
    for x in WINDOWS:
        k.box("wood", x, -.35, .25, 1.36, .3, .42)
        for dx in (-.4, 0, .4):
            k.ball("lightleaf", x + dx, -.3, .76, .23)
    k.awning(M, 0, 2.35, 1.8, "tape", "card", d=.6)
    # the cooker, and a little pan with the two eggs from the box
    k.box("white", 2.45, 0, 0, 2.8, 3.2, 1.55)
    k.cyl("metal", 2.45, 1.75, 1.55, .95, .3)
    k.cyl("black", 2.45, 1.75, 1.85, .82, .04, no_shadow=True)
    k.box("darkwood", 2.45, .1, 1.62, .32, .9, .2)
    for x, y in ((2.2, 2.0), (2.7, 1.5)):
        k.cyl("white", x, y, 1.89, .38, .05, no_shadow=True)
        k.ball("yellow", x, y, 1.98, .22, .75)
