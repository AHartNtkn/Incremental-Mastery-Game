"""The chameleon on the Art Table's mobile, on the pole all along and just its colour: it looks at each paper shape in turn and
tries that one on, meets your eye, and is a pole again."""
from sprites import main, np, patch, put, rgb

BASE, MID = patch("mark-art", 0, 44, 36, 38)
X, Y = 12, 14
SHAPE = ["...bbb....", "..bbbbb...", "..bwwbbb..", "..bwwbbh..", "...bbbbh..", "..fbbbbh..", "ffbbbbbh..", "..bbbbbh..", "..fbbbbh..", ".ffbbbbh..", "....bbh...", "....bh....", ".hh.bh....", "h..hh.....", "h.h.h.....", ".hhh......"]
SKIN = dict(pole=("#5c3d38", "#4c3d48"), orange=("#ea8a3c", "#b9643a"), teal=("#3a9c97", "#2b6f7b"), pink=("#ee9aa6", "#b87a90"), purple=("#7b5bb0", "#5c4190"), blush=("#f2a48a", "#d9707a"))
#        from, colour, where its eye looks: columns and rows from the eye's corner
PLAY = [(.2, "pole", (0, 1)), (.9, "pole", (0, 0)), (1.3, "orange", (0, 0)), (2.1, "orange", (1, 0)), (2.4, "teal", (0, 0)), (3.1, "teal", (1, 1)), (3.4, "pink", (1, 1)), (4.1, "pink", (1, 0)), (4.4, "purple", (1, 0)), (5.2, "purple", (0, 1)), (5.6, "blush", (0, 1)), (6.3, "pole", (0, 1)), (6.7, "pole", None)]


def frame(t):
    a = BASE.copy()
    now = [p for p in PLAY if p[0] <= t]
    if not now or t >= 7:
        return a
    start, skin, eye = now[-1]
    before = now[-2][1] if len(now) > 1 else skin
    new, old = SKIN[skin], SKIN[before]
    for j, row in enumerate(SHAPE):
        # a new colour runs down it from the head
        b, h = new if j <= (t - start) * 40 else old
        if t < .5 and j > (t - .2) * 60 or t >= 6.7 and j > (7 - t) * 60:
            continue
        put(a, dict(b=b, h=h, f=h, w="#faf3e0" if eye else b), [row], X, Y + j)
    if eye:
        a[Y + 2 + eye[1], X + 3 + eye[0]] = rgb("#2b2140")
    return a


if __name__ == "__main__":
    main("chameleon", frame, BASE, MID, 70, "mark-art", (2, 2, 32, 36), "shimmer", [.3, 1, 1.4, 2, 2.6, 3.7, 4.8, 5.9, 6.4, 6.8])
