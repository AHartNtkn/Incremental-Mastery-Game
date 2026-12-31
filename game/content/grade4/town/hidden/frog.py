"""The weather frog in the Science Table's rain jar: it climbs up, looks at the sky and puts up its umbrella. Only then does
the cloud come, with rain for it alone."""
from sprites import main, np, patch, put

W, H = 32, 40
BASE, MID = patch("mark-science", 12, 42, W, H)
C = dict(g="#72a759", l="#98ca6c", G="#437454", w="#faf3e0", k="#2b2140", r="#e16052", R="#9e3443", y="#fbca67", c="#c8c0dc", d="#8f7db0", b="#5c86c4", B="#2f4f98", m="#6f0f32")
yy, xx = np.mgrid[:H, :W]
X, RIM = 11, 25  # the jar's left side, and the row of its rim nearest us


def frame(t):
    a = BASE.copy()
    if t < .1 or t > 7.2:
        return a
    ease = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))
    up = round(16 * ease((t - .1) / 1.1)) if t < 6.2 else round(16 * (1 - ease((t - 6.2) / .9)))
    y = 34 - up
    sky = 1.4 < t < 2
    shut = 4.6 < t < 5.6
    eye = ("wk.wk" if not shut else "gg.gg", "ww.ww" if not shut else "kk.kk") if not sky else ("kk.kk", "ww.ww")
    if not sky and not shut:
        eye = ("wk.kw", "wk.kw")
    rows = [f"g{eye[0]}G", f"g{eye[1]}G".replace(".", "g"), "lllgggG", "gmmmmmG" if shut else "ggmmmgG", ".llllg.", ".llllg.", "GG...GG"]
    put(a, C, rows, X, y, yy < RIM + 9)
    # behind the glass it is dimmer
    if up < 16:
        glass = (yy >= RIM) & (a != BASE).any(2)
        a[glass] = (a[glass] * .65 + np.array([150, 190, 225]) * .35).astype("uint8")
    if 2 <= t < 6.2:  # the umbrella, first shut and then open
        ux = X + 7
        for j in range(y - 2, y + 5):
            put(a, C, ["k"], ux, j)
        if t < 2.2 or t >= 6:
            put(a, C, ["y", "y", "y", "b"], ux, y - 5)
        else:
            put(a, C, [".....bbb.....", "...yybbbyy...", "..yyybbbyyy..", ".yyyybbbyyyy.", ".y.yy.b.yy.y."], ux - 7, y - 6)
    if 2.8 <= t < 5.9:  # its own small cloud
        cx = round(24 - 20 * ease((t - 2.8) / .9)) if t < 5 else round(4 + 28 * ease((t - 5) / .9))
        put(a, C, ["....ccc.....", "..cccccccc..", ".ccccccccccd", "cccccccccccd", ".dddddddddd."], cx + 3, 1)
        if 3.7 < t < 5:
            for n, dx in enumerate((3, 6, 9, 11)):
                j = 6 + int(t * 14 + n * 2) % 5
                if j < y - 6:
                    put(a, C, ["b"], cx + dx + 1, j)
    return a


if __name__ == "__main__":
    main("frog", frame, BASE, MID, 72, "mark-science", (8, 18, 14, 22), "ribbit", [.4, .8, 1.3, 1.7, 2.1, 2.5, 3.3, 4.2, 4.9, 5.4, 6.1, 6.7])
