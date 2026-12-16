"""Grade 4: symmetry_lines_of_kind's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. A named kind of shape has no coordinates, so a line on it is named by
where it lies, as the solutions name it: "the line through the midpoints of the left and right sides", "the line
through the midpoints of the top and bottom sides", "the first diagonal" (or "a diagonal"), "any line through the
center". A step that tries a line produces [that line, whether it is a line of symmetry]. How many lines of symmetry
a kind has is a whole number, or, where every line through the center is one, "every line through the center".
"""

_CENTER = "every line through the center"

# Where each kind's lines lie, and which of them are lines of symmetry of every shape of that kind.
_LINES = {
    "square": {"midline": True, "diagonal": True},
    "rectangle": {"midline": True, "diagonal": False},
    "rhombus": {"midline": False, "diagonal": True},
    "parallelogram": {"midline": False, "diagonal": False},
    "circle": {"center": True},
}

# How many lines of symmetry every shape of the kind has.
_COUNT = {
    "square": 4, "rectangle": 2, "rhombus": 2, "parallelogram": 0, "circle": _CENTER,
    "equilateral triangle": 3, "isosceles triangle": 1, "scalene triangle": 0,
    "regular pentagon": 5, "regular hexagon": 6, "regular octagon": 8,
}


def _kind(shape):
    return str(shape).strip().lower()


def _where(line):
    """Which of a kind's lines a named line is."""
    s = str(line).lower()
    if "diagonal" in s:
        return "diagonal"
    if "midpoints" in s and ("left and right" in s or "top and bottom" in s):
        return "midline"
    if "through the center" in s or "through the centre" in s:
        return "center"
    raise ValueError(line)


def _test(result, shape):
    if not (isinstance(result, list) and len(result) == 2 and isinstance(result[1], bool)):
        return False
    return _LINES[_kind(shape)][_where(result[0])] is result[1]


def _count(tests):
    yes = [line for line, ok in tests if ok is True]
    if any(_where(line) == "center" for line in yes):
        return _CENTER
    return len(yes)


RULES = {
    "symmetry_lines_of_kind": {
        "result": {
            "words": "how many lines of symmetry every shape of the kind has: a whole number, or, for a kind every line "
                     "through whose center is one, \"every line through the center\"",
            "run": lambda shape: _COUNT[_kind(shape)],
        },
        "test": {
            "words": "a line of the shape, named by where it lies, and whether folding every shape of the kind on it "
                     "makes the two halves match: [the line, true or false]",
            "check": _test,
        },
        "count": {
            "words": "from the lines tried, how many are lines of symmetry: the number of them that are, or \"every "
                     "line through the center\" where any line through the center is one",
            "run": _count,
        },
    },
}
