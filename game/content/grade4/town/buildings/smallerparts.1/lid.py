"""The waffle iron's great lid, standing open, with a strawberry on its handle."""


def draw(k):
    W, z = 6.4, 4.0

    def rounded(mat, y, z, w, d, h, c):   # no shadow: its grid would fall on the jam as if already cut
        for i in range(4):
            inset = c * (1 - i / 3) ** 2
            k.box(mat, 0, y, z + i * c / 4, w - 2 * inset, d, h - i * c / 2, no_shadow=True)

    rounded("red", 4.75, z, W + .8, .5, 3.7, 1.6)
    rounded("metal", 4.6, z + .3, W + .1, .2, 3.05, 1.2)
    # its teeth: thick between the thirds, thin between the little squares
    for dx in (-2.25, -1.125, 0, 1.125, 2.25):
        k.box("eraser", dx, 4.5, z + .55, .26 if abs(dx) == 1.125 else .12, .12, 2.55, no_shadow=True)
    for dz, w in ((.55, 5.4), (1.75, 6.1), (2.95, 5.4)):
        k.box("eraser", 0, 4.45, z + dz, w, .12, .16, no_shadow=True)
    for x in (-.8, .8):
        k.box("black", x, 4.8, z + 3.5, .36, .3, .55, no_shadow=True)
    k.rod("black", 0, 4.95, z + 4.1, .38, 2.6, no_shadow=True)
    sz = z + 4.35
    k.cone("red", 0, 4.9, sz, .25, .7, .7, no_shadow=True)
    k.ball("red", 0, 4.9, sz + .75, .7, .7, no_shadow=True)
    for x, dz in ((-.35, .55), (.3, .8), (.05, .35)):
        k.ball("cream", x, 4.2, sz + dz, .09, no_shadow=True)
    for x in (-.45, 0, .45):
        k.ball("leaf", x, 4.8, sz + 1.3 - abs(x) * .2, .26, no_shadow=True)
