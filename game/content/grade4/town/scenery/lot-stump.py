"""Two old trees, and the stump of a third."""


def draw(k):
    k.tree(-2.3, 2.5, size=1.35)
    k.tree(2.6, 2.8, kind="tall", size=1.2)
    k.cyl("wood", .4, 1, 0, .75, .6)
    k.cyl("bread", .4, 1, .6, .68, .06)
    k.cyl("wood", .4, 1, .62, .35, .05)
    k.bush(-3.6, .8, r=.4)
    k.bush(1.6, .4, r=.35, mat="lightleaf")
