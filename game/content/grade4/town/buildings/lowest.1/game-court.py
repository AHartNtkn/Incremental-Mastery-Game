"""A noughts-and-crosses court in the yard."""
import math


def draw(k):
    def court():
        x, y = -2.75, -1.95
        k.box("purple", x, y, 0, 2.3, 1.62, .08)
        for dx in (-.38, .38):
            k.box("cream", x + dx, y, .08, .12, 1.62, .03)
        for dy in (.54, 1.16):
            k.box("cream", x, y + dy, .08, 2.3, .12, .03)
        for dx, dy in ((-.76, 1.3), (0, .82), (.76, .34)):
            for a in (math.pi / 4, -math.pi / 4):
                k.turned("yellow", x + dx, y + dy, .11, .7, .18, .04, a)
    k.on_ground(court)
