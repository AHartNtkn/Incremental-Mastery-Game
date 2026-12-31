"""Solid shapes and the pixels they make: what the town's art is drawn with (look.py paints them, kit.py builds from them).

A drawing is a list of solids in a space where x runs right, y away from us and z up, one unit being ten pixels of art.
Each pixel is one ray, so an edge is a clean step of whole pixels and nothing is ever smoothed or resized.
"""
import math

import numpy as np

FAR = 1e9

# A five-row alphabet for signs, blackboards and labels.
GLYPHS = {c: rows.split() for c, rows in {
    "0": "111 101 101 101 111", "1": "010 110 010 010 111", "2": "111 001 111 100 111", "3": "111 001 111 001 111", "4": "101 101 111 001 001",
    "5": "111 100 111 001 111", "6": "111 100 111 101 111", "7": "111 001 010 010 010", "8": "111 101 111 101 111", "9": "111 101 111 001 111",
    "x": "000 101 010 101 000", "?": "111 001 011 000 010", "=": "000 111 000 111 000", "+": "000 010 111 010 000", "-": "000 000 111 000 000",
    "/": "001 001 010 100 100", "÷": "010 000 111 000 010", "<": "001 010 100 010 001", ">": "100 010 001 010 100", ".": "0 0 0 0 1", " ": "000 000 000 000 000",
    "A": "010 101 111 101 101", "B": "110 101 110 101 110", "C": "011 100 100 100 011", "D": "110 101 101 101 110", "E": "111 100 110 100 111",
    "F": "111 100 110 100 100", "G": "011 100 101 101 011", "H": "101 101 111 101 101", "I": "111 010 010 010 111", "J": "001 001 001 101 010",
    "K": "101 101 110 101 101", "L": "100 100 100 100 111", "M": "10001 11011 10101 10001 10001", "N": "1001 1101 1011 1001 1001", "O": "010 101 101 101 010",
    "P": "110 101 110 100 100", "Q": "010 101 101 111 011", "R": "110 101 110 101 101", "S": "011 100 010 001 110", "T": "111 010 010 010 010",
    "U": "101 101 101 101 111", "V": "101 101 101 101 010", "W": "10001 10001 10101 11011 10001", "X": "101 101 010 101 101", "Y": "101 101 010 010 010", "Z": "111 001 010 100 111",
}.items()}


def bitmap(text):
    return np.array([[int(b) for i, c in enumerate(text) for b in ("0" if i else "") + GLYPHS[c][row]] for row in range(5)])


class Scene:
    """Solids, each with a material (look.py MATERIALS). `tag` says what the solids added next belong to, `at` moves the
    origin they are placed from, and `base` moves a whole drawing, origins and all. Any solid may be given no_shadow=True (lines
    drawn in the air, things that glow) or its own colour="#rrggbb", and a box may be given text, ink and letter."""

    def __init__(self):
        self.solids, self.base, self.o, self.tag = [], (0, 0, 0), (0, 0, 0), "building"

    def at(self, x, y, z=0):
        """Places what follows from (x, y, z)."""
        self.o = (self.base[0] + x, self.base[1] + y, self.base[2] + z)

    def _add(self, kind, mat, lo, hi, **kw):
        o = np.array(self.o, float)
        self.solids.append(dict(kind=kind, mat=mat, lo=np.array(lo, float) + o, hi=np.array(hi, float) + o, tag=self.tag, **kw))

    def poly(self, mat, planes, lo, hi, **kw):
        """The solid inside every plane (normal, distance), within the box from lo to hi."""
        self._add("poly", mat, lo, hi, planes=[(np.array(n, float), d + float(np.dot(n, self.o))) for n, d in planes], **kw)

    def box(self, mat, x, y, z, w, d, h, **kw):
        """x is its middle, y its front, z its foot. `text` in `ink` is written on the front."""
        self.poly(mat, [((-1, 0, 0), w / 2 - x), ((1, 0, 0), x + w / 2), ((0, -1, 0), -y), ((0, 1, 0), y + d), ((0, 0, -1), -z), ((0, 0, 1), z + h)],
                  (x - w / 2, y, z), (x + w / 2, y + d, z + h), **kw)

    def turned(self, mat, x, y, z, w, d, h, angle, **kw):
        """A box about its middle (x, y), turned on the ground by `angle` radians."""
        c, s = math.cos(angle), math.sin(angle)
        rx, ry = abs(c) * w / 2 + abs(s) * d / 2, abs(s) * w / 2 + abs(c) * d / 2
        du, dv = c * x + s * y, c * y - s * x
        self.poly(mat, [((c, s, 0), du + w / 2), ((-c, -s, 0), w / 2 - du), ((-s, c, 0), dv + d / 2), ((s, -c, 0), d / 2 - dv), ((0, 0, -1), -z), ((0, 0, 1), z + h)],
                  (x - rx, y - ry, z), (x + rx, y + ry, z + h), **kw)

    def leaning(self, mat, x0, z0, x1, z1, y, thick, d, **kw):
        """A bar from (x0, z0) to (x1, z1), seen from the front: braces, booms, ladders' rails, ramps."""
        L = math.hypot(x1 - x0, z1 - z0)
        ux, uz = (x1 - x0) / L, (z1 - z0) / L
        n = (-uz, 0, ux)
        a, b = ux * x0 + uz * z0, n[0] * x0 + n[2] * z0
        t = thick / 2
        self.poly(mat, [((ux, 0, uz), a + L), ((-ux, 0, -uz), -a), (n, b + t), ((uz, 0, -ux), t - b), ((0, -1, 0), -y), ((0, 1, 0), y + d)],
                  (min(x0, x1) - t, y, min(z0, z1) - t), (max(x0, x1) + t, y + d, max(z0, z1) + t), **kw)

    def gable(self, mat, x, y, z, w, d, h, ridge="y", **kw):
        """A pitched roof. A ridge along y shows us its triangle, one along x its slope."""
        if ridge == "y":
            l = math.hypot(h, w / 2)
            nx, nz = h / l, w / 2 / l
            planes = [((nx, 0, nz), nx * (x + w / 2) + nz * z), ((-nx, 0, nz), -nx * (x - w / 2) + nz * z), ((0, -1, 0), -y), ((0, 1, 0), y + d)]
        else:
            l = math.hypot(h, d / 2)
            ny, nz = h / l, d / 2 / l
            planes = [((0, -ny, nz), -ny * y + nz * z), ((0, ny, nz), ny * (y + d) + nz * z), ((-1, 0, 0), w / 2 - x), ((1, 0, 0), x + w / 2)]
        self.poly(mat, planes + [((0, 0, -1), -z)], (x - w / 2, y, z), (x + w / 2, y + d, z + h), **kw)

    def pyramid(self, mat, x, y, z, w, d, h, **kw):
        a, b = math.hypot(h, w / 2), math.hypot(h, d / 2)
        self.poly(mat, [((h / a, 0, w / 2 / a), (h * (x + w / 2) + w / 2 * z) / a), ((-h / a, 0, w / 2 / a), (-h * (x - w / 2) + w / 2 * z) / a),
                        ((0, -h / b, d / 2 / b), (-h * y + d / 2 * z) / b), ((0, h / b, d / 2 / b), (h * (y + d) + d / 2 * z) / b), ((0, 0, -1), -z)],
                  (x - w / 2, y, z), (x + w / 2, y + d, z + h), **kw)

    def _cone(self, mat, base, lo, hi, r0, r1, length, axis, **kw):
        self._add("cone", mat, lo, hi, c=np.array(base, float) + np.array(self.o, float), r0=r0, r1=r1, length=length, axis=axis, **kw)

    def cone(self, mat, x, y, z, r0, r1, h, **kw):
        """Upright about (x, y): radius r0 at its foot, r1 at its top."""
        r = max(r0, r1)
        self._cone(mat, (x, y, z), (x - r, y - r, z), (x + r, y + r, z + h), r0, r1, h, 2, **kw)

    def cyl(self, mat, x, y, z, r, h, **kw):
        self.cone(mat, x, y, z, r, r, h, **kw)

    def rod(self, mat, x, y, z, r, length, **kw):
        """A cylinder lying left to right, its middle at (x, y, z)."""
        self._cone(mat, (x - length / 2, y, z), (x - length / 2, y - r, z - r), (x + length / 2, y + r, z + r), r, r, length, 0, **kw)

    def disc(self, mat, x, y, z, r, length, **kw):
        """A cylinder lying away from us, its round face at y toward us: wheels, clock faces, coins."""
        self._cone(mat, (x, y, z), (x - r, y, z - r), (x + r, y + length, z + r), r, r, length, 1, **kw)

    def ball(self, mat, x, y, z, r, tall=1, **kw):
        """About its middle; `tall` stretches it upward."""
        self._add("ball", mat, (x - r, y - r, z - r * tall), (x + r, y + r, z + r * tall), c=np.array([x, y, z], float) + np.array(self.o, float), r=r, tall=tall, **kw)


def meet(p, O, v):
    """How far along v each ray from O enters the solid p (FAR where it misses), and the surface's outward normal there."""
    shape = O.shape[:-1]
    if p["kind"] == "poly":
        t0, t1, face, ok = np.full(shape, -FAR), np.full(shape, FAR), np.zeros(shape, int), np.ones(shape, bool)
        for i, (n, d) in enumerate(p["planes"]):
            along, gap = n @ v, d - O @ n
            if abs(along) < 1e-9:
                ok &= gap >= 0
                continue
            t = gap / along
            if along < 0:
                later = t > t0
                t0, face = np.where(later, t, t0), np.where(later, i, face)
            else:
                t1 = np.minimum(t1, t)
        return np.where(ok & (t0 <= t1), t0, FAR), np.array([n for n, _ in p["planes"]])[face]
    if p["kind"] == "ball":
        squash = np.array([1, 1, 1 / p["tall"]])
        o, w = (O - p["c"]) * squash, v * squash
        a, b, c = w @ w, o @ w, (o * o).sum(-1) - p["r"] ** 2
        q = b * b - a * c
        t = np.where(q >= 0, (-b - np.sqrt(np.maximum(q, 0))) / a, FAR)
        n = (o + t[..., None] * w) * squash
        return t, n / (np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9)
    order = [(1, 2, 0), (0, 2, 1), (0, 1, 2)][p["axis"]]
    o, w = (O - p["c"])[..., order], v[list(order)]
    k, r0 = (p["r1"] - p["r0"]) / p["length"], p["r0"]
    a = w[0] ** 2 + w[1] ** 2 - (k * w[2]) ** 2
    r = r0 + k * o[..., 2]
    b = o[..., 0] * w[0] + o[..., 1] * w[1] - k * w[2] * r
    q = b * b - a * (o[..., 0] ** 2 + o[..., 1] ** 2 - r * r)
    root, best, n = np.sqrt(np.maximum(q, 0)), np.full(shape, FAR), np.zeros(shape + (3,))
    a = a if abs(a) > 1e-9 else 1e-9
    for side in (-1, 1):
        t = np.where(q >= 0, (side * root - b) / a, FAR)
        x, y, z = (o[..., i] + t * w[i] for i in range(3))
        rr = r0 + k * z
        out = np.stack([x, y, -k * rr], -1)
        hit = (q >= 0) & (z >= 0) & (z <= p["length"]) & (rr >= 0) & (out @ w < 0) & (t < best)
        best, n = np.where(hit, t, best), np.where(hit[..., None], out, n)
    if abs(w[2]) > 1e-9:
        top = w[2] < 0
        t = ((p["length"] if top else 0) - o[..., 2]) / w[2]
        x, y = o[..., 0] + t * w[0], o[..., 1] + t * w[1]
        hit = (x * x + y * y <= (p["r1"] if top else r0) ** 2) & (t < best)
        best, n = np.where(hit, t, best), np.where(hit[..., None], np.array([0, 0, 1.0 if top else -1.0]), n)
    n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
    return best, n[..., np.argsort(order)]


class View:
    """Parallel rays along `v`, one a pixel, `per` pixels to a unit; r and u are the picture's right and up."""

    def __init__(self, r, u, v, x0, y0, width, height, per):
        self.r, self.u, self.v = (np.array(a, float) for a in (r, u, v))
        self.x0, self.y0, self.width, self.height, self.per = x0, y0, width, height, per

    def pixel_of(self, points):
        """The column and row each point is seen at, not yet whole."""
        return (points @ self.r - self.x0) * self.per, (self.y0 - points @ self.u) * self.per

    @classmethod
    def from_light(cls, toward, solids, per):
        """What the light from the direction `toward` sees of the solids."""
        d = np.array(toward, float)
        d /= np.linalg.norm(d)
        r = np.cross([0, 0, 1], d)
        r = r / np.linalg.norm(r) if np.linalg.norm(r) > 1e-6 else np.array([1.0, 0, 0])
        u = np.cross(d, r)
        x, y = [], []
        lo, hi = np.min([p["lo"] for p in solids], 0), np.max([p["hi"] for p in solids], 0)
        for c in corners(lo, hi):
            x.append(c @ r); y.append(c @ u)
        return cls(r, u, -d, min(x), max(y), int((max(x) - min(x)) * per) + 2, int((max(y) - min(y)) * per) + 2, per)


def corners(lo, hi):
    return np.array([[a, b, c] for a in (lo[0], hi[0]) for b in (lo[1], hi[1]) for c in (lo[2], hi[2])])


def trace(solids, view, normals=True):
    """The nearest solid at each pixel: its distance, its index (-1 for none), its normal, and each solid's pixel window."""
    Z, I = np.full((view.height, view.width), FAR), np.full((view.height, view.width), -1)
    N, windows = np.zeros((view.height, view.width, 3)) if normals else None, {}
    for i, p in enumerate(solids):
        sx, sy = view.pixel_of(corners(p["lo"], p["hi"]))
        a, b = max(0, int(sx.min()) - 1), min(view.width, int(sx.max()) + 2)
        c, d = max(0, int(sy.min()) - 1), min(view.height, int(sy.max()) + 2)
        if a >= b or c >= d:
            continue
        x = view.x0 + (np.arange(a, b) + 0.5) / view.per
        y = view.y0 - (np.arange(c, d) + 0.5) / view.per
        t, n = meet(p, x[None, :, None] * view.r + y[:, None, None] * view.u, view.v)
        near = t < Z[c:d, a:b] - 1e-4
        if near.any():
            windows[i] = (slice(c, d), slice(a, b))
            Z[c:d, a:b][near], I[c:d, a:b][near] = t[near], i
            if normals:
                N[c:d, a:b][near] = np.broadcast_to(n, near.shape + (3,))[near]
    return Z, I, N, windows


def reaches(P, N, view, Z, bias):
    """Whether the light whose view saw distances Z reaches each point P (with normal N)."""
    Q = P + N * bias
    x, y = view.pixel_of(Q)
    return Q @ view.v <= Z[y.astype(int).clip(0, view.height - 1), x.astype(int).clip(0, view.width - 1)] + bias
