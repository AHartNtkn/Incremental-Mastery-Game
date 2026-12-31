"""What the weigh house's pieces share: the iron weights and pans, the chains, the beam."""
import numpy as np

SIDES = (-1, 1)
Y, LOW, BEAM = 2.0, 4.45, 7.5   # the balance's depth, the pans' underside, the beam's foot
PAN = 3.35                     # a pan's middle, from the post


def weight(k, mat, x, y, z, r, h, ring):
    """A painted kitchen weight with a ring on top."""
    k.cyl(mat, x, y, z, r, h)
    for a in np.linspace(0, 2 * np.pi, 28, endpoint=False):
        k.ball("black", x + ring * np.cos(a), y, z + h + ring * .8 + ring * np.sin(a), .07, no_shadow=True)


def pan(k, s, mat, grow=0.0):
    """A pan and the step its back row of little weights stands on (on the right only)."""
    x = s * PAN
    k.box(mat, x, .9 - grow, LOW, 3.2 + 2 * grow, 1.5, .24 + grow)
    k.box(mat, x, 1.05 - grow, LOW - .24, 2.5 + 2 * grow, 1.1, .26)
    if s > 0:
        k.box(mat, x, 1.7 - grow, LOW + .24, 3.1 + 2 * grow, .6, .56 + grow)


def chains(k, s, mat):
    for side in SIDES:
        x0, z0, x1, z1 = s * PAN, BEAM - .8, s * PAN + side * 1.45, LOW + .3
        for t in np.linspace(0, 1, 11):
            k.ball(mat, x0 + (x1 - x0) * t, 2.2, z0 + (z1 - z0) * t, .13)


def arm(k, s, mat, grow=0.0):
    """One arm of the beam, outside the middle boss, with its end knob."""
    k.box(mat, s * 2.33, Y - .1 - grow, BEAM, 2.24, .5, .45 + grow)
    k.ball(mat, s * 3.45, Y - grow, BEAM + .08, .42 + grow)
