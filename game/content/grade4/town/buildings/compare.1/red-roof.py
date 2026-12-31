"""The winner's tall red roof."""


def draw(k):
    x, z = -2.55, 6.6
    k.box("cream", x, .05, z, 3.0, 1.5, .22)
    k.pyramid("redblock", x, .15, z + .22, 2.8, 1.3, 2.0)
