"""Wind-Up Music: a gramophone with a big brass horn. Turn the handle and everyone dances."""
import math

LIFE = dict(does="dance", at=(-.6, -1.15, 0), face="front")


def draw(k):
    x = -1.83
    k.box("wood", x, -1.15, 0, 1.25, .75, .6)
    k.box("brass", x, -1.18, .46, 1.31, .81, .14)
    k.disc("black", x - .1, -1.18, .25, .2, .06)
    # the horn, its mouth toward us: a flower of brass panels
    k.box("metal", x - .05, -.62, .6, .18, .18, 1.0)
    cx, cz, r = x - .05, 2.0, .59
    for i in range(-8, 8):
        for j in range(-11, 11):
            u, v = (i + .5) * .1, (j + .5) * .1
            q = math.hypot(u, v / 1.35)
            edge = r * (1 + .1 * math.cos(8 * math.atan2(v, u)))
            if q > edge:
                continue
            panel = int((math.atan2(v / 1.35, u) + math.pi + math.pi / 8) / (math.pi / 4)) % 2
            if q > edge - .11:
                colour = "#ffeea2"
            elif q < .14:
                colour = "#461c7a"
            elif q < .26:
                colour = "#8b5846"
            else:
                colour = "#ffc800" if panel else "#ffee00"
            k.box("brass", cx + u, -.75, cz + v - .05, .1, .16, .1, colour=colour, no_shadow=True)
    # the pipe that carries the sound up to the horn
    k.box("brass", x, -1.05, .6, .26, .14, 1.0)
    k.box("brass", x - .18, -1.05, .6, .62, .14, .14)
    # the crank
    k.box("metal", x + .74, -1.0, .25, .22, .1, .14)
    k.box("metal", x + .84, -1.0, .25, .12, .1, .5)
    k.ball("red", x + .88, -1.02, .82, .16)
