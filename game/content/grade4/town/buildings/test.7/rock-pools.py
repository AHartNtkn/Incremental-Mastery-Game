"""A round rock pool under each window, for cooling tired arms."""


def draw(k):
    def pools():
        for side in (-1, 1):
            x = side * 2.3
            for dx in (-.45, .45):
                k.cyl("metal", x + dx, -1.15, 0, .72, .1)
            for dx in (-.45, .45):
                k.cyl("water", x + dx, -1.15, 0, .5, .12)
            k.box("water", x, -1.65, 0, .9, 1.0, .12)
            k.ball("orange", x + side * .3, -1.2, .12, .2)
    k.on_ground(pools)
