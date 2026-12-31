"""The octopus who lives in the park's fountain (hidden.json, octopus), as blue-violet as ink, with a pen: it comes up, looks
about, writes a flourish in the air, waves, and is so shy at being seen that it sinks away in a cloud of its own ink.

    python3 octopus.py [sheet.png]     writes octopus.png and its entry in hidden.json, and a sheet to look at"""
import sys

import numpy as np

from sprites import look, patch, rgb, save

W, H = 46, 36
BASE, (X, Y) = patch("lot-fountain", 15, 46, W, H)
PARK = (0, -112)  # where the park's fountain stands (layout.json)
C = dict(d="#4a3178", p="#7b5bb0", l="#a98bd6", w="#faf3e0", k="#2b2140", c="#ee9aa6", y="#fbca67", o="#e0ab3e", n="#2b2140", b="#7cb3e0", s="#afd3dd", m="#4a3178")
yy, xx = np.mgrid[:H, :W]
WATER = (((xx + .5 - 23) / 19) ** 2 + ((yy + .5 - 16) / 13) ** 2 <= 1) & (BASE[..., 2] > BASE[..., 0].astype(int) + 40)
FACE = {"you": ("kw wk", "kw wk"), "left": ("kw kw", "kw kw"), "up": ("wk wk", "ww ww"), "shut": ("pp pp", "kk kk")}
LINE, MID = 26, 21  # the row the water meets it at, and its middle


def octopus(a, up, look, blush, smile, left, right):
    """Standing `up` rows out of the water."""
    clip = yy < LINE
    e = FACE[look]
    top = LINE - up
    face = ["dpp" + r.replace(" ", "ppp") + "ppd" for r in (e[0], e[0], e[1])]
    body = ["....ddddd....", "..ddlllppdd..", ".dlllpppppdd.", ".dllppppppdd.", "dllppppppppdd", "dlpppppppppdd", *face,
            "dcc" + ("pmpppmp" if smile else "ppppppp") + "ccd" if blush else "dpp" + ("pmpppmp" if smile else "ppppppp") + "ppd",
            "dppp" + ("pmmmp" if smile else "ppmpp") + "pppd", ".dppppppppdd.", "ddpppppppppdd"]
    put(a, body, MID - 6, top, clip)
    if left is not None:
        arm(a, (MID - 7, LINE), (MID - 12, LINE - 2), [(MID - 11, LINE - 9), (MID - 14, LINE - 8)][left], clip)
    if right is not None:
        dx, dy = [(0, 0), (2, -1), (3, -3), (1, -4), (-1, -3)][right]
        hand = (MID + 10 + dx, LINE - 7 + dy)
        put(a, ["...yy", "..yo.", ".yo..", "ww...", "n...."], hand[0] - 1, hand[1] - 3)
        arm(a, (MID + 7, LINE), (MID + 13, LINE - 1), hand, clip)
    # the water around it
    if up > 1:
        r = 8 + (up > 8)
        for x in range(MID - r, MID + r + 1):
            if (x + up) % 5:
                a[LINE + (abs(x - MID) < r - 2), x] = rgb(C["s"])


def arm(a, foot, elbow, hand, clip):
    """An arm two pixels thick, bending from the water to its hand."""
    for k, c in ((1, "d"), (0, "p")):  # its far side in shadow
        for t in np.linspace(0, 1, 30):
            x, y = ((1 - t) ** 2 * f + 2 * t * (1 - t) * e + t * t * h for f, e, h in zip(foot, elbow, hand))
            put(a, [c * (2 - k)], int(x) + k, int(y) + k, clip)


def put(a, rows, x, y, clip=None):
    from sprites import put as paint
    paint(a, C, rows, x, y, clip)


def frame(t):
    a = BASE.copy()
    if t < 0:
        return a
    if t < .8:  # bubbles
        for x, y, s in [(MID - 2, LINE - 1, 0), (MID + 2, LINE + 1, .2), (MID, LINE - 3, .35), (MID + 3, LINE - 2, .5)]:
            if 0 <= t - s < .25:
                put(a, ["s"], x, y)
            elif .25 <= t - s < .45:
                put(a, [".s.", "s.s", ".s."], x - 1, y - 1)
        return a
    if t < 6.3:
        rise = min(1, (t - .8) / .9)
        up = round(13 * rise * (2 - rise)) if t < 5 else round(13 * max(0, 1 - (t - 5) / .9) ** .8)
        look, blush, smile, left, right = "you", False, False, None, None
        if t < 2.1: pass
        elif t < 2.5: look = "left"
        elif t < 2.6: look = "shut"
        elif t < 3.7: look, right = "up", int((t - 2.6) * 5) % 5
        elif t < 3.8: look = "shut"
        elif t < 5: blush, smile, left = True, True, int((t - 3.8) * 4) % 2
        else: look, blush = "shut", True
        if up > 0:
            octopus(a, up, look, blush, smile, left, right)
    if t > 5.1:  # its ink, spreading and then thinning away
        r = 13 * min(1, (t - 5.1) / 1.1)
        thin = max(0, (t - 6.2) / 1.2)
        d = np.hypot((xx + .5 - MID) / 1.35, (yy + .5 - LINE + 1) * 1.5) + 1.3 * np.sin(np.arctan2(yy - LINE + 1, xx - MID) * 5)
        speck = np.array([0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5]).reshape(4, 4)[yy % 4, xx % 4] / 16
        ink = WATER & (d < r) & (speck >= thin) & (a == BASE).all(2)
        a[ink] = rgb("#4c4696")
        a[ink & (d < r * .55)] = rgb("#3c2f78")
    return a


if __name__ == "__main__":
    if len(sys.argv) > 1:
        look(frame, [.1, .5, 1.0, 1.3, 1.9, 2.3, 2.7, 3.0, 3.3, 4.0, 4.3, 5.3, 5.6, 6.0, 6.4, 6.9], sys.argv[1])
    save("octopus", frame, BASE, 74, PARK[0] + X, PARK[1] + Y, PARK[1] + .01, (4, 3, 38, 30), "bubbles")
