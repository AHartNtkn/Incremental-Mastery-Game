"""The planets, each on its own stalk."""


def draw(k):
    k.cyl("lightwood", 0, 2, 0, 3, .35)
    k.cyl("darkwood", 0, 2, .35, .2, 2)
    k.ball("yellow", 0, 2, 2.9, .95)
    for x, y, z, r, m in ((-2.2, 1.3, 1.6, .4, "red"), (1.8, 1, 1.4, .5, "globe"), (2.4, 2.6, 2.6, .36, "metal"), (-1.6, 3.1, 3.2, .62, "orange")):
        k.cyl("metal", x, y, .35, .06, z - .4)
        k.ball(m, x, y, z, r)
    k.cyl("cream", -1.6, 3.1, 3.18, 1, .08)
