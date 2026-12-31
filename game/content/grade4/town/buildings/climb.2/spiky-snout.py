"""Yellow spikes all along the top of the snout."""


def draw(k):
    for i in range(4):
        x = -1.5 + i * .85
        z = 6.8 - (x + 2.7) * .457 + .85
        k.cone("yellowblock", x, 1.6, z, .48, 0, 1.15)
