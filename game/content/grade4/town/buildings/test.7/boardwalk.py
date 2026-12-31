"""A little wooden boardwalk up to the door, between two mooring posts."""


def draw(k):
    def walk():
        k.box("darkwood", 0, -1.85, 0, 1.6, .98, .1)
        for i in range(3):
            k.box("lightwood", 0, -1.82 + .32 * i, .08, 1.4, .24, .06)
    k.on_ground(walk)
    for x in (-.82, .82):
        k.cyl("darkwood", x, -1.75, 0, .17, .6)
        k.ball("orange", x, -1.75, .7, .2)
