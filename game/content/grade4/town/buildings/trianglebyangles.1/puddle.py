"""The sea: one great puddle of blue paint under the boat and round its front, leaving a dry landing at the door."""


def draw(k):
    def sea():
        k.box("water", 0, 0, 0, 5.4, 2.4, .07)
        for s in (-1, 1):
            k.box("water", s * 1.9, -1.95, 0, 1.4, 1.95, .07)
            k.cyl("water", s * 2.5, -.75, 0, 1.2, .07)
            k.cyl("water", s * 2.75, .25, 0, 1.25, .07)
            k.cyl("water", s * 2.4, 1.0, 0, 1.6, .07)
        k.box("water", 0, -1.95, 0, 2.4, .75, .07)
    k.on_ground(sea)
