"""The jack who lives in the top block of Blocktown's three: the lid flies up, out it bobs on its spring, bows, and is folded
away again."""
from sprites import main, np, patch, put, rgb

W, H = 26, 44
BASE, MID = patch("mark-blocks", -2, 4, W, H)
C = dict(c="#ee9aa6", w="#faf3e0", W="#e4bd83", k="#2b2140", r="#e16052", R="#9e3443", y="#fbca67", Y="#c39d63", t="#3a9c97", T="#2b6f7b", m="#9aa0c0", M="#5f6590", b="#5c86c4", B="#3d6db5", n="#2f4f98", d="#1c1a38")
yy, xx = np.mgrid[:H, :W]
L, R, BACK, FRONT = 4, 19, 30, 39  # the lid's place on the block's top
HEAD = ["y..rt..y", ".rrrttT.", ".rrrttT.", ".wwwwwW.", ".wkwwkW.", ".wwrrwW.", ".cwwwwc.", "..wkkW..", "ytrytryt"]
BLINK = {4: ".wwwwwW."}


def frame(t):
    a = BASE.copy()
    if t < 0:
        return a
    if t < .5:  # something inside pushes at the lid
        if int(t * 10) in (1, 3):
            a[BACK - 1, L:R] = rgb(C["b"])
        return a
    if t >= 5.2:
        return a
    lid = 1 if t < .6 or t >= 5.1 else 2 if t < .7 or t >= 5 else 3
    tall = [0, 3, 7, 10][lid]
    a[BACK:FRONT, L:R] = rgb(C["d"])
    a[BACK - tall:BACK, L:R] = rgb(C["B"])
    a[BACK - tall, L:R] = rgb(C["b"])
    a[BACK - tall:BACK, [L, R - 1]] = rgb(C["n"])
    if lid == 1:
        a[BACK:FRONT - 3, L:R] = rgb(C["b"])
    u = t - .7
    if u < 0:
        return a
    if u < 3.6:
        up = [6, 14, 19, 21, 20, 17, 15, 16, 18, 19, 18, 17][min(11, int(u * 10))]
        sway = [0, 1, 1, 0, -1, -1][int(u * 4) % 6] if u > 1 else 0
        if 2.1 < u < 2.9:  # the bow
            up -= [2, 4, 5, 5, 5, 5, 4, 2][int((u - 2.1) * 10)]
    else:
        up, sway = max(-9, round(17 - (u - 3.6) * 34)), 0
    x, y = 7 + sway, FRONT - 2 - up
    clip = yy < FRONT - 1
    for k, j in enumerate(range(y + 8, FRONT - 1)):  # the spring
        s = round(sway * (FRONT - 1 - j) / max(1, up))
        put(a, C, ["mm...." if k % 4 == 0 else ".mmm.." if k % 4 == 1 else "...mmm" if k % 4 == 2 else ".MM..."], 9 + s, j, clip)
    head = list(HEAD)
    if 2.2 < u < 2.8 or 1.5 < u < 1.6:
        head[4] = BLINK[4]
    put(a, C, head, x, y, clip)
    return a


if __name__ == "__main__":
    main("jack", frame, BASE, MID, 52, "mark-blocks", (3, 29, 18, 42 - 29), "spring", [.1, .55, .65, .8, 1.0, 1.9, 3.1, 4.6])
