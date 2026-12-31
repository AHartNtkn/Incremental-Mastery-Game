"""The stick dam and the pond it holds, along the left of the yard."""


def draw(k):
    k.box("sand", -3.65, -1.9, 0, 4.5, 1.55, .05)
    k.box("teal", -3.65, -1.75, 0, 4.2, 1.25, .08)
    for i, (x, w) in enumerate(((-5.0, 1.8), (-3.4, 1.7), (-2.2, 1.4))):
        k.rod("wood", x, -1.65, .24, .25, w)
    for x, w in ((-4.3, 1.7), (-2.8, 1.6)):
        k.rod("lightwood", x, -1.62, .6, .22, w)
    for x in (-5.6, -3.55, -1.75):
        k.cyl("darkwood", x, -1.78, 0, .14, .95)
