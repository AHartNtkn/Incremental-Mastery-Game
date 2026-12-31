"""The gangplank up to the door, between two mooring posts."""


def draw(k):
    k.on_ground(lambda: k.box("lightwood", 0, -1.2, 0, 2.4, 1.06, .18))
    for x in (-.96, .96):
        k.cyl("darkwood", x, -.95, 0, .22, .5)
        k.cyl("yellow", x, -.95, .5, .27, .2)
