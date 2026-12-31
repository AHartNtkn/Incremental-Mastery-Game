"""The deck painted teal, with a white picket rail."""
U = 1.4                               # one flowerpot's height
XS = (2.1, 3.2, 4.3, 5.4)               # the stacks, from the tower outward
TOP = 4 * U


def draw(k):
    k.box("teal", 0, -.36, TOP - .26, 3.42, .1, .52)
    k.box("teal", 0, -.3, TOP + .2, 3.4, .9, .05)
    for i in range(5):
        k.box("cream", -.9 + .45 * i, -.3, TOP + .25, .24, .14, .75)
    k.box("cream", 0, -.34, TOP + .9, 2.2, .16, .22)
