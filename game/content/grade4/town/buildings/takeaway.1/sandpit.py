"""The sandpit it all digs in."""


def draw(k):
    def pit():
        k.box("sand", 2.65, -1.9, 0, 4.7, 2.4, .05)
        k.box("sand", 2.65, -2.0, 0, 4.2, .1, .05)
        k.box("sand", 2.65, .5, 0, 4.2, .1, .05)
    k.on_ground(pit)
