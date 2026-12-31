"""The town's look, the same for everything in it: camera, light, shading, outlines, palette and materials (LOOK.md).

paint() turns solids (scene.py) into a picture in this look. Nothing that draws a building chooses any of it.
"""
import math

import numpy as np

from scene import FAR, View, bitmap, reaches, trace

PER = 10                                    # pixels of art to a unit
PITCH = math.radians(45)                    # the camera looks straight north, down at this angle
UP, AWAY = math.cos(PITCH), math.sin(PITCH)  # pixels a unit of height and a unit of ground take up the picture, over PER
SUN = (-0.62, -0.5, 0.85)                   # toward the light: over our left shoulder
AMBIENT, DIRECT = 0.62, 0.72
SHADE, GLOW = "#5a4a9c", "#ffd98a"          # shadows lean to purple, lit tops to honey
# The five steps of light: from this much light on, how much lighter the colour is, and how far it leans to SHADE (-) or GLOW (+).
STEPS = [(0, -0.2, -0.32), (0.36, -0.125, -0.22), (0.62, -0.04, -0.08), (0.92, 0.02, 0.04), (1.12, 0.06, 0.1)]
TOP_EDGE = 0.05                             # the front edge of a flat top catches the light
OUTLINE, OUTLINE_DEPTH = 0.62, 0.55         # an edge standing this far in front of what is behind it is darkened by this
SHADOW, SHADOW_ALPHA, CONTACT_ALPHA = "#3a2a6e", 0.36, 0.16   # what falls on the ground outside a drawing

PALETTE = """0d021e 0e4560 10142b 130063 132635 171976 1e3841 1e3986 230820 233461 2a566a 2d514a 2d717f 2f4f98 30151b 368e90 3a2532 3d6db5
3e609d 436156 437454 461c7a 4c3d48 4d2b73 4e0632 4e2c2f 54924f 54a89f 5596c4 568559 5b86c2 5e3b32 5e448b 629265 6f0f32 724f40 72a759 745f99
7bb4e0 7c2938 83364f 88ba5d 8b5846 8b7cac 8d7165 926e83 98ca6c 9e3443 a48976 a57c5f a5da74 ac98c4 b09078 b0d3db b47a8f b4abc2 c34a48 c39d63
c8c1c8 d57c47 d7ae76 d89898 e16052 e3b347 e4bd83 e6e3e3 e9dabc eeada4 f4964c f9cc69 faf3e0 ffeea2""".split()

# Each material's colour and surface pattern.
MATERIALS = {
    # the ground
    "felt": ("#5f86c4", "felt"), "mat": ("#b7a3cf", "felt"), "grass": ("#7fb356", "grass"), "slate": ("#3c5a55", "slate"),
    "gingham": ("#d9655c", "gingham"), "sheet": ("#efe6d6", "sheet"), "graph": ("#eef2f4", "graph"), "cork": ("#d8b27c", "cork"), "spokes": ("#d9cab2", "spokes"),
    "water": ("#3f8fc4", "water"), "meadow": ("#88ba5d", "grass"), "crop": ("#72a759", "crop"), "furrows": ("#b09078", "furrows"), "wheat": ("#e3b347", "wheat"), "sand": ("#e9dabc", "sand"), "shavings": ("#e4c79a", "shavings"),
    "notepaper": ("#f6e3a0", "notepaper"), "lane": ("#e4bd83", "felt"),
    # wood, paper, card
    "wood": ("#a9713f", "plank1"), "darkwood": ("#7c4d2e", "plank1"), "lightwood": ("#d8ab6e", "plank1"), "ruler": ("#f0c95c", "ruler"),
    "cream": ("#f4e8cc", ""), "white": ("#f6f3ea", ""), "card": ("#cf9d62", "card"), "tape": ("#ecd9ab", ""), "lined": ("#f6f3ea", "lined"),
    # painted wooden blocks, with their joins showing, and plain paint
    "redblock": ("#d9483f", "block"), "yellowblock": ("#f2bd3a", "block"), "blueblock": ("#3f78c9", "block"), "greenblock": ("#4aa35c", "block"),
    "red": ("#d9483f", ""), "yellow": ("#f2bd3a", ""), "blue": ("#3f78c9", ""), "green": ("#4aa35c", ""), "pink": ("#ee9aa6", ""),
    "purple": ("#8662b3", ""), "teal": ("#3a9c97", ""), "orange": ("#ea8a3c", ""), "black": ("#38343f", ""), "navy": ("#2f4f98", ""),
    # leaves, earth, glass, metal
    "leaf": ("#5a9c48", "leaf"), "lightleaf": ("#7dbb55", "leaf"), "pine": ("#3f7f56", "leaf"), "terracotta": ("#c8683f", ""), "soil": ("#6a4632", ""),
    "greenhouse": ("#bfe6dc", "greenhouse"), "glass": ("#bfe6dc", "shine"), "metal": ("#9aa7b5", ""), "brass": ("#e0ab3e", ""),
    # the schoolroom
    "chalk": ("#f3f0ea", ""), "pinkchalk": ("#f3bccb", ""), "bluechalk": ("#b5d6ee", ""), "board": ("#2f4a45", "slate"), "eraser": ("#4c4a5c", "ribs"),
    "globe": ("#4b96cf", "globe"), "felttip": ("#3a9c97", "ribs"),
    # food
    "bread": ("#e5b36e", ""), "crust": ("#b97a3e", ""), "cheese": ("#f6c945", ""), "lettuce": ("#7cbf4e", "leaf"), "ham": ("#e88b8b", ""),
    "filling": ("#b8324a", "lattice"), "apple": ("#d63c3c", ""), "chocolate": ("#6b4330", "chocolate"), "cocoa": ("#8b5846", ""),
    # what every building has
    "door": ("#6b4330", "door"), "window": ("#7fc0dc", "window"), "lamp": ("#ffe28a", ""),
}

_M1 = np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]])
_M2 = np.array([[.2104542553, .793617785, -.0040720468], [1.9779984951, -2.428592205, .4505937099], [.0259040371, .7827717662, -.808675766]])


def lab(rgb):
    """sRGB (0..1) as OKLab, where equal steps look equal."""
    c = np.asarray(rgb, float)
    linear = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    return np.cbrt(np.maximum(linear @ _M1.T, 0)) @ _M2.T


def hexed(s):
    s = s.lstrip("#")
    return np.array([int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)])


def colour(s):
    return lab(hexed(s))


def _scatter(a, b=0.0):
    """0..1, the same for the same place, with no pattern to it."""
    return np.modf(np.abs(np.sin(a * 12.9898 + b * 78.233) * 43758.5453))[0]


def pattern(kind, u, v, face, X, Y, size):
    """A surface's own drawing at points u across and v up (or back) on it: how much lighter it is at each, and
    [(where, colour)] painted over it. X and Y are the points on the ground plan; face is 0 top, 1 front, 2 side."""
    px = 1 / PER
    light, over = np.zeros_like(u), []
    line = lambda q, every: q % every < (px if q is u else px * 1.45)   # the other ways are seen aslant, so their lines need more of it
    grain = lambda a, b: _scatter(np.floor(a / px), np.floor(b / px))
    if kind.startswith("plank"):
        wide = float(kind[5:])
        row = np.floor(v / wide)
        light[line(v, wide)] -= .085
        light += (_scatter(row) - .5) * .035
        light[line(u + row * 5.3, wide * 7)] -= .06
        light[_scatter(np.floor(u / (px * 7)), np.floor(v / px)) > .955] -= .045
    elif kind == "block":
        light[line(u, .875) | line(v, .875)] -= .075
        light[((u - px) % .875 < px) & ~line(v, .875)] += .03
        light[((v + px) % .875 < px) & ~line(u, .875)] += .045
    elif kind == "felt":
        light[grain(X, Y) > .93] -= .03
        edge = np.minimum(np.minimum(u, size[0] - u), np.minimum(v, size[1] - v))
        over.append(((np.abs(edge - .45) < px / 2 + .02) & ((u + v) % .8 < .45), "#f4e8cc"))
    elif kind == "grass":
        g = grain(X, Y)
        light[g > .94] += .05
        light[g < .06] -= .055
        light[np.sin(X * .7 + np.sin(Y * .9) * 2) * np.sin(Y * .8 + 1) > .55] += .022
    elif kind == "slate":
        light[np.sin(X * .8 + np.sin(Y * .5) * 3) * np.sin(Y * 1.1) > .6] += .03
        light[grain(X, Y) > .975] += .09
    elif kind == "gingham":
        a, b = np.floor(u / .8) % 2 == 0, np.floor(v / .8) % 2 == 0
        over += [(a & b, "#f7efe4"), (a ^ b, "#e8a69c")]
    elif kind == "sheet":   # white paper with a few dabs of paint
        light[grain(X, Y) > .97] -= .03
        cell = 6.5
        for i in (0, 1):
            cx, cy = np.floor(X / cell + i * .5), np.floor(Y / cell + i * .5)
            pick = _scatter(cx + 31 * i, cy)
            mx, my = (cx - i * .5 + .3 + .4 * _scatter(cx, cy + 9)) * cell, (cy - i * .5 + .3 + .4 * _scatter(cx + 5, cy)) * cell
            r = (.45 + .75 * _scatter(cy, cx)) * (1 + .18 * np.sin(5 * np.arctan2(Y - my, X - mx) + cx))
            dab = ((X - mx) ** 2 + ((Y - my) * 1.1) ** 2 < r ** 2) & (pick < .42)
            for k, c in enumerate(("#ee9aa6", "#f2bd3a", "#7fb8d8", "#8cc08a")):
                over.append((dab & (np.floor(pick / .105) == k), c))
    elif kind == "crop":     # rows of something green
        light[(v + .12 * np.sin(u * 5)) % .8 < .34] -= .06
        light[grain(X, Y) > .9] += .05
    elif kind == "furrows":  # ploughed earth
        light[v % .7 < .25] -= .06
        light[grain(X, Y) > .95] += .04
    elif kind == "wheat":
        light[(u + .2 * np.sin(v * 3)) % .6 < .2] -= .045
        light[grain(X, Y) > .88] += .05
    elif kind == "sand":
        light[grain(X, Y) > .95] -= .04
        light[grain(X, Y) < .03] += .03
    elif kind == "graph":
        over.append((line(u, .6) | line(v, .85), "#a9c6dd"))
    elif kind == "lined":
        over.append((line(v, .5), "#a9c6dd"))
    elif kind == "notepaper":
        over += [(line(Y, 1.7), "#b0d3db"), (np.abs(u - 1.1) < px / 2, "#e88b8b")]
    elif kind == "spokes":
        light[(np.arctan2(Y - size[4], X - size[3]) * 18 / math.pi) % 1 < .12] -= .085
    elif kind == "cork":
        tall, wide = 1.3, 1.95
        row = np.floor(Y / tall)
        along = X + (row % 2) * wide / 2
        light[(Y % tall < px * 1.45) | line(along, wide)] -= .045
        light += (_scatter(row, np.floor(along / wide)) - .5) * .05
    elif kind == "shavings":
        light[grain(X, Y) > .95] -= .05
        curl = np.sin(X * 2.1 + np.sin(Y * 1.7) * 2.2) * np.sin(Y * 2.6 + X * .6)
        over += [(np.abs(curl - .62) < .05, "#f4964c"), (np.abs(curl + .7) < .04, "#c39d63")]
    elif kind == "water":
        row = np.floor(Y / (px * 2))
        ripple = _scatter(np.floor((X + 7 * _scatter(row)) / (px * 6)), row) + .12 * np.sin(X * .23 + Y * .31)
        light[ripple > .93] += .11
        light[ripple < .05] -= .05
    elif kind == "ruler":
        over.append((line(u, .5) & (v < np.where(u % 2.5 < px, .95, .5)), "#6b4330"))
    elif kind == "leaf":
        clumps = np.sin(u * 8.5 + np.sin(v * 5) * 1.4) * np.sin(v * 9 + u * 3)
        light[clumps > .5] += .04
        light[clumps < -.55] -= .045
    elif kind == "greenhouse":
        green = np.sin(u * 2.6 + np.sin(v * 3) * 1.5) * np.sin(v * 2.8 + u)
        over += [((green > .15) & (v < size[2] * .8) if face == 1 else green > .55, "#86bf83"), (line(u, 1.5) | line(v, 1.2), "#f6f3ea")]
        light[(u - v) % 3.1 < .3] += .05
    elif kind == "shine":
        light[(u - v) % 2.3 < .3] += .07
    elif kind == "ribs":
        light[line(u, .55)] -= .07
    elif kind == "card":
        light[line(v, .45)] -= .022
    elif kind == "chocolate":
        light[line(u, 1.1) | line(v, 1.1)] -= .07
        light[(u % 1.1 < 2 * px) & ~line(u, 1.1)] += .05
    elif kind == "lattice":
        over.append(((u % 1.05 < .5) | (v % 1.05 < .5), "#e9bb74"))
    elif kind == "globe":
        over.append((np.sin(u * 2.6 + 1.4) * np.sin(v * 2.2 + .7) + .45 * np.sin(u * 4.9 + v * 2.3) > .32, "#79b65a"))
    elif kind == "door" and face == 1:
        light[line(u, .4)] -= .07
        over.append(((np.abs(u - size[0] * .8) < px * .6) & (np.abs(v - size[2] * .45) < px * .6), "#f2bd3a"))
    elif kind == "window" and face == 1:
        over += [(np.abs(u - size[0] / 2) < px / 2, "#f4e8cc"), (np.abs(v - size[2] * .52) < px / 2, "#f4e8cc")]
        light[(u + v * .8) % 1.9 < .3] += .09
    return light, over


def _written(p, u, v, size):
    """Where the solid's text is written on its front, in whole pixels, as large as fits (or `letter` pixels to a dot)."""
    bits = bitmap(p["text"])
    rows, cols = bits.shape
    dot = p.get("letter") or max(1, round(min(size[0] * .82 / cols, size[2] * .62 * UP / rows) * PER))
    lit = np.argwhere(bits)   # what is written must not run over the edge
    tall, wide = (2 * np.abs(lit + .5 - (rows / 2, cols / 2)).max(0) + 1) * dot
    if wide > size[0] * PER + .5 or tall > size[2] * UP * PER + .5:
        raise SystemExit(f"\"{p['text']}\" at letter={dot} needs a front {wide / PER:.1f} wide and {tall / UP / PER:.1f} tall; it has {size[0]:.1f} by {size[2]:.1f}")
    a = np.floor((u * PER - (size[0] * PER - dot * cols) / 2) / dot + 1e-6).astype(int)
    b = rows - 1 - np.floor((v * UP * PER - (size[2] * UP * PER - dot * rows) / 2) / dot + 1e-6).astype(int)
    on = np.zeros(len(u), bool)
    ok = (a >= 0) & (a < cols) & (b >= 0) & (b < rows)
    on[ok] = bits[b[ok], a[ok]] > 0
    return on


def _land(land, q):
    """The colours at points q of a solid whose top is a map: `land` gives which style each point has and how much lighter it is, and lists the styles as (material, colour or None)."""
    (which, lighter), styles = land[0](q), land[1]
    c, l = np.zeros((len(q), 3)), np.zeros(len(q))
    for i in np.unique(which):
        k, (mat, own) = which == i, styles[i]
        X, Y = q[k, 0], q[k, 1]
        part = np.tile(colour(own or MATERIALS[mat][0]), (len(X), 1))
        if MATERIALS[mat][1]:
            l[k], over = pattern(MATERIALS[mat][1], X, Y, 0, X, Y, (FAR, FAR, 1, 0, 0))
            for where, h in over:
                part[where] = colour(h)
        c[k] = part
    return c, l + lighter


# Light from all round the sky: ten directions, over even heights.
_SKY = [(math.cos(i * 2.39996) * math.sqrt(1 - e * e), math.sin(i * 2.39996) * math.sqrt(1 - e * e), e) for i in range(10) for e in (.35 + .6 * (i + .5) / 10,)]
_PALETTE = lab(np.array([hexed(h) for h in PALETTE]))
_PALETTE_BYTES = np.array([(hexed(h) * 255).round() for h in PALETTE]).astype("uint8")


class Picture:
    """What paint() made. rgb: the colours. tag: what each pixel belongs to ("" for open air). shadow, contact: where
    the drawing keeps the sun, or some of the sky, off each pixel."""

    def __init__(self, rgb, tag, shadow, contact):
        self.rgb, self.tag, self.shadow, self.contact = rgb, tag, shadow, contact


def paint(solids, width, height, left, base):
    """The solids as `width` by `height` pixels, the ground's point (0, 0) being `left` pixels in and `base` down. Solids of
    the material "air" are never seen but show where shadows fall; those with cast_only are only their shadow in the sun,
    and those with no_shadow cast none."""
    view = View((1, 0, 0), (0, AWAY, UP), (0, UP, -AWAY), -left / PER, base / PER, width, height, PER)
    seen = [p for p in solids if not p.get("cast_only")]
    Z, I, N, windows = trace(seen, view)
    x, y = view.x0 + (np.arange(width) + .5) / PER, view.y0 - (np.arange(height) + .5) / PER
    P = x[None, :, None] * view.r + y[:, None, None] * view.u + np.where(Z < FAR, Z, 0)[..., None] * view.v
    casts = [p for p in solids if p["mat"] != "air" and not p.get("no_shadow")]
    sun = np.array(SUN) / np.linalg.norm(SUN)
    from_sun = View.from_light(sun, casts, 12)
    sunlit = reaches(P, N, from_sun, trace(casts, from_sun, False)[0], .12)
    outside = lambda v: (lambda a, b: (a < 0) | (b < 0) | (a >= v.width) | (b >= v.height))(*v.pixel_of(P))
    sunlit |= outside(from_sun)
    direct = np.maximum(N @ sun, 0) * sunlit
    solid = [p for p in casts if not p.get("cast_only")]
    sky, whole = np.zeros((height, width)), 0
    for d in _SKY:
        v = View.from_light(d, solid, 4)
        sky += np.maximum(N @ np.array(d), 0) * (reaches(P, N, v, trace(solid, v, False)[0], .2) | outside(v))
        whole += d[2]
    sky = (sky / whole).clip(0, 1.15)

    C, tint = np.zeros((height, width, 3)), np.zeros((height, width))
    for i, window in windows.items():
        p, here = seen[i], I[window] == i
        if not here.any() or p["mat"] == "air":
            continue
        base_hex, kind = MATERIALS[p["mat"]]
        q, n = P[window][here], np.abs(N[window][here])
        at = q - p["lo"]
        lo, hi = p["lo"], p["hi"]
        size = (*(hi - lo), (lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2)
        c, l = np.tile(colour(p.get("colour", base_hex)), (len(q), 1)), np.zeros(len(q))
        facing = np.where(n[:, 2] > .6, 0, np.where(n[:, 1] >= n[:, 0], 1, 2))
        for face, (a, b) in enumerate(((0, 1), (0, 2), (1, 2))):
            k = facing == face
            if not k.any():
                continue
            u, v, part = at[k, a], at[k, b], c[k]
            if kind:
                l[k], over = pattern(kind, u, v, face, q[k, 0], q[k, 1], size)
                for where, h in over:
                    part[where] = colour(h)
            if p.get("text") and face == 1:
                part[_written(p, u, v, size)] = colour(MATERIALS[p.get("ink", "black")][0])
            c[k] = part
        if "land" in p:
            c, l = _land(p["land"], q)
        C[window][here], tint[window][here] = c, l

    level = np.digitize(AMBIENT * (sky * .75 + .25) + DIRECT * direct, [s[0] for s in STEPS[1:]])
    lighter, lean = np.array([s[1] for s in STEPS])[level], np.array([s[2] for s in STEPS])[level]
    C[..., 0] += lighter + tint
    for sign, toward in ((-1, SHADE), (1, GLOW)):
        w = np.maximum(sign * lean, 0)[..., None]
        C[..., 1:] = C[..., 1:] * (1 - w) + colour(toward)[1:] * w
    beside = lambda A, dy, dx: np.roll(A, (dy, dx), (0, 1))
    below, dbelow = beside(N, -1, 0), beside(Z, -1, 0)
    C[(N[..., 2] > .7) & (below[..., 2] < .3) & (np.abs(dbelow - Z) < .5), 0] += TOP_EDGE
    edge = np.zeros((height, width), bool)
    for step in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        edge |= beside(Z, *step) - Z > OUTLINE_DEPTH
    edge[[0, -1]] = edge[:, [0, -1]] = False
    C[edge, 0] *= OUTLINE
    C[edge, 1:] = C[edge, 1:] * .8 + colour(SHADE)[1:] * .4

    flat = C.reshape(-1, 3)
    nearest = np.concatenate([(((a[:, None] - _PALETTE) ** 2) * (1, 1.6, 1.6)).sum(2).argmin(1) for a in np.array_split(flat, max(1, len(flat) // 200000))])
    tags = np.array([p["tag"] if p["mat"] != "air" else "" for p in seen] + [""], dtype=object)
    return Picture(_PALETTE_BYTES[nearest].reshape(height, width, 3), tags[I], ~sunlit, sky < .58)


def save_flat(picture, path):
    """A picture with nothing see-through, as a PNG of exactly the palette's colours."""
    from PIL import Image
    colours, index = np.unique(picture.rgb.reshape(-1, 3), axis=0, return_inverse=True)
    image = Image.fromarray(index.reshape(picture.rgb.shape[:2]).astype("uint8"), "P")
    image.putpalette(colours.tobytes())
    image.save(path, optimize=True)
