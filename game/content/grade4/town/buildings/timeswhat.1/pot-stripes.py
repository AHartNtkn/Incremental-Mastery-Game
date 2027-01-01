"""Every whole flowerpot glazed teal below its rim."""
U = 1.4                               # one flowerpot's height
XS = (2.1, 3.2, 4.3, 5.4)               # the stacks, from the tower outward
TOP = 4 * U


def draw(k):
    for side, counts in ((-1, (4, 3, 2, 1)), (1, (4, 2, 1, 0))):
        for x, n in zip(XS, counts):
            for i in range(n):
                k.cone("teal", side * x, .54, i * U + .02, .25, .33, U - .68, no_shadow=True)
