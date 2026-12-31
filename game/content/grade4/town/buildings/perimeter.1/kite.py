"""Four-Sided Kite: a long rectangle of a kite, tugging high above the roof."""
LIFE = dict(does="fly kite", at=(-2.5, 3.1, 2.68), face="left")


def draw(k):
    y = 4.0
    k.rope(-3.0, 4.2, -3.75, 6.3, y, "black", .2, .06)
    k.leaning("cream", -3.95, 5.95, -3.35, 7.95, y, 1.3, .1, no_shadow=True)
    k.leaning("red", -3.89, 6.15, -3.41, 7.75, y - .05, .94, .06, no_shadow=True, colour="#f0504a")
    k.leaning("white", -3.89, 6.15, -3.41, 7.75, y - .1, .16, .05, no_shadow=True)
    k.leaning("white", -4.08, 7.11, -3.22, 6.85, y - .1, .16, .05, no_shadow=True)
    k.rope(-3.95, 5.95, -4.18, 4.4, y, "black", -.15, .06)
    for x, z, mat in ((-4.15, 5.5, "pink"), (-4.3, 4.95, "teal"), (-4.18, 4.4, "pink")):
        k.ball(mat, x - .16, y - .1, z, .17, no_shadow=True)
        k.ball(mat, x + .16, y - .1, z, .17, no_shadow=True)
    for s in k.solids:   # no shadow: it would repaint the upgrades beside it, whichever was bought first
        if s["tag"] == k.tag:
            s["no_shadow"] = True
