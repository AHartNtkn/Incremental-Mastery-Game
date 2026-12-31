"""A wheelbarrow full of flowers."""


def draw(k):
    k.poly("teal", [((0, 0, 1), 1.5), ((0, -1, 0), -.2), ((0, 1, 0), 1.5), ((-.6, 0, -.8), .15), ((.6, 0, -.8), .15), ((0, 0, -1), -.5)], (-1.4, .2, .5), (1.4, 1.5, 1.5))
    k.disc("black", -1.3, .7, .42, .42, .26)
    k.leaning("lightwood", .3, .8, 2.1, 1.3, .3, .16, .16)
    k.box("lightwood", .8, .4, 0, .16, .16, .8)
    for x, y, m in ((-.7, .6, "pink"), (0, .5, "yellow"), (.7, .6, "red"), (-.4, 1.1, "white"), (.4, 1.1, "purple")):
        k.ball("leaf", x, y, 1.6, .42)
        k.ball(m, x, y - .15, 2, .26)
