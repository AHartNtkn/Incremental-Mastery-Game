"""Try the guess: a parcel depot's gate. The van is stacked with as many equal parcels as still pass under the height bar,
and the one parcel too many waits in the yard: guess, multiply, compare. Its upgrades build the gate towers and the sorting
hall, paint the place and the van, and lay the road."""

SIDE = 3.0                                  # the middle of each gate house
PARCELS = ((-.16, 3.1), (.2, 4.5), (-.1, 5.9))     # each parcel on the van: its middle, its foot


def van(k, mat, lift=0.0):
    """The delivery van head on, round-shouldered. `lift` brings the body panels forward, for paint over paint."""
    y = -.9 - lift
    for x in (-1.25, 1.25):
        k.box("black", x, -.98, 0, .65, .5, .85)
    k.box(mat, 0, y, .65, 3.3, .6, 1.6)
    k.box(mat, 0, y, 2.25, 2.1, .6, .75)
    for x in (-1.05, 1.05):
        k.disc(mat, x, y, 2.25, .62, .6)
    k.box("window", 0, -1.0, 1.95, 2.3, .1, .65)
    for x in (-1.05, 1.05):
        k.disc("cream", x, -1.06, 1.22, .52, .12)
        k.disc("lamp", x, -1.14, 1.22, .34, .1)
    k.box("black", 0, -1.04, .98, .8, .1, .2)
    for x in (-.45, .45):
        k.box("black", x, -1.04, 1.13, .2, .1, .2)
    k.box("metal", 0, -1.05, .6, 3.3, .2, .25)


def parcel(k, x, y, z, d=.1):
    k.box("bread", x, y, z, 1.9, d, 1.0, no_shadow=True)
    k.box("tape", x, y - .04, z, .3, d + .04, 1.01, no_shadow=True)


def draw(k):
    for side in (-1, 1):
        x = side * SIDE
        k.box("card", x, 0, 0, 1.7, 1.0, 3.2)
        k.box("lightwood", x, -.04, 3.2, 1.8, 1.1, .2)
        # the gate's wooden frame
        k.box("lightwood", side * 1.95, -.1, 0, .3, .3, 7.5)
    k.door(-SIDE, 0)
    k.window(SIDE, 0, .6, 1.0, 1.1)
    k.box("lightwood", 0, -.1, 7.5, 4.2, .6, .3)
    for i in range(7):
        k.box("white" if i % 2 else "red", -1.8 + (i + .5) * 3.6 / 7, -.24, 6.85, 3.6 / 7, .2, .5)
    van(k, "white")
    for x, z in PARCELS:
        for side in (-.6, .6):
            k.box("darkwood", x + side, -.55, z - .4 if z > 3.1 else z - .2, .25, .1, .4 if z > 3.1 else .2, no_shadow=True)
        parcel(k, x, -.6, z)
    parcel(k, 2.95, -1.6, 0, .4)
