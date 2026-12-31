"""Take-Away Window: pie sold a slice at a time, so there is always less of it than there was."""
LIFE = dict(does="buy a snack", at=(1.85, -1.05, 0), face="back")


def draw(k):
    k.awning(1.85, -.14, 2.62, 1.9, "red", "cream", .55)
    k.box("darkwood", 1.85, -.6, .4, 1.8, .5, .2)
    k.box("cream", 1.85, -.75, .6, 1.95, .65, .16)
    k.cyl("crust", 1.55, -.45, .76, .55, .28)
    k.cyl("filling", 1.55, -.45, 1.04, .42, .06)
    k.box("cream", 1.75, -1.02, .78, .42, .55, .36)          # where the slice has gone
    k.cyl("teal", 2.5, -.42, .76, .2, .55)
