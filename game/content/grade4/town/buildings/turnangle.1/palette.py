"""The painter's great wooden palette, laid out on the ground with four fat dabs."""


def draw(k):
    for x, y, r in ((-2.55, -1.15, .72), (-2.0, -1.2, .7)):
        k.cyl("lightwood", x, y, 0, r, .16)
    for x, y, mat in ((-2.95, -1.15, "red"), (-2.45, -.82, "yellow"), (-1.9, -.88, "blue"), (-1.75, -1.4, "green")):
        k.ball(mat, x, y, .2, .24, .7)
    k.cyl("darkwood", -2.45, -1.45, .1, .19, .08)
