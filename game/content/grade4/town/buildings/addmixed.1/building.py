"""Add mixed numbers: a pie house, whole pies on the roof and the loose slices closing up into one more."""
import math


def draw(k):
    k.cyl("white", 0, 2.6, 0, 3.4, .35)
    k.cone("metal", 0, 2.6, .35, 2.5, 3.1, 2)
    k.cyl("bread", 0, 2.6, 2.3, 3.25, .7)
    for i in range(14):
        a = math.pi * (1 + (i + .5) / 14)
        k.ball("crust", 3.1 * math.cos(a), 2.6 + 3.1 * math.sin(a), 2.95, .36, .8)
    k.cyl("filling", 0, 2.6, 2.4, 2.75, .68)
    k.door(0, -.12, w=1.3, h=1.75, mat="red")
    k.window(-1.7, .55, .9, .6, .75)
    k.window(1.7, .55, .9, .6, .75)
    # a stand with one whole pie, and three quarters of the next
    k.cyl("cream", 0, 2.8, 3, .4, 1.4)
    k.cyl("white", 0, 2.8, 4.4, 2, .2)
    k.cone("bread", 0, 2.8, 4.6, 1.5, 1.75, .8)
    k.cyl("filling", 0, 2.8, 4.75, 1.5, .7)
    k.cyl("cream", 0, 2.8, 5.45, .3, .9)
    k.cyl("white", 0, 2.8, 6.3, 1.4, .18)
    k.turned("bread", -.5, 3.2, 6.5, .9, .9, .55, .1)
    k.turned("bread", .5, 3.2, 6.5, .9, .9, .55, -.1)
    k.turned("bread", -.5, 2.3, 6.5, .9, .9, .55, -.1)
    k.box("filling", -.5, 1.95, 6.62, .8, .1, .3)
    k.ball("red", 0, 2.9, 7.3, .3)
