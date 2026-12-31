"""Two trees and somewhere to sit under them."""


def draw(k):
    k.tree(-2, 1.8)
    k.tree(2, 2.4, kind="tall")
    k.bench(0, .7)
    k.bush(-3, .5)
    k.bush(3.1, .8, mat="lightleaf")
    k.flowers(0, 0, w=1.8)
