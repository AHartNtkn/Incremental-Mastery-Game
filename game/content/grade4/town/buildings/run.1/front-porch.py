"""A boarded porch with a cream edge before the door."""


def draw(k):
    def porch():
        k.box("cream", 0, -1.3, 0, 3.6, .85, .08)
        k.box("lightwood", 0, -1.18, 0, 3.3, .66, .14)
    k.on_ground(porch)
