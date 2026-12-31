"""The ruler's ticks along the front edge of the roof: long under each number, middling halfway, short between."""


def draw(k):
    for i in range(-10, 11):
        x = i * .375
        length, width = (.6, .2) if i % 4 == 0 else (.42, .14) if i % 2 == 0 else (.22, .1)
        k.box("black", x, -.02, 5.3, width, length, .04, no_shadow=True)
