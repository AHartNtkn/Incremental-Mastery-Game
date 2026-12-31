"""Add inside an expression: a savings bank that is a giant piggy bank. On the first day it is a plain, sleepy pig with a
small plus coin dropping in on top of the little it has saved."""


def draw(k):
    cy, cz = 2.3, 3.5
    # legs
    for x in (-2.6, 1.9):
        k.cyl("pink", x, .9, 0, .82, 2.2)
    for x in (-1.6, 2.9):
        k.cyl("pink", x, 3.2, 0, .7, 2.2)
    # body
    k.ball("pink", -1.6, cy, cz, 2.4)
    k.rod("pink", -.6, cy, cz, 2.4, 2.0)
    k.ball("pink", .5, cy, cz, 2.4)
    # head, with small ears, shut eyes and a button of a snout
    k.ball("pink", 2.7, 1.3, 4.3, 1.75)
    for x in (1.75, 3.6):
        k.pyramid("pink", x, 1.1, 5.4, .8, .7, .85)
    k.disc("ham", 3.05, -.65, 3.85, .62, .5)
    for x in (2.8, 3.3):
        k.box("red", x, -.73, 3.7, .18, .1, .3, no_shadow=True)
    for x in (2.2, 3.75):
        k.box("black", x, -.56, 5.14, .36, .16, .14, no_shadow=True)
    # door
    k.box("pink", -.35, -.35, 0, 2.0, 1.0, 2.35)
    k.door(-.35, -.35, step=False)
    # a little window on the little saved so far
    k.box("cream", -.35, -.35, 3.4, 1.4, .5, 1.3)
    k.box("navy", -.35, -.45, 3.55, 1.1, .2, 1.0)
    for i in range(2):
        k.box("yellow", -.35, -.6, 3.55 + i * .32, .65, .15, .2, no_shadow=True)
        k.box("crust", -.35, -.57, 3.75 + i * .32, .65, .12, .12, no_shadow=True)
    # the slot and the coin going in
    k.box("black", -.35, 1.3, 5.7, 1.9, .8, .28)
    k.disc("brass", -.35, 1.5, 6.9, .75, .4)
    k.disc("lamp", -.35, 1.4, 6.9, .6, .15)
    k.box("navy", -.35, 1.28, 6.8, .75, .12, .25, no_shadow=True)
    k.box("navy", -.35, 1.28, 6.57, .25, .12, .75, no_shadow=True)
