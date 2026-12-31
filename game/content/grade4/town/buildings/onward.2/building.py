"""The locksmith's: a little shop between two padlocks, and on its roof one key, numbered 13, that fits them both. Its
upgrades grow the plain steel padlocks into a big red one and a big yellow one, and the iron key into a great gold one."""
import math

SHOP_W, SHOP_H = 2.9, 3.5
STEEL = "#e6e3e3"                 # the yard's silver
LOCK = 2.75                     # each big padlock's middle
KEY_Y, BOW = 1.6, 7.2           # where the key stands, and its bow's middle
FRONT = -.05                    # the shop's front


def padlock(k, x, y, body, w, h, d, reach, leg, r, plate, z_hole, colour=None):
    """A padlock: its rounded body, its shackle, and a keyhole on a round plate."""
    c = w * .12
    paint = {"colour": colour} if colour else {}
    k.box(body, x, y, 0, w - 2 * c, d, h, **paint)
    k.box(body, x, y, c, w, d, h - 2 * c, **paint)
    for side in (-1, 1):
        for z in (c, h - c):
            k.disc(body, x + side * (w / 2 - c), y, z, c, d, **paint)
    mid = y + d * .45
    for side in (-reach, reach):
        k.cyl("metal", x + side, mid, h, r, leg, colour=STEEL)
    for i in range(30):
        a = math.pi * i / 29
        k.ball("metal", x - reach * math.cos(a), mid, h + leg + reach * math.sin(a), r, colour=STEEL)
    k.disc(plate, x, y - .1, z_hole, plate_r(w), .1)
    k.disc("black", x, y - .18, z_hole + .2, .34, .1)
    k.box("black", x, y - .18, z_hole - .55, .3, .1, .75)


def plate_r(w):
    return w * .3


def key_board(k, y):
    """The key's number."""
    k.sign("13", 0, y, BOW - .75, 1.7, 1.5, letter=2)


def draw(k):
    for x in (-LOCK, LOCK):
        padlock(k, x, 0, "metal", 2.1, 2.6, 1.6, .55, .7, .22, "cream", 1.45, STEEL)
    k.box("wood", 0, FRONT, 0, SHOP_W, 2.5, SHOP_H)
    k.door(0, FRONT, w=1.2, h=1.8, mat="red")
    # the plain iron key, thin, with its number
    k.box("metal", -.25, KEY_Y, SHOP_H, .35, .4, 3.0)
    k.disc("metal", 0, KEY_Y, BOW, 1.15, .4)
    key_board(k, KEY_Y)
