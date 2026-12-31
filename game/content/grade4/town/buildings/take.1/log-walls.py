"""Log cabin walls, laid round the door and the windows."""


def draw(k):
    for i in range(4):
        mat = "bread" if i % 2 == 0 else "lightwood"
        for x0, x1 in ((-3.3, -2.75), (-1.25, -.85), (.85, 1.25), (2.75, 3.3)):
            k.rod(mat, (x0 + x1) / 2, .02, .3 + i * .59, .3, x1 - x0)
    for s in (-1, 1):
        k.rod("bread", s * 2.0, .02, 2.15, .22, 1.5)
