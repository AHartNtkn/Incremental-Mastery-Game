"""Undo multiplying: the slate track, times signs ahead of the tram and rubbed out behind it."""


def draw(k):
    def cross(x, mat, arms, long=1.55):
        for a in arms:
            k.turned(mat, x, -1.15, .06, long, .28, .05, a)

    def track():
        k.box("board", 0, -1.85, 0, 11.8, 1.6, .06)
        for x in (2.15, 3.75, 5.3):
            cross(x, "chalk", (.75, -.75))
        cross(-2.15, "bluechalk", (.75,))
        cross(-3.75, "bluechalk", (.75,), .8)
        k.box("bluechalk", -5.3, -1.2, .06, .3, .24, .05)
    k.on_ground(track)
