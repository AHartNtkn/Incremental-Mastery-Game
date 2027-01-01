"""Problems with something drawn: angles, triangles, four-sided shapes, folds and line plots. Made as lessons.py says. A
figure is 370 wide, about the board's width on a phone, so its measures are near to pixels there."""
from math import atan2, cos, degrees, hypot, pi, radians, sin

from lessons import problem, slots, step
from lessons_numbers import joined, shown

W = 370
NTH = ["", "1st", "2nd", "3rd", "4th", "5th"]


def text(s, x, y, size=16):
    return dict(text=str(s), at=[round(x, 1), round(y, 1)], size=size)


def path(*points, **how):
    return dict(path=[[round(x, 1), round(y, 1)] for x, y in points], **how)


def arc(x, y, r, a, b, **how):
    """From angle a to angle b, in degrees, counted against the clock from the right."""
    n = max(2, int(abs(b - a) // 6))
    return path(*(polar(x, y, r, a + (b - a) * k / n) for k in range(n + 1)), **how)


def polar(x, y, r, a):
    return x + r * cos(radians(a)), y - r * sin(radians(a))


def figure(h, *marks, taps=None):
    return dict(w=W, h=round(h), marks=list(marks), **(dict(taps=taps) if taps else {}))


def keyed(h, names, *marks):
    """A figure with the names that can be given, and their numbers, written under it."""
    return figure(h + 22 * len(names), *marks, *(text(line, W / 2, h + 8 + 22 * k, 17) for k, line in enumerate(names)))


def drawn_slots(fig, board, ask, parts, rows, end):
    return slots(board, ask, parts, {**shown(rows, end), "figure": fig}, figure=fig)


def fit(points, box, pad=0):
    """Points of any size, moved and scaled into a box, with y upwards turned downwards."""
    x0, y0, x1, y1 = box
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    k = min((x1 - x0) / (max(xs) - min(xs)), (y1 - y0) / (max(ys) - min(ys)))
    mx, my = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    return [((x0 + x1) / 2 + (x - mx) * k, (y0 + y1) / 2 - (y - my) * k) for x, y in points]


def outside(points, k, by):
    """A place beside the middle of side k, away from the shape."""
    (ax, ay), (bx, by_) = points[k], points[(k + 1) % len(points)]
    mx, my = (ax + bx) / 2, (ay + by_) / 2
    cx, cy = sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points)
    nx, ny = by_ - ay, ax - bx
    d = hypot(nx, ny) * (1 if nx * (mx - cx) + ny * (my - cy) > 0 else -1)
    return mx + nx / d * by, my + ny / d * by


# ---- angles and triangles ---------------------------------------------------------------------------------------------------------

ANGLES = {"<": ("acute", 1), "=": ("right", 2), ">": ("obtuse", 3)}
BY_SIZE = ["1 acute     2 right     3 obtuse"]


def kind(a):
    return ANGLES["<" if a < 90 else "=" if a == 90 else ">"]


def size_said(a):
    return "smaller than a square corner" if a < 90 else "the size of a square corner" if a == 90 else "bigger than a square corner"


def angle_kinds(*angles):
    marks = []
    for k, a in enumerate(angles):
        x0 = 92 * k
        foot = (x0 + (14 if a < 90 else 46 if a > 90 else 30), 84)
        marks += [path(polar(*foot, 58 if a < 90 else 50, a), foot, (foot[0] + 40, foot[1])), arc(*foot, 13, 0, a, thin=True), text(f"{'ABCD'[k]} {a}°", x0 + 44, 106)]
    end = "Only the number of degrees matters, not how long the lines are."
    return drawn_slots(keyed(122, BY_SIZE, *marks), lettered(len(angles)), "Which kind is each angle? Write its number.", [kind(a)[1] for a in angles],
                       [("ABCD"[k], kind(a)[1], f"A square corner is 90 degrees, and {a} is {'less' if a < 90 else 'more' if a > 90 else 'just that'}. So {'ABCD'[k]} is {kind(a)[0]}: write {kind(a)[1]}.") for k, a in enumerate(angles)], end)


def lettered(n):
    each = [f"{c} ▢▢" for c in "ABCD"[:n]]
    return ["  ".join(each[:2]), "  ".join(each[2:])] if n == 4 else ["  ".join(each)]


def draw_angles(r):
    a = [r.randrange(2, 10), r.randrange(83, 90), 90, r.choice([r.randrange(91, 100), r.randrange(100, 176)])]
    a[0] = r.choice([a[0], r.randrange(100, 176)])
    r.shuffle(a)
    return a


def wrong_kinds(*angles):
    return {"by the first digit": joined(kind(int(str(a)[0]) * 10)[1] for a in angles), "about 90 is right": joined(2 if abs(a - 90) < 10 else kind(a)[1] for a in angles),
            "swaps acute and obtuse": joined(4 - kind(a)[1] for a in angles)}


def triangle(a, b, c):
    """Corners of a triangle with these angles, the first at the left foot and the second at the right."""
    A, B, C = (radians(v) for v in (a, b, c))
    side = sin(B) / sin(C)
    return [(0, 0), (1, 0), (side * cos(A), side * sin(A))]


def three(shapes, h=96):
    return [fit(s, (125 * k + 14, 14, 125 * k + 106, h)) for k, s in enumerate(shapes)]


def with_letters(shapes, y=128):
    return [m for k, s in enumerate(shapes) for m in (path(*s, close=True), text("ABC"[k], 125 * k + 60, y))]


def by_angles(*triangles):
    shapes = three(triangle(*t) for t in triangles)
    marks = with_letters(shapes)
    for s, t in zip(shapes, triangles):
        mid = (sum(p[0] for p in s) / 3, sum(p[1] for p in s) / 3)
        for (x, y), a in zip(s, t):
            up = y < mid[1] - 8
            marks.append(text(f"{a}°", min(W - 12, max(12, x + (0 if up else -6 if x < mid[0] else 6))), y - 9 if up else y + 11, 13))
    rows = []
    for k, t in enumerate(triangles):
        big = max(t)
        rows.append(("ABC"[k], kind(big)[1], f"The largest angle of {'ABC'[k]} is {big} degrees, {size_said(big)}. That makes the triangle {kind(big)[0]}: write {kind(big)[1]}."))
    return drawn_slots(keyed(142, BY_SIZE, *marks), lettered(len(triangles)), "Name each triangle by its angles. Write the number of its kind.", [kind(max(t))[1] for t in triangles], rows,
                       "Every triangle has two acute angles or more, so only the largest one tells.")


def draw_by_angles(r):
    big = [r.randrange(76, 90), 90, r.randrange(91, 125)]
    if r.random() < .5:
        big[r.randrange(3)] = r.choice([r.randrange(80, 90), r.randrange(91, 100)])
    r.shuffle(big)
    out = []
    for b in big:
        low, high = max(20, 180 - b - b + 1), min(b - 1, 160 - b)
        if low > high:
            return None
        x = r.randrange(low, high + 1)
        t = [b, x, 180 - b - x]
        r.shuffle(t)
        out.append(tuple(t))
    return tuple(out)


def wrong_by_angles(*ts):
    return {"looks at the first angle": joined(kind(t[0])[1] for t in ts), "looks at the last angle": joined(kind(t[2])[1] for t in ts), "looks at the smallest": joined(1 for t in ts),
            "looks at the top": joined(kind(t[1])[1] for t in ts), "about 90 is right": joined(2 if abs(max(t) - 90) < 10 else kind(max(t))[1] for t in ts)}


SIDES = {0: ("scalene", 1), 1: ("isosceles", 2), 3: ("equilateral", 3)}


def equal_pairs(t):
    a, b, c = t
    return (a == b) + (b == c) + (a == c)


def by_sides(*triangles):
    shapes = []
    for a, b, c in triangles:                            # a along the foot, then b up the right side, then c down the left
        x = (a * a + c * c - b * b) / (2 * a)
        shapes.append([(0, 0), (a, 0), (x, (c * c - x * x) ** .5)])
    shapes = three(shapes, 92)
    marks = with_letters(shapes)
    for s, t in zip(shapes, triangles):
        for k in range(3):
            marks.append(text(t[k], *outside(s, k, 11 if k == 0 else 15), 13))
    said = ["No two sides of {} are equal", "Just two sides of {} are equal, {}", "", "All three sides of {} are {}"]
    rows = []
    for k, t in enumerate(triangles):
        n, (name, v) = equal_pairs(t), SIDES[equal_pairs(t)]
        rows.append(("ABC"[k], v, f"Compare the sides of {'ABC'[k]} two at a time. {['No two are equal', f'Just two are equal, both {max(t, key=t.count)}', '', 'All three are equal'][n]}: {name}, so write {v}."))
    return drawn_slots(keyed(142, ["1 scalene     2 isosceles     3 equilateral"], *marks), lettered(len(triangles)), "Name each triangle by its sides. Write the number of its kind.", [SIDES[equal_pairs(t)][1] for t in triangles], rows,
                       "The numbers decide it. A drawing can look equal when it isn't.")


def draw_by_sides(r):
    out = []
    kinds = [0, 1, r.choice([0, 1, 3])]
    r.shuffle(kinds)
    for k in kinds:
        a, b = r.sample(range(3, 10), 2)
        v, w = 100 * r.randrange(1, 3) + 10 * a + b, 100 * r.randrange(1, 3) + 10 * b + a
        if abs(v - w) > 45:
            return None
        t = [v, v, v] if k == 3 else [v, v, w] if k == 1 else [v, w, v + r.choice([-10, 10, -1, 1])]
        r.shuffle(t)
        if equal_pairs(t) != k:
            return None
        out.append(tuple(t))
    return tuple(out)


def wrong_by_sides(*ts):
    def of(n): return SIDES[n][1]
    return {"compares only neighbours in the list": joined(of({0: 0, 1: 1, 2: 3}[(a == b) + (b == c)]) for a, b, c in ts), "looks about equal": joined(3 for t in ts),
            "compares only the first two": joined(2 if a == b else 1 for a, b, c in ts), "the same digits are equal": joined(of({0: 0, 1: 1, 3: 3}[equal_pairs(["".join(sorted(str(v))) for v in t])]) for t in ts)}


TURNS = {"right": (90, "right angle"), "straight": (180, "straight angle"), "full": (360, "full turn")}


def missing_angle(t, a, b):
    whole, name = TURNS[t]
    c = whole - a - b
    x, y, R = {"right": (120, 170, 150), "straight": (W / 2, 170, 150), "full": (W / 2, 104, 98)}[t]
    ends = [0, a, a + b] + ([whole] if t != "full" else [])
    marks = [path((x, y), polar(x, y, R, e)) for e in ends]
    for k, (low, v) in enumerate([(0, a), (a, b), (a + b, c)]):
        far = .62 * R if v >= 25 else .84 * R
        marks += [arc(x, y, .2 * R + 4 * k, low, low + v, thin=True), text("?" if k == 2 else f"{v}°", *polar(x, y, far, low + v / 2), 16)]
    if t == "right":
        marks.append(path((x + 14, y), (x + 14, y - 14), (x, y - 14), thin=True))
    fig = figure(y + (12 if t != "full" else 104), *marks)
    walk = {**shown([("known", a + b, f"The parts fill a {name}. Put the two known parts together first."), ("whole", whole, f"How many degrees is a {name}?"), ("left", c, "Take the known parts from it. What is left is the missing part.")],
                    f"{a}, {b} and {c} make {whole}."), "figure": fig}
    return dict(problem([], f"The parts fill a {name}. How many degrees is the part marked ?", c, walk), figure=fig)


def draw_missing(r):
    t = r.choice(["right", "straight", "full", "straight", "full"])
    whole = TURNS[t][0]
    a, b = (r.randrange(16, whole * 6 // 10) for _ in "ab")
    if whole - a - b < 15 or t == "full" and max(a, b, whole - a - b) > 200:
        return None
    return t, a, b


def wrong_missing(t, a, b):
    w = TURNS[t][0]
    return {"forgets one part": w - a, "forgets the other": w - b, "only adds": a + b, "the same as a part": a, **{f"thinks it is {v}": v - a - b for v, _ in TURNS.values() if v != w}, "adds without carrying": w - (a // 10 + b // 10) * 10 - (a + b) % 10 if a % 10 + b % 10 > 9 else -1}


def protractor(x, y, left=False):
    """Both sides point at places on the scales. The outer one goes round from the right, the inner one from the left. With
    `left` only the one from the left is there, and x and y are read on it."""
    ox, oy, R = W / 2, 186, 172
    marks = [arc(ox, oy, R, 0, 180), path((ox - R, oy), (ox + R, oy), thin=True)]
    for d in range(0, 181, 5):
        marks.append(path(polar(ox, oy, R, d), polar(ox, oy, R - (11 if d % 10 == 0 else 6), d), thin=True))
        if d % 10 == 0:
            marks += [text(180 - d, *polar(ox, oy - (8 if d in (0, 180) else 2), R - 21, d), 12)] if left else [text(d, *polar(ox, oy - (8 if d in (0, 180) else 2), R - 21, d), 12), text(180 - d, *polar(ox, oy - (7 if d in (0, 180) else 2), R - 42, d), 10)]
    at = [180 - x, 180 - y] if left else [x, y]
    marks += [path((ox, oy), polar(ox, oy, R - 54, d)) for d in at] + [path(polar(ox, oy, R + 1, d), polar(ox, oy, R + 9, d)) for d in at]
    marks.append(arc(ox, oy, 34, *at, thin=True))
    fig = figure(196, *marks)
    a, b = max(x, y), min(x, y)
    walk = {**shown([("one side", b, "This protractor counts from the left. Where does the side nearer 0 point?" if left else "Read both sides on the same row of numbers. On the outer row, where does the side nearer 0 point?"), ("the other", a, "Where does the other side point?" if left else "Where does the other side point, on that same row?"),
                     ("between", a - b, "The angle is what lies between them. How far is it from one to the other?")], f"From {b} to {a} is {a - b} degrees."), "figure": fig}
    return dict(problem([], "How many degrees is the angle between the two lines?", a - b, walk), figure=fig)


def draw_protractor(r):
    x, y = sorted(r.sample(range(15, 170, 5), 2))
    return (x, y) if y - x >= 20 and (x % 10 or y % 10) else None


def wrong_protractor(x, y):
    return {"reads one side": x, "reads the other": y, "reads the other row": 180 - x, "reads the other row for the other": 180 - y, "mixes the rows": abs(x - (180 - y)), "mixes them the other way": abs(180 - x - y),
            "adds": x + y, "rounds to the tens": abs(x // 10 - y // 10) * 10, "the outside": 180 - abs(x - y)}


def rectangle(x, y):
    big = max(x, y)
    w, h = 250 * x / big, 250 * y / big
    k = min(1, 150 / h, 270 / w)
    w, h = max(40, w * k), max(34, h * k)
    x0, y0 = (W - w) / 2, 10
    return figure(h + 40, path((x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h), close=True), text(x, W / 2, y0 + h + 16, 20), text(y, x0 + w + 30, y0 + h / 2, 20))


def perimeter(x, y):
    fig = rectangle(x, y)
    walk = {**shown([("halfway", x + y, "Go along one side and the one next to it. How far is that?"), ("around", 2 * (x + y), "The other two sides are just as long, so that is only half the way. Double it.")],
                    f"All the way around is {2 * (x + y)}."), "figure": fig}
    return dict(problem([], "How far is it all the way around this rectangle?", 2 * (x + y), walk), figure=fig)


def area(x, y):
    fig, tens, ones = rectangle(x, y), y // 10 * 10, y % 10
    rows = [("across", x * ones, f"The area is one side times the one next to it, {x}×{y}. Begin with the ones: {ones} times {x}."), ("tens", x * tens, f"Then the tens: {tens} times {x}."), ("area", x * y, "Put the two together.")]
    return dict(problem([], "How many squares of size 1 fill this rectangle?", x * y, {**shown(rows, f"{y} rows of {x} are {x * y} squares."), "figure": fig}), figure=fig)


# ---- four-sided shapes ------------------------------------------------------------------------------------------------------------

SHAPES = {"trapezoid": 1, "parallelogram": 2, "rectangle": 3, "rhombus": 4, "square": 5}


def quad(name, a, b, k=0):
    """Corners and side lengths. A trapezoid's foot is a, its top b, and its sides end on whole numbers."""
    if name == "trapezoid":
        rise, side = {3: (4, 5), 6: (8, 10), 5: (12, 13), 4: (3, 5)}[abs(k)]
        if k < 0:                                                                   # one side stands straight up
            return [(0, 0), (a, 0), (a + k, rise), (0, rise)], [a, side, a + k, rise]
        return [(0, 0), (a, 0), (a - k, rise), (k, rise)], [a, side, a - 2 * k, side]
    lean = 0 if name in ("rectangle", "square") else .5
    rise = b * (1 - lean * lean) ** .5
    return [(0, 0), (a, 0), (a + b * lean, rise), (b * lean, rise)], [a, b, a, b]


def turned(points, by):
    c, s = cos(radians(by)), sin(radians(by))
    return [(x * c - y * s, x * s + y * c) for x, y in points]


def chevrons(p, q, n):
    """n arrowheads at the middle of a side, pointing along it."""
    a = atan2(q[1] - p[1], q[0] - p[0])
    out = []
    for i in range(n):
        d = (i - (n - 1) / 2) * 7
        x, y = (p[0] + q[0]) / 2 + d * cos(a) + 3 * cos(a), (p[1] + q[1]) / 2 + d * sin(a) + 3 * sin(a)
        out.append(path(*((x + 8 * cos(a + s), y + 8 * sin(a + s)) for s in (pi * .8,)), (x, y), (x + 8 * cos(a - pi * .8), y + 8 * sin(a - pi * .8))))
    return out


def square_mark(p, at, q):
    def to(z):
        d = hypot(z[0] - at[0], z[1] - at[1])
        return (z[0] - at[0]) / d * 10, (z[1] - at[1]) / d * 10
    (ax, ay), (bx, by) = to(p), to(q)
    return path((at[0] + ax, at[1] + ay), (at[0] + ax + bx, at[1] + ay + by), (at[0] + bx, at[1] + by), thin=True)


def four_sides(*shapes):
    marks = []
    for n, (name, a, b, k, turn) in enumerate(shapes):
        pts, sides = quad(name, a, b, k)
        p = fit(turned(pts, turn), (125 * n + 22, 20, 125 * n + 98, 100))
        marks += [path(*p, close=True), text("ABC"[n], 125 * n + 60, 138)]
        marks += [text(v, *outside(p, i, 14), 13) for i, v in enumerate(sides)]
        marks += [*chevrons(p[0], p[1], 1), *chevrons(p[3], p[2], 1)]
        if name != "trapezoid":
            marks += [*chevrons(p[1], p[2], 2), *chevrons(p[0], p[3], 2)]
        if name in ("rectangle", "square") or name == "trapezoid" and k < 0:
            for i in range(4) if name != "trapezoid" else (0, 3):
                marks.append(square_mark(p[i - 1], p[i], p[(i + 1) % 4]))
    say = {"trapezoid": "Only one pair of facing sides has arrows, so only one pair is parallel", "parallelogram": "Both pairs are parallel, but the sides aren't all equal and the corners aren't square",
           "rectangle": "Both pairs are parallel and the corners are square, but the sides aren't all equal", "rhombus": "Both pairs are parallel and all sides are equal, but the corners aren't square",
           "square": "Both pairs are parallel, all sides are equal and the corners are square"}
    return drawn_slots(keyed(152, ["1 trapezoid     2 parallelogram", "3 rectangle     4 rhombus     5 square"], *marks), lettered(len(shapes)), "Sides with the same arrows are parallel. Write the number of the name that says most about each shape.",
                       [SHAPES[s[0]] for s in shapes], [("ABC"[n], SHAPES[s[0]], f"{say[s[0]]}. {'ABC'[n]} is a {s[0]}: write {SHAPES[s[0]]}.") for n, s in enumerate(shapes)], "The arrows, the lengths and the corners name a shape. How it is turned doesn't.")


def any_shape(r, name):
    a, b = r.sample(range(5, 13), 2)
    if name in ("rhombus", "square"):
        return name, a, a, 0, r.choice([0, 20, 45, 75])
    if name == "trapezoid":
        k = r.choice([3, 4, -3, -4, -5])
        return name, r.randrange(2 * abs(k) + 3, 2 * abs(k) + 7), 0, k, r.choice([0, 30, 180])
    return name, max(a, b), min(a, b), 0, r.choice([0, 25, 90, 155])


def draw_shapes(r):
    pick = r.choice([["rectangle", "rhombus"], ["square", "parallelogram"], ["square", "rectangle"], ["square", "rhombus"]])
    out = [any_shape(r, n) for n in ["trapezoid", *pick]]
    r.shuffle(out)
    return tuple(out)


def wrong_shapes(*shapes):
    def named(change): return joined(SHAPES[change.get(s[0], s[0])] for s in shapes)
    return {"doesn't look at corners": named({"rectangle": "parallelogram", "square": "rhombus"}), "doesn't look at lengths": named({"rhombus": "parallelogram", "square": "rectangle"}),
            "doesn't look at the arrows": named({"trapezoid": "parallelogram"}), "calls them all by the plainest name": named({n: "parallelogram" for n in SHAPES if n != "trapezoid"})}


# ---- folds ------------------------------------------------------------------------------------------------------------------------

def grid(rows, x, y, size, half=False):
    """Rows of x and o on a grid with a fold down the middle. With `half`, the right side is still empty."""
    n, marks = len(rows[0]) // 2, []
    for i in range(2 * n + 1):
        if i != n:
            marks.append(path((x + i * size, y), (x + i * size, y + size * len(rows)), thin=True))
    for j in range(len(rows) + 1):
        marks.append(path((x, y + j * size), (x + 2 * n * size, y + j * size), thin=True))
    marks.append(path((x + n * size, y - 8), (x + n * size, y + size * len(rows) + 8), dash=True))
    return marks + [text("×", x + (i + .5) * size, y + (j + .5) * size, size) for j, row in enumerate(rows) for i, c in enumerate(row) if c == "x" and not (half and i >= n)]


def mirrored(*lefts):
    """The left side of each row, as it stands from the outside to the fold."""
    n, rows = len(lefts[0]), [a + a[::-1] for a in lefts]
    size = min(48, 340 / (2 * n), 210 / len(rows))
    x, y = (W - 2 * n * size) / 2, 14
    taps = [dict(id=f"{j + 1}.{i - n + 1}", box=[round(v, 1) for v in (x + i * size, y + j * size, x + (i + 1) * size, y + (j + 1) * size)], x=True) for j in range(len(rows)) for i in range(n, 2 * n)]
    answer = [t["id"] for j, row in enumerate(rows) for t in taps[j * n:(j + 1) * n] if row[n + int(t["id"].split(".")[1]) - 1] == "x"]
    one, steps = len(rows) == 1, []
    for j, a in enumerate(lefts):
        full = [i + 1 for i, c in enumerate(a[::-1]) if c == "x"]                   # counted from the fold
        squares = {i: (f"m{j}n{n - i}", "×") for i in full}
        if one:
            for k, i in enumerate(full):
                seen = f"The next × on the left is {NTH[i]} from the fold" if k else f"Count out from the fold. The first × on the left is {NTH[i]}"
                steps.append(step(f"{seen}, so put one {NTH[i]} on the right too.", squares[i], look=[f"m{j}n{n + i}"]))
        else:
            where = " and ".join(NTH[i] for i in full) if len(full) < 3 else ", ".join(NTH[i] for i in full[:-1]) + " and " + NTH[full[-1]]
            steps.append(step(f"{'Go out from the fold. ' if not j else ''}In row {j + 1}, the {where} on the left {'has' if len(full) == 1 else 'have'} an ×. Put {'one' if len(full) == 1 else 'them'} just as far out on the right.", *squares.values(), look=[f"m{j}n{n + i}" for i in full]))
    given = {f"m{j}n{n}": "|" for j in range(len(rows))} | {f"m{j}n{2 * n - i}": "×" for j, a in enumerate(lefts) for i, c in enumerate(a) if c == "x"}
    walk = dict(cols=2 * n + 1, rows=[dict(id=f"m{j}n") for j in range(len(rows))], given=given, steps=steps, end="Folded over, every × lands on an ×.")
    fig = figure(y + size * len(rows) + 14, *grid(rows, x, y, size, half=True), taps=taps)
    return dict(problem([], "Tap squares on the right, so that both sides match when folded along the dashed line.", "|".join(answer), walk), figure=fig, ring=True)


def taps_of(rows):
    return "|".join(f"{j + 1}.{i + 1}" for j, row in enumerate(rows) for i, c in enumerate(row) if c == "x")


def wrong_mirror(*lefts):
    return {"slides it over": taps_of(lefts), "fills everything": taps_of(["x" * len(lefts[0])] * len(lefts)), "fills the empty ones": taps_of([a[::-1].translate({111: "x", 120: "o"}) for a in lefts]),
            "one square off": taps_of([("o" + a[::-1])[:len(a)] for a in lefts]), "the last square is forgotten": taps_of([a[::-1][:-1] + "o" for a in lefts]),
            **({"turns it upside down": taps_of([a[::-1] for a in lefts][::-1])} if len(lefts) > 1 else {})}


def some_row(r, n, least=1):
    while True:
        a = "".join(r.choice("xo") for _ in range(n))
        if least <= a.count("x") < n:
            return a


def first_apart(row):
    """How far out from the fold the two sides first differ."""
    n = len(row) // 2
    return next((i + 1 for i in range(n) if row[n + i] != row[n - 1 - i]), 0)


def folds(*rows):
    n = len(rows[0]) // 2
    size, x = 36, (W - 2 * n * 36) / 2 + 10
    marks, taps = [], []
    for j, row in enumerate(rows):
        y = 10 + j * 48
        marks += [*grid([row], x, y, size), text(j + 1, x - 28, y + size / 2, 22)]
        taps.append(dict(id=str(j + 1), box=[x - 4, y, x + 2 * n * size + 4, y + size]))
    fig = figure(10 + 48 * len(rows), *marks, taps=taps)
    steps = []
    for j, row in enumerate(rows):
        d = first_apart(row)
        steps.append((f"row {j + 1}", "×" if d else "✓", f"{'Go out from the fold, a square on each side at a time. ' if not j else ''}In row {j + 1}, " + (f"the {NTH[d]} ones out differ, and one is enough: write ×." if d else "every two match, all the way out: write ✓.")))
    return dict(problem([], "Tap every row whose two sides match when folded along the dashed line.", "|".join(str(j + 1) for j, row in enumerate(rows) if not first_apart(row)), {**shown(steps, "The rows with a ✓ match."), "figure": fig}), figure=fig, ring=True)


def near_row(r, n):
    """A row that matches, slides, or matches but for one square."""
    a = some_row(r, n)
    how = r.choice(["match", "match", "slide", "one off", "one off"])
    b = a[::-1] if how != "slide" else a
    if how == "one off":
        i = r.randrange(n)
        b = b[:i] + ("o" if b[i] == "x" else "x") + b[i + 1:]
    return a + b


def draw_folds(r):
    rows = [near_row(r, 4) for _ in range(4)]
    return rows if 0 < sum(not first_apart(w) for w in rows) < 4 else None


def ringed(rows, ok):
    return "|".join(str(j + 1) for j, w in enumerate(rows) if ok(w))


def half(row):
    return row[:len(row) // 2], row[len(row) // 2:]


def wrong_folds(*rows):
    return {"looks for the same again": ringed(rows, lambda w: half(w)[0] == half(w)[1]), "only counts them": ringed(rows, lambda w: half(w)[0].count("x") == half(w)[1].count("x")),
            "looks only at the fold": ringed(rows, lambda w: first_apart(w) != 1), "leaves out the last ones": ringed(rows, lambda w: first_apart(w) in (0, 4)), "looks only at the ends": ringed(rows, lambda w: w[0] == w[-1]),
            "picks all": ringed(rows, lambda w: True)}


def pictures(*pics):
    size, n = 22, len(pics[0][0]) // 2
    marks, taps = [], []
    for k, rows in enumerate(pics):
        x, y = 30 + 185 * (k % 2), 16 + 120 * (k // 2)
        marks += [*grid(rows, x, y, size), text(k + 1, x - 17, y + size * 2, 20)]
        taps.append(dict(id=str(k + 1), box=[x, y, x + 2 * n * size, y + 4 * size]))
    fig = figure(120 * ((len(pics) + 1) // 2), *marks, taps=taps)
    steps = []
    for k, rows in enumerate(pics):
        bad = next((j + 1 for j, w in enumerate(rows) if first_apart(w)), 0)
        seen = "the 1st row doesn't match" if bad == 1 else f"the 1st row matches, but the {NTH[bad]} doesn't" if bad == 2 else f"the rows match down to the {NTH[bad - 1]}, but the {NTH[bad]} doesn't"
        steps.append((f"picture {k + 1}", "×" if bad else "✓", f"In picture {k + 1}, {seen}. One row is enough: write ×." if bad else f"In picture {k + 1}, all four rows match when folded. Write ✓."))
    return dict(problem([], "Tap every picture whose dashed line is a line of symmetry: folded there, both sides match.", "|".join(str(k + 1) for k, rows in enumerate(pics) if not any(map(first_apart, rows))),
                        {**shown(steps, "Every row has to match for the fold to be a line of symmetry."), "figure": fig}), figure=fig, ring=True)


def odd_one(*rows):
    """One figure, in which one row doesn't match."""
    size, n = 40, len(rows[0]) // 2
    x, y = (W - 2 * n * size) / 2 + 14, 16
    bad = next(j for j, w in enumerate(rows) if first_apart(w))
    taps = [dict(id=str(j + 1), box=[x - 4, y + j * size, x + 2 * n * size + 4, y + (j + 1) * size]) for j in range(len(rows))]
    fig = figure(y + size * len(rows) + 14, *grid(rows, x, y, size), *(text(j + 1, x - 24, y + (j + .5) * size, 20) for j in range(len(rows))), taps=taps)
    steps = [(f"row {j + 1}", "✓", f"{'Fold each row along the dashed line. ' if not j else ''}Row {j + 1} matches: write ✓.") for j in range(bad)]
    steps.append((f"row {bad + 1}", "×", f"In row {bad + 1}, the {NTH[first_apart(rows[bad])]} ones out from the fold differ: write ×. One such row is enough, so stop here."))
    return dict(problem([], "This figure isn't symmetric. Tap the row that shows it.", str(bad + 1), {**shown(steps, f"Row {bad + 1} doesn't match, so the figure isn't symmetric."), "figure": fig}), figure=fig, ring=True)


def draw_odd_one(r):
    rows = [(lambda a: a + a[::-1])(some_row(r, 3)) for _ in range(5)]
    j, i = r.randrange(5), r.randrange(6)
    a = rows[j]
    rows[j] = a[:i] + ("o" if a[i] == "x" else "x") + a[i + 1:] if r.random() < .6 else a[:3] * 2
    return rows if sum(map(bool, map(first_apart, rows))) == 1 else None


def wrong_odd_one(*rows):
    def first(ok): return next((j + 1 for j, w in enumerate(rows) if ok(w)), 0)
    return {"the first row": 1, "the last row": len(rows), "a row that is the same again": first(lambda w: half(w)[0] == half(w)[1] and not first_apart(w)), "an odd one out on the left": first(lambda w: half(w)[0].count("x") != 2 and not first_apart(w)), "one empty at the ends": first(lambda w: w[0] == w[-1] == "o" and not first_apart(w))}


def draw_pictures(r):
    pics = []
    for _ in range(4):
        rows = [a + a[::-1] for a in (some_row(r, 3) for _ in range(4))]
        how = r.choice(["match", "match", "one off", "one off", "slide"])
        if how == "slide":
            rows = [w[:3] * 2 for w in rows]
        if how == "one off":
            j, i = r.randrange(4), r.randrange(6)
            rows[j] = rows[j][:i] + ("o" if rows[j][i] == "x" else "x") + rows[j][i + 1:]
        pics.append(tuple(rows))
    good = [not any(map(first_apart, p)) for p in pics]
    return pics if 0 < sum(good) < 4 else None


def wrong_pictures(*pics):
    def by(ok): return "|".join(str(k + 1) for k, p in enumerate(pics) if ok(p))
    return {"looks only at the first row": by(lambda p: not first_apart(p[0])), "looks only at the last row": by(lambda p: not first_apart(p[3])), "one row is enough": by(lambda p: any(not first_apart(w) for w in p)),
            "nearly is enough": by(lambda p: sum(not first_apart(w) for w in p) > 2), "looks for the same again": by(lambda p: all(half(w)[0] == half(w)[1] for w in p)),
            "only counts them": by(lambda p: all(half(w)[0].count("x") == half(w)[1].count("x") for w in p)), "picks all": by(lambda p: True)}


# ---- line plots -------------------------------------------------------------------------------------------------------------------

def make_plot(low, *data):
    values, high = range(low, low + 5), 5
    size, x, foot = 40, 60, 206
    marks = [path((x - 8, foot), (x + 5 * 52, foot))]
    taps = []
    for i, v in enumerate(values):
        cx = x + 22 + i * 52
        marks += [path((cx, foot), (cx, foot + 7)), text(v, cx, foot + 20, 20)]
        marks += [path((cx - 12, foot - 4 - size * k), (cx + 12, foot - 4 - size * k), thin=True) for k in range(1, high + 1)]
        taps += [dict(id=f"{v}:{k + 1}", box=[cx - 20, foot - 4 - size * (k + 1), cx + 20, foot - 4 - size * k], x=True, col=i) for k in range(high)]
    fig = figure(foot + 34, *marks, taps=taps)
    count = {v: data.count(v) for v in values}
    steps, none = [], []
    for i, v in enumerate(values):
        n, c = count[v], 4 - i
        if not n:
            none.append(v)
            continue
        before = "Take the numbers under the line one at a time. " if not steps else f"Nothing goes over the {none[-1]}, since the list has none. " if none else ""
        steps.append(step(f"{before}The {v} is in the list {'once' if n == 1 else 'twice' if n == 2 else f'{n} times'}: put {'one ×' if n == 1 else f'{n} ×s'} over it.", *((f"p{k}n{c}", "×") for k in range(1, n + 1)), col=c))
        none = []
    top = max(count.values())
    walk = dict(cols=5, rows=[*(dict(id=f"p{k}n") for k in range(top, 0, -1)), dict(id="vn", line=True, gap=.15)], given={f"vn{4 - i}": str(v) for i, v in enumerate(values)}, steps=steps, end=f"The list has {len(data)} numbers, and there are {len(data)} ×s.")
    return dict(problem([" ".join(map(str, data))], "Make a line plot: for each number in the list, put an × over its place. Tap as high as the ×s should go.", "|".join(f"{v}:{k + 1}" for v in values for k in range(count[v])), walk), figure=fig, ring=True)


def draw_plot(r):
    low = r.randrange(1, 5)
    v = list(range(low, low + 5))
    gone = v.pop(r.randrange(1, 4))
    counts = r.sample([1, 2, 3, 4, 5], 4)
    data = [x for x, n in zip(v, counts) for _ in range(n)]
    r.shuffle(data)
    return (low, *data) if len(data) <= 12 else None


def wrong_plot(low, *data):
    values = range(low, low + 5)
    def plot(f): return "|".join(f"{v}:{k + 1}" for i, v in enumerate(values) for k in range(f(i, v)))
    runs = [v for k, v in enumerate(data) if not k or data[k - 1] != v]
    return {"one for each number seen": plot(lambda i, v: int(v in data)), "as high as the number": plot(lambda i, v: min(5, v)), "the list in order": plot(lambda i, v: data[i] if data[i] < 6 else 5),
            "skips one that comes twice in a row": plot(lambda i, v: runs.count(v)), "moves up over the gap": plot(lambda i, v: data.count(sorted(set(data))[i]) if i < len(set(data)) else 0)}


def crosses(low, *counts):
    """A line plot that is done: an × for each thing, over its number."""
    gap = min(60, 320 / len(counts))
    x, size = (W - gap * (len(counts) - 1)) / 2, 24
    foot = 20 + size * max(counts)
    marks = [path((x - 20, foot), (x + gap * (len(counts) - 1) + 20, foot))]
    for i, n in enumerate(counts):
        cx = x + gap * i
        marks += [path((cx, foot), (cx, foot + 6)), text(low + i, cx, foot + 20, 18), *(text("×", cx, foot - 14 - size * k, 24) for k in range(n))]
    return figure(foot + 34, *marks)


def over_each(low, counts):
    return [(low + i, n) for i, n in enumerate(counts) if n]


def plot_range(low, *counts):
    have = [v for v, _ in over_each(low, counts)]
    a, b = have[-1], have[0]
    fig = crosses(low, *counts)
    rows = [("largest", a, "Which is the largest number with an × over it? Numbers without one don't count."), ("smallest", b, "Which is the smallest number with an × over it?"), ("range", a - b, f"The range is how far apart they are. What must be added to {b} to reach {a}?")]
    return dict(problem([], "What is the range of this line plot?", a - b, {**shown(rows, f"They go from {b} to {a}, a range of {a - b}."), "figure": fig}), figure=fig)


def draw_range(r):
    n = r.randrange(7, 9)
    counts = [r.choice((0, 1, 1, 2, 3, 4)) for _ in range(n)]
    counts[r.choice((0, -1))] = 0
    return (r.randrange(2, 12), *counts) if sum(map(bool, counts)) > 3 else None


def wrong_range(low, *counts):
    have = [v for v, _ in over_each(low, counts)]
    return {"the whole line": len(counts) - 1, "the largest": have[-1], "how many numbers": len(have), "counts both ends": have[-1] - have[0] + 1, "the heights": max(counts) - min(n for n in counts if n), "the heights with 0": max(counts) - min(counts), "how many marks": sum(counts), "the tallest": max(counts)}


def over_ticks(low, *counts):
    fig, have = crosses(low, *counts), over_each(low, counts)
    rows = [(f"{n}×{v}", n * v, f"Over {v} there {'is one ×' if n == 1 else f'are {n} ×s'}, each {v} feet long. How long are they together?") for v, n in have]
    each = [f"{v}: ▢▢" for v, _ in have]
    return drawn_slots(fig, ["  ".join(each[:2]), *each[2:]], "Each × is one ribbon, and its length in feet is under it. How long are the ribbons over each number together?", [n * v for v, n in have], rows, "How many there are, times the number under them.")


def wrong_over_ticks(low, *counts):
    have = over_each(low, counts)
    return {"counts them": joined(n for _, n in have), "the number under them": joined(v for v, _ in have), "adds": joined(n + v for v, n in have), "one too few": joined((n - 1) * v for v, n in have), "one too many": joined((n + 1) * v for v, n in have)}


def draw_over_ticks(r):
    counts = [r.randrange(3, 10) for _ in range(3)]
    return (r.randrange(4, 8), *counts) if len(set(counts)) == 3 else None


def whole_plot(low, *counts):
    fig, rows, total = crosses(low, *counts), [], 0
    for v, n in over_each(low, counts):
        rows.append((f"{n}×{v}", n * v, f"Over {v} there {'is one ×' if n == 1 else f'are {n} ×s'}. How long are they together?"))
        if total:
            rows.append(("so far", total + n * v, "Put them with what there was."))
        total += n * v
    return dict(problem([], "Each × is one ribbon, and its length in feet is under it. How many feet are they all together?", total, {**shown(rows, f"All the ribbons are {total} feet long."), "figure": fig}), figure=fig)


def draw_whole_plot(r):
    counts = [r.randrange(1, 7) for _ in range(4)]
    counts[r.randrange(1, 3)] = 0
    return (r.randrange(3, 6), *counts)


def wrong_whole_plot(low, *counts):
    have = over_each(low, counts)
    s = sum(v * n for v, n in have)
    return {"each number once": sum(v for v, _ in have), "every number once": sum(low + i for i in range(len(counts))), "counts them": sum(counts), "an empty one counts": sum((low + i) * (n or 1) for i, n in enumerate(counts)), "forgets the last": s - have[-1][0] * have[-1][1], "forgets the first": s - have[0][0] * have[0][1], "places for numbers": sum((i + 1) * n for i, n in enumerate(counts)), "takes the heights as the numbers": sum(n * n for _, n in have)}


PARTS = {4: "quarters", 8: "eighths", 6: "sixths", 5: "fifths"}


def plot_total(b, first, *counts):
    """An × for each ribbon, over its length in parts of a foot. The lengths are first, first + 1, ... parts."""
    values = [first + i for i in range(len(counts))]
    x, foot, size = 40, 26 + 24 * max(counts), 24
    marks = [path((x - 14, foot), (x + 78 * len(counts) - 34, foot))]
    for i, (v, n) in enumerate(zip(values, counts)):
        cx = x + 14 + i * 78
        marks += [path((cx, foot), (cx, foot + 6)), text(v, cx, foot + 18, 18), path((cx - 9, foot + 28), (cx + 9, foot + 28)), text(b, cx, foot + 40, 18), *(text("×", cx, foot - 14 - size * k, 24) for k in range(n))]
    fig, rows, so_far = figure(foot + 54, *marks), [], None
    for v, n in zip(values, counts):
        if not n:
            continue
        rows.append((f"{n}×{v}", n * v, f"Over {v}/{b} there {'is one ×' if n == 1 else f'are {n} ×s'}. How many {PARTS[b]} is that?"))
        if so_far is not None:
            rows.append(("so far", so_far + n * v, "Put them with what there was."))
        so_far = (so_far or 0) + n * v
    w, left = divmod(so_far, b)
    rows += [("whole", w, f"{b} {PARTS[b]} make a whole foot. How many whole feet are in {so_far} {PARTS[b]}?"), ("left", left, f"How many {PARTS[b]} are left?")]
    return slots([f"=▢▢▢ {{▢▢▢/{b}}}"], "Each × is one ribbon, and its length in feet is under it. How long are they all together?", [w, left], shown(rows, f"{so_far} {PARTS[b]} are {w} feet and {left}/{b} more."), figure=fig)


def draw_total(r):
    b = r.choice([4, 5, 6, 8])
    if b == 4:
        first, n = 1, 3
    else:
        first, n = r.randrange(1, b - 3), 4
    counts = [r.randrange(1, 6) for _ in range(n)]
    if n == 4:
        counts[r.randrange(1, 3)] = 0
    s = sum(c * (first + i) for i, c in enumerate(counts))
    return (b, first, *counts) if s % b and s > 2 * b and max(counts) > 2 else None


def wrong_total(b, first, *counts):
    values = [first + i for i in range(len(counts))]
    def mixed(s): return joined(divmod(s, b))
    s = sum(v * c for v, c in zip(values, counts))
    return {"each length once": mixed(sum(v for v, c in zip(values, counts) if c)), "each length once, empty ones too": mixed(sum(values)), "counts the ribbons": mixed(sum(counts)), "counts them as feet": f"{sum(counts)}|0",
            "an empty place counts one": mixed(sum(v * (c or 1) for v, c in zip(values, counts))), "makes a foot of ten": joined(divmod(s, 10)), "nothing left": f"{s // b}|0", "takes places for lengths": mixed(sum((i + 1) * c for i, c in enumerate(counts))) if first > 1 else ""}


SKILLS = {
    "anglekind.1": (angle_kinds, (60, 90, 120, 95), (30, 150, 90, 45), (110, 20, 85, 90), draw_angles, wrong_kinds),
    "trianglebyangles.1": (by_angles, ((60, 50, 70), (30, 90, 60), (110, 40, 30)), ((90, 45, 45), (60, 60, 60), (30, 30, 120)), ((25, 35, 120), (80, 40, 60), (35, 55, 90)), draw_by_angles, wrong_by_angles),
    "trianglebysides.1": (by_sides, ((7, 5, 7), (6, 6, 6), (8, 5, 7)), ((4, 4, 4), (5, 5, 3), (4, 5, 6)), ((12, 10, 12), (14, 15, 13), (21, 21, 12)), draw_by_sides, wrong_by_sides),
    "missingangle.1": (missing_angle, ("straight", 50, 70), ("right", 30, 20), ("full", 120, 100), draw_missing, wrong_missing),
    "protractor.1": (protractor, (30, 75), (20, 60), (110, 150), draw_protractor, wrong_protractor),
    "protractor.2": (lambda x, y: protractor(x, y, True), (30, 75), (20, 60), (110, 150), draw_protractor, lambda x, y: {"reads one side": x, "reads the other": y, "counts from the right": 180 - x, "counts from the right for the other": 180 - y, "adds": x + y, "one side from the right": abs(180 - x - y), "rounds to the tens": abs(x // 10 - y // 10) * 10, "the outside": 180 - abs(x - y)}),
    "area.1": (area, (58, 35), (12, 14), (40, 65), lambda r: (r.choice((r.randrange(101, 999), r.randrange(23, 99))), 10 * r.randrange(2, 10) + r.randrange(2, 10)), lambda x, y: {"halfway around": x + y, "all the way around": 2 * (x + y), "only the ones": x * (y % 10), "the tens as ones": x * (y % 10) + x * (y // 10), "tens with tens, ones with ones": x // 10 * (y // 10) * 100 + x % 10 * (y % 10)}),
    "perimeter.1": (perimeter, (58, 35), (12, 7), (40, 65), lambda r: (r.randrange(150, 999), r.randrange(65, 700)), lambda x, y: {"halfway": x + y, "one side twice": 2 * x + y, "the other twice": x + 2 * y, "multiplies": x * y, "four of one": 4 * x, "carries nothing": 2 * (x + y) - 10}),
    "foursides.1": (four_sides, (("rectangle", 8, 5, 0, 0), ("trapezoid", 10, 0, 3, 0), ("rhombus", 6, 6, 0, 0)), (("square", 5, 5, 0, 0), ("parallelogram", 9, 5, 0, 0), ("trapezoid", 11, 0, 4, 0)), (("rhombus", 7, 7, 0, 30), ("trapezoid", 9, 0, -3, 0), ("square", 6, 6, 0, 45)), draw_shapes, wrong_shapes),
    "flip.2": (mirrored, ("oxoxx",), ("ooxox",), ("xooox",), lambda r: (lambda a: (a,) if a != a[::-1] and a.count("x") < 5 else None)(some_row(r, 5, 2)), wrong_mirror),
    "mirror.1": (mirrored, ("oxox", "xoox", "ooxx", "xxoo"), ("ooox", "ooxx", "oxxo", "xooo"), ("xoxo", "oxxo", "ooox", "oxox"), lambda r: tuple(some_row(r, 4) for _ in range(4)), wrong_mirror),
    "fold.1": (folds, ("oxxooxxo", "oxooooxx", "xooxxoox", "xoxoxoxo"), ("ooxxxxoo", "xoooooxo", "oxooooxo", "xxooxxoo"), ("xoxxxxox", "xoxxxxoo", "oxoxoxox", "xxooooxx"), draw_folds, wrong_folds),
    "symmetric.1": (pictures, (("oxxxxo", "xoooox", "oxooxo", "ooxxoo"), ("xoooox", "xxooxx", "ooxxoo", "oxooox"), ("xoooox", "oxxxxo", "xxooxx", "ooxxoo"), ("oxooxo", "xooxoo", "ooxxoo", "xoxxox")),
                    (("ooxxoo", "oxxxxo", "xoxxox", "xoooox"), ("xooooo", "oxooxo", "ooxxoo", "oxooxo"), ("oxooxo", "xxooxx", "xoxxox", "oxoxoo"), ("xxooxx", "xoooox", "oxooxo", "ooxxoo")),
                    (("xoxxox", "ooxxoo", "oxxxxo", "oxxxxx"), ("xoooox", "oxooxo", "xoooox", "xxooxx"), ("oxooxo", "oxooxo", "xoxxoo", "ooxxoo"), ("ooxxoo", "xoxxox", "xxooxx", "oxooxo")), draw_pictures, wrong_pictures),
    "notsymmetric.1": (odd_one, ("oxxxxo", "xoooox", "oxoxxo", "ooxxoo"), ("oxooxo", "xxooxo", "ooxxoo"), ("xoooox", "oxxxxo", "ooxxoo", "xooxoo"), draw_odd_one, wrong_odd_one),
    "plotrange.1": (plot_range, (3, 2, 1, 0, 3, 1, 2), (1, 1, 2, 1, 3), (6, 0, 2, 3, 1, 1, 2), draw_range, wrong_range),
    "marks.1": (over_ticks, (3, 4, 2, 5), (2, 3, 1), (4, 5, 0, 2, 3), draw_over_ticks, wrong_over_ticks),
    "marksnext.1": (whole_plot, (3, 2, 1, 4), (2, 1, 3), (5, 3, 2, 0, 4), draw_whole_plot, wrong_whole_plot),
    "over.1": (make_plot, (2, 3, 5, 3, 2, 6, 3, 5), (1, 2, 4, 2, 1), (3, 7, 4, 4, 7, 5, 4, 3), draw_plot, wrong_plot),
    "tally.2": (plot_total, (8, 2, 3, 1, 0, 2), (4, 1, 2, 1, 2), (5, 1, 3, 0, 2, 1), draw_total, wrong_total),
}
