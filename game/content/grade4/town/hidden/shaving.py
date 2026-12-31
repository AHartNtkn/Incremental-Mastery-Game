"""What comes out of Sharpener Yard's pump: a curl of pencil shaving, which turns out to be a moth. It flutters round, rests on
the handle, and goes behind the pump."""
import math

from sprites import main, np, patch, put, solid

W, H = 44, 44
BASE, MID = patch("mark-sharpen", -4, 38, W, H)
C = dict(w="#f3e3b8", W="#d7ae76", r="#9e3443", k="#4e2c2f")
yy, xx = np.mgrid[:H, :W]
SPOUT, KNOB = (34, 27), (7, 23)
OPEN = ["rr.....rr", "rwr.k.rwr", "rwwrkrwwr", ".rwWkWwr.", ".rwrkrwr.", "..r.k.r.."]
HALF = ["..r...r..", ".rwrkrwr.", ".rwWkWwr.", ".rwWkWwr.", "..rrkrr..", "....k...."]
SHUT = ["...rr", "..rwr", ".rwwr", "rwWwr", "kkkkr"]


def frame(t):
    a = BASE.copy()
    if t < .2 or t >= 6.8:
        return a
    if t < 1.6:  # the shaving uncurls out of the spout and hangs there
        n = min(3, int((t - .2) * 5))
        rows = [["r"], ["rrr", "rwr", ".r."], [".rrrr.", "rwwwwr", "rw..rr", ".r...."], [".rrrr.", "rwwwwr", "rwrrwr", "rwr.rr", ".rwr..", "..rr.."]][n]
        put(a, C, rows, SPOUT[0] - 1, SPOUT[1] + (0 if t < 1 else [0, 0, 1, 1, 0, 0][int((t - 1) * 10)]))
        return a
    behind = None
    if t < 3.6:  # up over the pump and down to the handle
        u = (t - 1.6) / 2
        u = u * u * (3 - 2 * u)
        x = SPOUT[0] + (KNOB[0] - SPOUT[0]) * u
        y = SPOUT[1] + (KNOB[1] - 3 - SPOUT[1]) * u - 15 * math.sin(math.pi * u) + 1.5 * math.sin(t * 9)
    elif t < 5.3:
        x, y = KNOB[0], KNOB[1] - 3
    else:
        u = (t - 5.3) / 1.5
        x, y = KNOB[0] + 13 * u, KNOB[1] - 3 - 9 * math.sin(math.pi * min(1, u * 1.1)) + 5 * u
        behind = ~solid(BASE)
    if 3.6 <= t < 5.3:
        rows = SHUT if int((t - 3.6) * 2.4) % 2 == 0 else HALF
    else:
        rows = [OPEN, HALF][int(t * 7) % 2]
    put(a, C, rows, round(x) - len(rows[0]) // 2, round(y) - 2, behind)
    return a


if __name__ == "__main__":
    main("shaving", frame, BASE, MID, 68, "mark-sharpen", (4, 12, 38, 32), "flutter", [.3, .7, 1.1, 1.7, 2.2, 2.6, 3.1, 3.8, 4.2, 5.5, 6, 6.4])
