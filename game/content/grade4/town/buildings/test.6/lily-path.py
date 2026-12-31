"""Three big lily-pad stepping stones up to the door."""


def draw(k):
    def path():
        for x, y in ((-.74, -1.18), (.74, -1.18), (0, -1.6)):
            k.cyl("pine", x, y, 0, .36, .06)
            k.cyl("lightleaf", x, y, .05, .26, .03)
            k.turned("pine", x + .2, y - .2, .08, .13, .34, .02, .7)
    k.on_ground(path)
