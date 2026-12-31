"""What lives in the Supply Shelves' pigeonholes: pigeons, one with a letter carrier's cap. They look out here and there, never
where the last one was, and at last all at once."""
from sprites import main, patch, put, rgb

BASE, MID = patch("mark-supplies", 0, 50, 34, 24)
C = dict(g="#9aa0c0", G="#7178a4", t="#3a9c97", v="#7b5bb0", w="#faf3e0", k="#2b2140", o="#ea8a3c", y="#fbca67", b="#3d6db5", B="#2f4f98")
COLS, ROWS = (4, 13, 23), (2, 10, 18)
#           from, to, column, row, cap
PLAY = [(.2, 1.9, 1, 0, True), (2.1, 3.2, 2, 2, False), (3.4, 4.4, 0, 1, False), (4.7, 6.4, 0, 0, False), (4.8, 6.4, 1, 1, True), (4.9, 6.4, 2, 0, False), (5, 6.4, 2, 1, False)]


def pigeon(a, x, y, up, turn, blink, cap):
    hole = BASE[y:y + 6, x:x + 7].copy()
    a[y:y + 6, x:x + 7] = rgb("#30151b")
    head = [".bbbb..", "BBBBBb."] if cap else ["..ggg..", ".gggGg."]
    eye = "g" if blink else "k"
    rows = [*head, f".g{eye}gGoo", ".gggGg.", ".ttvvt.", ".ttttv."]
    if turn < 0:
        rows = [r[::-1] for r in rows]
    if turn == 0:
        rows = [".bbbbb.", "BBByBBB"] if cap else ["..ggg..", ".ggggg."]
        rows += [f".{eye}ggg{eye}.", "..goG..", ".tvtvt.", ".ttttt."]
    import numpy as np
    clip = np.zeros(a.shape[:2], bool)
    clip[y:y + 6, x:x + 7] = True
    put(a, C, rows, x, y + 6 - up, clip)
    return hole


def frame(t):
    a = BASE.copy()
    for s, e, c, r, cap in PLAY:
        if s <= t < e:
            up = min(6, 1 + int((t - s) * 20), 1 + int((e - t) * 20))
            u = t - s
            if s > 4.5:  # all together: they look at one another, then at you
                turn = (1 if c == 0 else -1 if c == 2 else (1 if u < .5 else -1)) if u < .9 else 0
            else:
                turn = 1 if u < .5 else -1 if u < 1 else 0
            pigeon(a, COLS[c], ROWS[r], up, turn, 1.25 < u < 1.4, cap)
    return a


if __name__ == "__main__":
    main("pigeons", frame, BASE, MID, 65, "mark-supplies", (2, 0, 30, 24), "coo", [.25, .5, .9, 1.4, 2.5, 3.7, 5.3, 6.1])
