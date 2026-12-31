"""A basket of fat bean bags at the end of the yard."""


def draw(k):
    x, y = -5.1, -1.15
    k.cyl("wood", x, y, 0, .76, .3)
    k.cyl("lightwood", x, y, .3, .84, .12)
    for dx, dy, z, mat in ((-.38, -.05, .5, "red"), (.38, -.05, .5, "blue"), (0, -.4, .66, "yellow")):
        k.ball(mat, x + dx, y + dy, z, .38, .75)
