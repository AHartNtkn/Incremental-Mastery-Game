"""The paved forecourt, striped where the engines roll out."""


def draw(k):
    def paving():
        k.box("metal", 0, -1.98, 0, 8.1, 1.18, .05)
        for x in (-3.95, -2.0, 2.0, 3.95):
            k.box("red", x, -1.98, 0, .22, 1.18, .08)
        k.box("red", 0, -1.98, 0, 8.1, .3, .09)

    k.on_ground(paving)
