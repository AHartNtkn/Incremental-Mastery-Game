"""A white lip for the duck stream, strung with fairground bulbs."""

def draw(k):
    k.box("white", 0, -1.045, 2.74, 6.1, .01, .34)
    for i in range(9):
        k.ball("lamp" if i % 2 else "red", -2.8 + i * .7, -1.06, 2.92, .13, no_shadow=True)
