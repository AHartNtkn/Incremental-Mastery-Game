"""Mirror Pond: a paint tray of still water, where a paper boat sees itself upside down."""

LIFE = dict(does="float boats", at=(-2.95, -.55, 0), face="left")


def draw(k):
    x = -3.95
    k.box("teal", x, -1.2, 0, 1.5, 1.15, .16)
    k.box("water", x, -1.1, .16, 1.3, .95, .03, no_shadow=True)
    # the boat, with its sail up
    k.box("white", x, -.7, .19, .95, .2, .22, no_shadow=True)
    k.box("darkwood", x, -.6, .4, .1, .06, .65, no_shadow=True)
    for i, w in enumerate((.66, .46, .26)):
        k.box("red", x, -.66, .46 + .15 * i, w, .06, .15, no_shadow=True)
    # and the boat in the water, the same shape turned over the edge it floats on
    k.box("white", x, -.84, .19, .95, .12, .03, no_shadow=True)
    for i, w in enumerate((.66, .46, .24)):
        k.box("pink", x, -.94 - .09 * i, .19, w, .1, .03, no_shadow=True)
