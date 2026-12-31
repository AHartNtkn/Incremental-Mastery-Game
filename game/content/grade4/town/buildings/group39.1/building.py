"""Bring down and compare: the goods lift. One number block is left waiting on the landing and the lift brings the next
one down beside it, to make one bigger number. Its upgrades paint the plank warehouse coral, add its two towers, gild the
lift and hang the green light that says the new number is big enough to share out."""

SHAFT = .5          # the middle of the lift
POSTS = (SHAFT - 1.45, SHAFT + 1.45)


def numblock(k, t, x, z):
    k.box("white", x, .25, z, 2.2, 1.0, 2.4, text=t, ink="navy", letter=3)


def draw(k):
    s = SHAFT
    # the plank warehouse, its roof the landing
    k.box("lightwood", 0, 0, 0, 7.1, 3.0, 2.9)
    k.box("wood", 0, -.14, 2.65, 6.8, .3, .35)
    k.box("cream", 0, .16, 2.9, 6.8, 2.84, .1)
    k.door(-2.2, 0)
    k.windows((.4, 2.3), 0, .5, 1.2, 1.15)
    # the lift's frame and its little wooden pulley
    for x in POSTS:
        k.box("wood", x, 1.4, 3.0, .45, .6, 5.3)
    k.box("wood", s, 1.4, 7.9, 3.35, .6, .45)
    k.disc("wood", s, 1.45, 8.75, .55, .25)
    k.disc("darkwood", s, 1.35, 8.75, .2, .12)
    for x in (s - .95, s + .95):
        k.box("black", x, .8, 6.9, .14, .14, 1.6, no_shadow=True)
    # the lift's car, still a little way up, and the one left over, waiting
    k.box("wood", s, .1, 3.9, 2.6, 1.35, .4)
    numblock(k, "5", s, 4.3)
    k.box("wood", s, .2, 6.7, 2.6, 1.1, .35)
    numblock(k, "1", s - 2.65, 3.0)
