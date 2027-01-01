"""The upper floor painted white, with a big round porthole window."""
U = 1.4                               # one flowerpot's height
XS = (2.1, 3.2, 4.3, 5.4)               # the stacks, from the tower outward
TOP = 4 * U


def draw(k):
    k.box("cream", 0, -.05, 3.1, 2.2, .05, TOP - .65 - 3.1)
    k.disc("teal", 0, -.14, 4.05, .85, .09)
    k.disc("window", 0, -.19, 4.05, .62, .06)
    k.box("cream", 0, -.22, 3.45, .14, .06, 1.2)
    k.box("cream", 0, -.22, 3.98, 1.22, .06, .14)
