"""Two giant lucky four-leaf clovers."""


def draw(k):
    def patch():
        for x in (1.95, 3.45):
            for dx, dy in ((-.34, -.14), (.34, -.14), (-.34, .14), (.34, .14)):
                k.cyl("green", x + dx, -1.56 + dy, 0, .3, .18)
            k.cyl("lightleaf", x, -1.56, 0, .14, .22)
    k.on_ground(patch)
