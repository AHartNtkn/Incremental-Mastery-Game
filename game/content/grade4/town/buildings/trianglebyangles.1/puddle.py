"""The sea: a great puddle of blue paint for the boat to float in, with a dry way up to the door."""


def draw(k):
    def sea():
        k.box("water", 0, .05, 0, 6.6, 2.55, .07)
        for x in (-2.4, 2.4):
            k.cyl("water", x, 1.0, 0, 1.6, .07)
        for x in (-2.6, 2.6):
            k.cyl("water", x, -.35, 0, 1.35, .07)
    k.on_ground(sea)
