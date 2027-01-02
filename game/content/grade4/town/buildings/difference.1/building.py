"""Two numbers side by side: the optician's little shop, wearing small wire spectacles over two sleepy eyes, and always asking which of two is larger."""
import math

H, Z, C = 3.3, 5.0, 1.9      # the roof, the spectacles' middle, and each eye's distance from the middle


def draw(k):
    k.box("card", 0, 0, 0, 4.2, 3.2, H)
    k.box("cream", 0, -.1, H - .12, 4.3, 3.4, .22)
    k.door(0, 0, w=1.3, h=1.9, mat="red")
    for s in (-1, 1):
        x = s * C
        k.box("metal", x, .3, H, .3, .2, Z - 1.25 - H)             # it stands on a little stem
        k.disc("metal", x, .02, Z, 1.34, .1)
        k.disc("glass", x, -.02, Z, 1.18, .04)
        # a sleepy eye: the lid half way down
        k.disc("white", x, -.04, Z, .95, .02)
        k.disc("blue", x, -.06, Z - .2, .5, .02)
        k.disc("black", x, -.08, Z - .22, .27, .02)
        for i in range(8):
            dz = .02 + i * .12
            k.box("pink", x, -.11, Z + dz, 2 * math.sqrt(max(.97 ** 2 - dz ** 2, .04)), .02, .13, no_shadow=True)
        k.box("purple", x, -.13, Z - .06, 1.9, .02, .16, no_shadow=True)
        # the wire arm, and the lamp that will say this eye has passed
        k.box("metal", s * 3.75, .2, Z + .28, 1.06, .12, .16)
        k.box("metal", x, .2, Z + 1.3, .2, .12, .65)
        k.disc("metal", x, .14, Z + 2.2, .46, .1)
        k.disc("eraser", x, .12, Z + 2.2, .3, .04)
    k.box("metal", 0, -.02, Z + .45, 1.3, .14, .2)
