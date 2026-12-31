"""A little wing with a round window under a mossy roof."""
def draw(k):
    x = -1 * 3.86
    k.box("cream", x, -1.15, 0, 1.95, 1.08, 1.3)
    k.gable("leaf", x, -1.35, 1.25, 2.2, 1.25, .75, ridge="x")
    for dx, z, r in ((-.65, 1.5, .22), (.15, 1.75, .25), (.65, 1.4, .2)):
        k.ball("lightleaf", x + dx, -1.05, z, r)
    k.disc("purple", x, -1.22, .65, .55, .08)
    k.disc("window", x, -1.27, .65, .38, .08)
