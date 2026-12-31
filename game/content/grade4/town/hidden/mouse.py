"""The mouse who sleeps in the school bell of Blackboard Heights, hanging where its clapper should be, in a nightcap: it slides
out upside down, opens one eye, yawns, and goes back to bed."""
from sprites import main, np, patch, put

BASE, MID = patch("mark-board", 14, 52, 24, 28)
C = dict(g="#a48fc0", G="#7b6aa0", w="#faf3e0", k="#2b2140", e="#ee9aa6", b="#5c86c4", B="#3d6db5", r="#c34a48")
MOUTH, X = 12, 9  # the row of the patch where the bell ends, and the mouse's left side
yy, xx = np.mgrid[:28, :24]


def frame(t):
    a = BASE.copy()
    if t < 0:
        return a
    rise = lambda u: u * u * (3 - 2 * u)
    out = round(13 * rise(min(1, max(0, (t - .3) / .9)))) if t < 4.6 else round(13 * (1 - rise(min(1, (t - 4.6) / .8))))
    if not out:
        return a
    eyes, mouth = "gGgggGg", "..gegG."
    if 1.7 < t < 3 or 4 < t < 4.3:
        eyes = "gGgggkg"
    if 3 <= t < 4:
        mouth = "..krkG."
    sway = 0 if t < 1.2 or t > 4.6 else [0, 1, 1, 0, 0, -1, -1, 0][int((t - 1.2) * 5) % 8]
    rows = ["..ggG..", "..ggG..", "..ggG..", mouth, ".ggggG.", eyes, "gggggGG", "eg...Ge", "eewwwee", "..bbB..", "..bbB..", "...bB..", "....w.."]
    rows[7] = "eggggGe"
    if out > 8 and int(t * 1.6) % 2:
        rows[-2:] = ["..bB...", ".w....."]
    put(a, C, rows, X + sway, MOUTH + out - len(rows), yy >= MOUTH)
    return a


if __name__ == "__main__":
    main("mouse", frame, BASE, MID, 56, "mark-board", (5, 0, 16, 16), "squeak", [.5, .8, 1.3, 2, 2.6, 3.4, 4.1, 5])
