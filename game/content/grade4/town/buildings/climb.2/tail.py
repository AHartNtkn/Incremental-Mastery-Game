"""A tail with yellow spikes, curling up behind 39: the crocodile has turned its back on it."""


def draw(k):
    g = "greenblock"
    k.leaning(g, 3.0, 3.5, 5.0, 3.6, 1.9, 1.6, 1.0)
    k.leaning(g, 4.7, 3.4, 5.35, 5.5, 1.95, 1.15, .9)
    k.leaning(g, 5.35, 5.2, 4.75, 6.4, 2.0, .7, .8)
    k.leaning("lightleaf", 3.3, 4.2, 4.6, 4.3, 1.85, .3, 1.0)
    for x, z in ((4.15, 4.2), (4.6, 4.9), (4.8, 5.8)):
        k.cone("yellowblock", x, 1.8, z, .38, 0, .9)
