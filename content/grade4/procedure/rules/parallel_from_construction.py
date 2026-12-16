"""Grade 4: parallel_from_construction's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

The lines are given as the problems give them: each a string that starts with the line's name and, where the line
was drawn perpendicular to another, ends "perpendicular to <name>". A line is its name, as written; a pair of
parallel lines and why is [[one line, the other], a line perpendicular to both]. The skill's one step is its whole
solution, so it has only its result.
"""
import re as _re


def _drawn(lines):
    """{line: [lines it was drawn perpendicular to, or that were drawn perpendicular to it]}."""
    near = {}
    for s in lines:
        name = s.split()[0].rstrip(",")
        near.setdefault(name, set())
        m = _re.search(r"perpendicular to (\S+)\s*$", s)
        if m:
            near[name].add(m[1])
            near.setdefault(m[1], set()).add(name)
    return near


def _directions(lines):
    """{line: (group, 0 or 1)}: lines in one group with the same number run the same way, with different numbers
    cross at right angles (two lines perpendicular to one line are parallel)."""
    near, out = _drawn(lines), {}
    for start in near:
        if start in out:
            continue
        out[start], todo = (start, 0), [start]
        while todo:
            x = todo.pop()
            for y in near[x]:
                if y not in out:
                    out[y] = (start, 1 - out[x][1])
                    todo.append(y)
                elif out[y][1] == out[x][1]:
                    raise ValueError("a line drawn perpendicular to a line parallel to it")
    return out


def _check(result, lines):
    d = _directions(lines)
    want = {frozenset((x, y)) for x in d for y in d if x < y and d[x] == d[y]}
    got = set()
    for pair, why in result:
        x, y = pair
        if x == y or d.get(x) != d.get(y) or x not in d:
            return False
        if why not in d or d[why][0] != d[x][0] or d[why][1] == d[x][1]:
            return False
        got.add(frozenset((x, y)))
    return got == want and len(got) == len(result)


RULES = {
    "parallel_from_construction": {
        "result": {
            "words": "every pair of the lines that are parallel, each pair once, and why: a line both are "
                     "perpendicular to (two lines perpendicular to one line are parallel, and a line perpendicular to "
                     "one of two parallel lines is perpendicular to the other)",
            "check": _check,
        },
    },
}
