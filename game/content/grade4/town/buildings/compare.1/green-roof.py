"""The shorter tower's low green roof."""


def draw(k):
    x, z = 2.55, 4.4
    k.box("cream", x, .05, z, 3.0, 1.5, .22)
    k.pyramid("greenblock", x, .15, z + .22, 2.8, 1.3, .8)
