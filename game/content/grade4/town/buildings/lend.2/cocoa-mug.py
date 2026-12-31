"""Rooftop Cocoa: a great mug of it on top of the bar, steaming like a chimney, marshmallows afloat."""

LIFE = dict(does="admire", at=(-.1, -1.0, 0), face="back")


def draw(k):
    x, y, z = -1.7, .55, 6.84
    k.cyl("white", x, y, z, .72, .1)
    for dx, dz in ((-.62, .95), (-.85, .88), (-.95, .66), (-.85, .44), (-.62, .38)):   # the handle, a ring of clay
        k.ball("teal", x + dx, y, z + dz, .15)
    k.cyl("teal", x, y, z + .08, .6, 1.2)
    k.ball("white", x, y - .62, z + .66, .2)
    k.cyl("cream", x, y, z + 1.22, .66, .12)
    k.cyl("cocoa", x, y, z + 1.3, .5, .06, colour="#5e3b32")
    k.box("white", x - .28, y - .2, z + 1.34, .28, .28, .18)
    k.box("pink", x + .1, y + .02, z + 1.34, .26, .26, .16)
    for dx, dz, r in ((.05, 1.9, .17), (.27, 2.25, .22), (.05, 2.65, .17)):
        k.ball("white", x + dx, y, z + dz, r, no_shadow=True)
