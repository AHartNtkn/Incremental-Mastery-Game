"""The ticket hall between the towers, in blue blocks, with a window each side of the door."""
def draw(k):
    for x in (-1.175, 1.175):
        k.box("blueblock", x, .07, 0, 1.05, .03, 1.8)
    for x in (-1.2, 1.2):
        k.window(x, .07, .6, .45, .8)
