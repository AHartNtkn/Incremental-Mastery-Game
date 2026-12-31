"""The gangplank up to the door, between two mooring posts."""


def draw(k):
    k.on_ground(lambda: k.box("lightwood", 0, -1.5, 0, 1.7, 1.28, .18))
    for x in (-.96, .96):
        k.cyl("darkwood", x, -1.45, 0, .22, .8)
        k.cyl("yellow", x, -1.45, .8, .27, .2)
