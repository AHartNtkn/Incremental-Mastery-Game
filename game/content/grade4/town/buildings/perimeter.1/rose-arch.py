"""Round-the-Door Roses: a rose that climbs up one side of the door, across the top and down the other."""
LIFE = dict(does="sniff flowers", at=(.95, -.75, 0), face="left")


def draw(k):
    y = -.3
    spots = [(-.95, .2 + i * .4) for i in range(6)] + [(-.55 + i * .37, 2.3) for i in range(4)] + [(.95, 2.2 - i * .4) for i in range(6)]
    for i, (x, z) in enumerate(spots):
        k.ball("leaf" if i % 2 else "lightleaf", x, y, z, .28)
    for i, (x, z) in enumerate(spots):
        if i % 2 == 0:
            k.ball("pink" if i % 4 else "red", x, y - .25, z + .05, .19)
    for x in (-.95, .95):
        k.box("terracotta", x, -.55, 0, .45, .4, .35)
    for s in k.solids:   # no shadow: it would repaint the upgrades beside it, whichever was bought first
        if s["tag"] == k.tag:
            s["no_shadow"] = True
