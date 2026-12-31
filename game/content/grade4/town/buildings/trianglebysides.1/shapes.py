"""What the tent palace and its upgrades share. A step that paints something repaints the first day's own solid (`repaint`),
so it covers exactly what is seen of it and the steps fit together like a jigsaw."""
import math

S = 0.7071   # a unit of height takes this much of the picture: triangles are worked out as seen, then stood up


LEAN = .35   # a tent's front leans back as cloth does, and so catches the light


def up(h):
    """The height that looks h tall on a leaning front."""
    return h / (S * (1 + LEAN))


def prism(k, mat, pts, z0, y, d, **kw):
    """Corners (x, h) as seen, anticlockwise, h above z0."""
    P = [(x, z0 + up(h)) for x, h in pts]
    planes = []
    for (ax, az), (bx, bz) in zip(P, P[1:] + P[:1]):
        nx, nz = bz - az, ax - bx
        L = math.hypot(nx, nz)
        planes.append(((nx / L, 0, nz / L), (nx * ax + nz * az) / L))
    n = math.hypot(1, LEAN)
    planes += [((0, -1 / n, LEAN / n), (LEAN * z0 - y) / n), ((0, 1 / n, -LEAN / n), (y + d - LEAN * z0) / n)]
    top = max(p[1] for p in P)
    k.poly(mat, planes, (min(p[0] for p in P), y, min(p[1] for p in P)), (max(p[0] for p in P), y + d + LEAN * (top - z0), top), **kw)


def inset(pts, t):
    lines = []
    for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
        L = math.hypot(bx - ax, by - ay)
        nx, ny = -(by - ay) / L, (bx - ax) / L
        lines.append((nx, ny, nx * ax + ny * ay + t))
    out = []
    for i in range(3):
        a, b, c = lines[i - 1]
        d, e, f = lines[i]
        det = a * e - b * d
        out.append(((c * e - b * f) / det, (a * f - c * d) / det))
    return out


def tent(k, name, pts, z0, y, d, tapes, t=.42, open_=.46):
    """name: left, middle or right, by which later steps paint it and light its flap."""
    """pts: left foot, right foot, peak. tapes: colours of bottom, right and left side."""
    prism(k, "white", pts, z0, y, d, part="paper-" + name)
    I = inset(pts, t)
    for i, c in enumerate(tapes):
        j = (i + 1) % 3
        prism(k, c, [pts[i], pts[j], I[j], I[i]], z0, y - .14, .14, no_shadow=True)
    # the open flap: a small triangle like its tent, standing on the bottom tape
    (ax, ah), (bx, bh), (cx, ch) = I
    s = open_
    mx = (ax + bx + cx) / 3
    fx = lambda x, h: (mx + (x - mx) * s, ah + (h - ah) * s)
    prism(k, "darkwood", [fx(ax, ah), fx(bx, bh), fx(cx, ch)], z0, y - .1, .1, no_shadow=True, part="flap")


def repaint(k, part, mat, **kw):
    """Gives the first day's solids of this part a new material; what is seen of them belongs to the step being drawn."""
    for s in k.solids:
        if s.get("part") == part:
            s.update(mat=mat, tag=k.tag, **kw)


# Where the three flagpoles stand: (x, y, z of the foot, height).
POLES = {
    "left": (-3.65, .5 + LEAN * up(3.7) + .9, 2.3 + up(3.7) - .15, 1.7),
    "middle": (0, -.1 + LEAN * up(4.7 * math.sqrt(3) / 2) + 1.0, 3.1 + up(4.7 * math.sqrt(3) / 2) - .15, 1.8),
    "right": (4.05, .5 + LEAN * up(3.2) + .9, 2.3 + up(3.2) - .2, 2.1),
}
# The windows: (x, the wall's front, foot, width, height).
WINDOWS = [(-3.55, .5, .7, 1.1, .95), (3.55, .5, .7, 1.1, .95), (-1.5, 0, .65, .7, 1.0), (1.5, 0, .65, .7, 1.0)]
