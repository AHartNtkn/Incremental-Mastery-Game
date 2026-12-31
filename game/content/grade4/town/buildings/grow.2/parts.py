"""What the rabbit carrot and its upgrades share. Everything is drawn dot by dot: `px` is a pixel right of the middle and
`row` a row of the picture (height plus depth), so that the steps fit each other like pieces of a jigsaw."""
import math

import numpy as np

PX = 2 ** .5 / 10                    # one row of the picture, in units of height plus depth
TIP, TOP = -12, 69                   # the carrot's point and crown, in rows
ROWS = (7, 21, 35, 49)               # where each row of windows begins
PITCH = 9                            # pixels from one window to the next
MOUND = 34                           # how far from the middle each burrow is


def dot(k, px, row, colour, y):
    """One pixel, its face tipped up to the sky so that it shows its own colour. It casts no shadow."""
    z, h, t = row * PX - y, PX / 1.5, .03
    n = (0, -2 / 5 ** .5, 1 / 5 ** .5)
    back, c = (0, -n[1], -n[2]), n[1] * y + n[2] * z
    x = px / 10
    k.poly("white", [(n, c), (back, t * -n[1] - c), ((-1, 0, 0), -x), ((1, 0, 0), x + .1), ((0, 0, -1), -z), ((0, 0, 1), z + h)],
           (x, y, z), (x + .1, y + h / 2 + t, z + h), colour=colour, no_shadow=True)


def shadow(k, row, px0, px1, y):
    """What throws the shadow of a row of dots, standing just behind them."""
    k.box("white", (px0 + px1) / 20, y + .3, max(0, row * PX - y - .3), (px1 - px0) / 10, .05, PX, cast_only=True)


def lean(row):
    """How far back the carrot's face lies on a row: it leans away as it rises."""
    return -1.7 + .42 * (row * PX + 1.7)


def half(row):
    """The carrot's half width on a row, in pixels."""
    return float(np.interp(row, [TIP, -9, 0, 7, 21, 35, 49, 54, 59, 63, 66, 68, TOP],
                           [0.6, 3, 8.5, 13, 22, 30.5, 38.5, 41, 40.5, 37, 30, 21, 11]))


def window(width=7, height=11):
    """The dots of a window with rounded corners."""
    return [(i, j) for j in range(height) for i in range(width) if not (i in (0, width - 1) and j in (0, height - 1))]


def places(n):
    """The left dot of each of the n windows of a row."""
    return [int(math.floor((i - (n - 1) / 2) * PITCH + .5)) - 3 for i in range(n)]


# a rabbit at its window: h the dark behind it, w fur, p pink, k eye
RABBIT = [".hhhhh.",
          "hwwhwwh",
          "hwphpwh",
          "hwphpwh",
          "hwwhwwh",
          "wwwwwww",
          "wkwwwkw",
          "wkwwwkw",
          "wwwpwww",
          "hwwwwwh",
          ".hhhhh."]
INK = {"h": "#4e2c2f", "w": "#faf3e0", "p": "#d89898", "k": "#38343f"}


def rabbits(k, row, lefts):
    for left in lefts:
        for j, line in enumerate(reversed(RABBIT)):
            for i, c in enumerate(line):
                if c != ".":
                    dot(k, left + i, row + j, INK[c], lean(row + j) - .12)


def sprite(k, pixels, y):
    """{(px, row): colour} on one upright plane."""
    for (px, row), colour in pixels.items():
        dot(k, px, row, colour, y)


def leaves(fronds, height, base, thick=1.0):
    """Feathery fronds from one crown, each a stalk with pointed leaflets: {(px, row): colour}."""
    yy, xx = np.mgrid[0:height, -22:23]
    pic = {}

    def stroke(ax, az, bx, bz, r0, r1):
        dx, dz = bx - ax, bz - az
        t = np.clip(((xx - ax) * dx + (yy - az) * dz) / (dx * dx + dz * dz), 0, 1)
        return np.hypot(xx - ax - t * dx, yy - az - t * dz) <= r0 + (r1 - r0) * t

    for tx, tz in fronds:
        a = math.atan2(tz, tx)
        long = math.hypot(tx, tz) / 26
        whole = stroke(0, 0, tx * .75, tz * .75, .8, .8) | stroke(tx * .66, tz * .66, tx, tz, 2.3 * thick, .4)
        for t, size in ((.46, 6.0), (.7, 5.0)):
            for side in (-1, 1):
                whole |= stroke(tx * t, tz * t, tx * t + size * long * math.cos(a + side * .75), tz * t + size * long * math.sin(a + side * .75), 1.5 * thick, .4)
        edge = np.zeros_like(whole)
        for axis, step in ((0, 1), (0, -1), (1, 1), (1, -1)):
            edge |= np.roll(whole, step, axis) & ~whole
        midrib = stroke(tx * .3, tz * .3, tx * .93, tz * .93, .5, .5)
        for j, i in zip(*np.nonzero(edge)):
            pic[int(i) - 22, base + int(j)] = "#2d514a"
        for j, i in zip(*np.nonzero(whole)):
            pic[int(i) - 22, base + int(j)] = "#54924f" if midrib[j, i] else "#a5da74" if tx <= 0 else "#88ba5d"
    return pic


def mound(cx, rx=20, ry=27, foot=-10):
    """The dots of a round burrow hill: {(px, row): (across -1..1, up 0..1, on its edge)}."""
    out = {}
    for row in range(foot, foot + ry):
        for px in range(cx - rx, cx + rx):
            a, u = (px + .5 - cx) / rx, (row + .5 - foot) / ry
            if a * a + u * u <= 1:
                edge = (abs(px + .5 - cx) + 1) ** 2 / rx ** 2 + (row - foot + 1.5) ** 2 / ry ** 2 > 1
                out[px, row] = (a, u, edge)
    return out


def shade(a, u, edge, colours, checker=0):
    """Lit from over our left shoulder: (edge, dark, middle, light)."""
    line, dark, mid, light = colours
    if edge:
        return line
    lit = -.65 * a + .75 * u
    lit += .07 * checker
    return light if lit > .62 else dark if lit < .02 else mid


EARTH = ("#5e3b32", "#8b5846", "#a57c5f", "#c39d63")
TURF = ("#1e3841", "#437454", "#54924f", "#72a759")
MOUND_Y = -1.4


def turf(cells, foot, above):
    """A cap of grass on a burrow, its hem in scallops, with a few flowers."""
    pic = {}
    for (px, row), (a, u, edge) in cells.items():
        hem = foot + above + (0, 1, 1, 0, -1, -1)[px % 6]
        if row >= hem:
            pic[px, row] = shade(a, u, edge or row == hem, TURF, (px + row) % 2 * 2 - 1)
    for n, (px, row) in enumerate(sorted(pic)):
        if n % 29 == 11 and (px, row + 1) in pic and (px + 1, row) in pic:
            colour = ("#faf3e0", "#eeada4", "#ffeea2")[n // 29 % 3]
            for at in ((px, row), (px + 1, row), (px, row + 1), (px + 1, row + 1)):
                pic[at] = colour
    return pic


def porthole(cx, cy, r=5):
    """A round lit window with a cream frame and a cross: {(px, row): colour}."""
    pic = {}
    for row in range(cy - r, cy + r + 1):
        for px in range(cx - r, cx + r + 1):
            d = math.hypot(px - cx, row - cy)
            if d <= r + .3:
                pic[px, row] = "#5e3b32" if d > r - .6 else "#faf3e0" if d > r - 1.8 or px == cx or row == cy else "#f9cc69" if row > cy else "#e3b347"
    return pic


def door(cx, foot, width, height, frame, wood, plank):
    """A door with a round head."""
    pic = {}
    r = width / 2
    for row in range(height):
        for px in range(cx - width // 2, cx + width // 2):
            dx, up = px + .5 - cx, row - (height - r)
            inside = lambda s: abs(dx) <= r - s and (up <= 0 or math.hypot(dx, up + .5) <= r - s)
            if inside(0):
                pic[px, foot + row] = (wood if (px - cx) % 3 else plank) if inside(2) else frame
    return pic
