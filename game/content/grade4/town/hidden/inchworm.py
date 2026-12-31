"""The bookworm's cousin, who measures the Measuring Corner's signpost one mark at a time, in a builder's hat: out to the end,
a look down, a look at you, and back to check it."""
from sprites import main, np, patch, put

W, H = 32, 18
BASE, MID = patch("mark-measure", 12, 34, W, H)
C = dict(g="#98ca6c", G="#5a9c48", k="#2b2140", y="#fbca67", Y="#e0ab3e", w="#faf3e0")
FEET = 15  # the row above the upper ruler
POLE = 11  # it comes out from behind the post
yy, xx = np.mgrid[:H, :W]
INCH = 5   # from one mark of the ruler to the next


def worm(a, tail, stretched, face, blink=False, rear=False):
    """Its tail at column `tail`; stretched out it is 9 long, and drawn up it is 4 with its middle in the air."""
    if rear:
        rows = ["......yy..", ".....yyyY.", ".....ggggg", f".....g{'g' if blink else 'k'}g{'g' if blink else 'k'}g", ".....ggggG", "......ggG.", ".....ggG..", "ggggggG...", "GGGGGG...."]
    elif stretched:
        rows = ["......yy.", ".....yyyY", ".....gggg", f"ggggggg{'g' if blink else 'k'}g", "GGGGGGggG"]
    else:
        rows = ["....yy..", ".g.yyyY.", "gggGgggg", f"g.Gggg{'g' if blink else 'k'}g", "G..GGggG"]
    if face < 0:
        rows = [r[::-1] for r in rows]
    n = max(map(len, rows))
    x = tail if face > 0 else tail - n + 1
    put(a, C, rows, x, FEET - len(rows), xx >= POLE)


def frame(t):
    a = BASE.copy()
    if t < 0:
        return a
    STEP = .8
    if t < 3 * STEP:
        k, u = divmod(t, STEP)
        at = POLE - 6 + INCH * int(k)
        worm(a, at + (INCH - 1 if u > STEP / 2 else 0), u <= STEP / 2, 1)
    elif t < 4.9:
        u, at = t - 3 * STEP, POLE - 6 + INCH * 3
        worm(a, at, True, 1, 1.0 < u < 1.15, u > .5)
    else:
        k, u = divmod(t - 4.9, STEP)
        at = POLE - 6 + INCH * 3 + 8 - INCH * int(k)
        worm(a, at - (INCH - 1 if u > STEP / 2 else 0), u <= STEP / 2, -1)
    return a


if __name__ == "__main__":
    main("inchworm", frame, BASE, MID, 76, "mark-measure", (2, 5, 26, 18 - 5), "tiptoe", [.2, .6, 1, 1.4, 1.8, 2.2, 3.3, 5, 5.5, 6, 6.6, 7.2])
