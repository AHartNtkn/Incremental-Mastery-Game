"""Lemonade, 10 cents a cup: every price is a round one."""
LIFE = dict(does="sell lemonade", at=(1.4, -.25, 0), face="front")
X = 1.4


def draw(k):
    k.box("lightwood", X, -1.15, 0, 1.25, .5, .75)
    k.box("cream", X, -1.2, .75, 1.4, .6, .14)
    k.cyl("lamp", X - .35, -.92, .89, .25, .65)          # the jug
    k.ball("yellow", X - .35, -.92, 1.7, .2)             # a lemon on its lid
    for dx in (.12, .48):
        k.cyl("pink", X + dx, -.95, .89, .13, .32)
    k.box("white", X, -1.2, .04, 1.05, .08, .7, text="10", ink="black")
