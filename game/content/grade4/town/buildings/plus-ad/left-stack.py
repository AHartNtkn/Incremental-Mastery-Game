"""A stack of three toy blocks at the left end, each smaller than the one under it."""


def draw(k):
    s = -1
    z = 0
    for mat, w, dx in (("red", 1.24, 0), ("blue", 1.06, .06), ("yellow", .9, -.04)):
        x = s * (5.16 + dx)
        kw = {"colour": "#ffeea2"} if mat == "yellow" else {}
        k.box(mat, x, 0, z, w, .8, w, **kw)
        k.box("cream", x, -.04, z + w * .28, w * .46, .05, w * .46)
        z += w
