"""A chalk ring on the ground for a game of marbles."""
import math


def draw(k):
    def ring():
        for i in range(48):
            a = i * math.pi / 24
            k.box("blue", 4.05 + .85 * math.cos(a), -1.3 + .6 * math.sin(a), 0, .2, .2, .08)
    k.on_ground(ring)
    for dx, dy, mat in ((-.3, .1, "red"), (.25, .25, "yellow"), (.1, -.25, "green")):
        k.ball(mat, 4.05 + dx, -1.3 + dy, .28, .27)
