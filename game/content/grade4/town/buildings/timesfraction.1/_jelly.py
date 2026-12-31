"""What the jelly works is drawn with: the fluted moulds. Shared by the building and its upgrades."""
import math

H = 3.0       # the walls
EAVE = .35    # the roof slab
ROOF = H + EAVE


ROW = .1414   # one pixel of height
# what each colour is given as, to come out as meant on a face that looks at us
BODY, LIGHT, SIDE, EDGE, SHINE, MARKS, GLINT = "#bdea86", "#d8ff90", "#a5da74", "#72a759", "#d8ff90", "#98ca6c", "#ffffff"


def jelly(k, x, y, z, half, q, filled, lean=0, bands=4, flutes=3, swell=.2):
    """A fluted jelly mould, painted a pixel at a time: `bands` equal quarters, each a round swell with a scalloped
    edge, the top one a dome. The lower `filled` quarters are jelly, the rest clear glass."""
    rows = round(bands * q / ROW)
    qp = q / ROW                        # pixels in a quarter
    across = int(round(half * 1.15 / .1))

    def width(h):
        w = half * (1.03 - .035 * h) * (1 + swell * (abs(math.sin(math.pi * h)) ** .5 - .75))
        if h > bands - 1:
            w *= math.sqrt(max(0, 1 - .55 * (h - bands + 1) ** 3))
        return w

    def shift(h):
        return round(lean * math.sin(h * 1.25) / .1)

    def inside(i, r):
        if r < 0 or r >= rows:
            return False
        h = (r + .5) / qp
        u = (i + .5 - shift(h)) * .1
        top = bands - (.2 * (1 - abs(math.cos(u / half * math.pi * flutes / 2))) if bands > 1 else 0)
        return abs(u) <= width(h) and h <= top

    def scallop(u):
        return .2 * (abs(math.sin(u * math.pi * flutes / 2 + math.pi / 2 * (flutes % 2))) - .6)

    def paint(i, r):
        h = (r + .5) / qp
        u = ((i + .5 - shift(h)) * .1) / max(width(h), .1)
        edge = not (inside(i - 1, r) and inside(i + 1, r) and inside(i, r + 1))
        wave = h - scallop(u)           # height measured from the scalloped marks
        jam = wave < filled if filled < bands else True
        mark = round(wave)
        near = (wave - mark) * qp       # pixels above the nearest mark
        if not jam:
            if edge:
                return "white", "#7bb4e0"
            if -.66 < u < -.46 or (-.32 < u < -.22 and (h % 1) > .3):
                return "white", "#faf3e0"
            return "white", "#e4ffff" if u < .4 else "#c4eef6"
        if edge:
            return "green", EDGE
        if filled < bands and (filled - wave) * qp < 1.4:
            return "green", SHINE       # the jelly's own face
        if 0 < mark <= min(filled, bands - 1) and -.5 <= near < .5:
            return "green", MARKS       # the mark between two quarters
        if 0 < mark <= min(filled, bands - 1) and -2.5 <= near < -.5 and u < .35:
            return "green", SHINE       # light on the swell below it
        if -.68 < u < -.5 and .3 < wave % 1 < .72:
            return "white", GLINT       # the wet glint on each swell
        if u > .58:
            return "green", SIDE
        if u < -.2:
            return "green", LIGHT
        return "green", BODY

    for r in range(rows):
        run, last = None, None
        for i in range(-across - 3, across + 4):
            now = paint(i, r) if inside(i, r) else None
            if now != last:
                if last:
                    k.box(last[0], x + (run + i) * .05, y, z + r * ROW, (i - run) * .1, .16, ROW, colour=last[1])
                run, last = i, now


def cherry(k, x, y, z, r=.3):
    k.ball("apple", x, y, z, r)
    k.box("white", x - r * .5, y - r - .02, z + r * .2, .12, .06, .14, colour="#faf3e0", no_shadow=True)


def big(k, x, lean):
    """A giant mould on its platter on the roof."""
    half, q, z = 1.42, 1.1, ROOF
    k.box("white", x, .85, z, 3.1, .9, .22)
    jelly(k, x, 1.0, z + .22, half, q, 3, lean)
    cherry(k, x + .1, .93, z + .22 + 1.5 * q, .31)


def window(k, side):
    """One half of the shop front, painted, with its window: x from 1.05 to 5 on the left (-1) or the right (1)."""
    x = side * 3.025
    k.box("purple", x, -.08, .45, 3.95, .06, 2.15)
    k.box("cream", x, -.12, .68, 3.56, .06, 1.88)
    k.box("purple", x, -.18, .8, 3.3, .06, 1.66, colour="#8662b3")
    k.box("white", x, -.4, .72, 3.56, .26, .14)


def whole_jelly(k, x):
    jelly(k, x, -.3, .86, .72, .38, 4, .04, swell=.13)
    cherry(k, x, -.36, .86 + 4 * .38 + .1, .24)
