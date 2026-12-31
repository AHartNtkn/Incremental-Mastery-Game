"""Walkthrough text made from a trace of a subject's CHR program.

Every number or digit counts some unit. The givens' units are declared, and one entry for each kind of step says what it
does to the units and how to put it in words. The engine carries the units along the trace, and refuses a step that puts
together two counts of different units. The engine knows nothing about the subject.
"""
import json
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "procedure"))
from chr.language import parse   # noqa: E402
from chr.run import Board        # noqa: E402

PROGRAM = (ROOT / "content/grade4/methods/program.chr").read_text()


# ---- the engine -------------------------------------------------------------------------------------------------------

class Step:
    """One mark of a trace, as an entry sees it."""
    def __init__(self, b, unit, args, asker):
        self.b, self.unit, self.args, self.asker = b, unit, args, asker

    def value(self, k):
        a = self.args[k]
        if type(a) is tuple and (a in self.b.signs or a not in self.b.lines):
            return self.b.known(a)
        line = self.b.lines.get(a)
        return a if line is None else int("".join(str(line[i]) for i in sorted(line, reverse=True) if line[i] != "_"))

    def of(self, k):
        return self.unit.get(self.args[k])

    def gives(self, k, unit):
        """Argument k counts this unit. If its unit is known already, the two have to agree."""
        a = self.args[k]
        if type(a) is int:
            return
        if self.unit.setdefault(a, unit) != unit and self.value(k):
            raise ValueError(f"{self.value(k)} would count {unit}, and counts {self.unit[a]}")

    def alike(self, j, k):
        """The two have to count the same unit."""
        if self.of(j) != self.of(k):
            raise ValueError(f"{self.value(j)} counts {self.of(j)}, and {self.value(k)} counts {self.of(k)}")


def explain(program, start, signs, unit, entries):
    """Yields the text of each step. An entry is found by the step's name, or by who asked for it and its name. An entry
    marked whole is not looked into: it is a skill the player has."""
    b = Board(parse(program))
    b.run([start, ("right", (0,))], signs)
    kids = defaultdict(list)
    for (par, piece, child), wrote in zip(b.links, b.wrote):
        if child is not None:
            kids[par[0]].append(child)
        elif b.pieces[piece][0] == "rule":              # a rule can also write in a square itself
            kids[par[0]].append(("write", (wrote,)))
    def visit(m):
        said, after = [], []
        for k in kids[m]:
            name, args = b.marks[k] if type(k) is int else k
            e = entries.get((b.marks[m][0], name)) or entries.get(name)
            if e:
                text = e["say"](Step(b, unit, args, b.marks[m]))
                if text:
                    said.append(text)
            if type(k) is int and not (e and e.get("whole")):
                after.append(k)
        if said:
            yield said if type(said[0]) is dict else " ".join(said)
        for k in after:
            yield from visit(k)
    yield from visit(0)


def digits(**numbers):
    return [s for n, v in numbers.items() for s in [*(((n, i), int(c)) for i, c in enumerate(str(v)[::-1])), ((n, len(str(v))), "_")]]


# ---- digits: a digit counts ones, tens, hundreds ------------------------------------------------------------------------

PLACE = {1: "one", 10: "ten", 100: "hundred", 1000: "thousand", 10000: "ten thousand", 100000: "hundred thousand"}
TOP, LOW = {"C"}, {"R"}

def some(v, u):
    return f"{v} {PLACE[u]}{'' if v == 1 else 's'}"

def put(s, *ks):
    out = []
    for k in ks:
        a, v = s.args[k], s.value(k)
        if a[0] in LOW or a[0] in TOP and v:
            out.append(f"Write {v} {'below the line' if a[0] in LOW else 'on top'}, with the {PLACE[s.of(k)]}s.")
    return out

def times(s):
    u, all_ = s.of(0), 10 * s.value(2) + s.value(3)
    s.gives(2, 10 * u), s.gives(3, u)
    return f"{s.value(1)} times {some(s.value(0), u)} is {some(all_, u)}" + (f": {some(s.value(2), 10 * u)} and {some(s.value(3), u)}." if s.value(2) else ".")

def plus(s):
    u = s.of(0)
    s.gives(1, u), s.gives(2, 10 * u), s.gives(3, u)
    top = " on top" if s.args[1][0] in TOP else ""
    say = [f"Add the {s.value(1)}{top} to the {s.value(0)}: {some(10 * s.value(2) + s.value(3), u)}."] if s.value(1) else []
    return " ".join(say + put(s, 3))

def same(s):
    s.gives(1, s.of(0))
    return " ".join([f"Only the {s.value(0)} on top is left.", *put(s, 1)]) if s.args[0][0] in TOP else ""

# The same steps as a lesson walks them: which squares each opens, and what to do there, with the results left to the player.
# k is a square on top, a a digit of the number, c the multiplier, p the squares a product is worked out in, r below the line.

def square(a):
    return {"X": "a", "Y": "c", "C": "k", "K": "k", "R": "r", "Z": "r"}[a[0]] + str(a[1])

def walk_times(s):
    u, (t, o) = s.of(0), (s.value(2), s.value(3))
    s.gives(2, 10 * u), s.gives(3, u)
    x, y, col = s.value(0), s.value(1), s.args[0][1]
    return dict(does=f"{y} times {some(x, u)}.", unit=u, col=col, look=[square(s.args[0]), "c0"], side=f"{y}×{x}",
                open=[["p0", str(o)], *([["p1", str(t)]] if t else [])], say=f"Write how many {PLACE[u]}s in the squares underneath.")

def walk_plus(s):
    u = s.of(0)
    s.gives(1, u), s.gives(2, 10 * u), s.gives(3, u)
    return dict(adds=s.value(1), top=s.args[1][0] in TOP and square(s.args[1]), unit=u,
                puts=[[square(a), str(s.value(3))] for a in [s.args[3]] if a[0] in LOW or a[0] in TOP and s.value(3)])

def walk_same(s):
    s.gives(1, s.of(0))
    if s.args[0][0] in TOP:
        return dict(last=1, open=[[square(s.args[1]), str(s.value(1))]], look=[square(s.args[0])], col=s.args[1][1],
                    say=f"Only the {some(s.value(0), s.of(0))} on top {'is' if s.value(0) == 1 else 'are'} left. Write {'it' if s.value(0) == 1 else 'them'} below the line.")

WALK = {"times": dict(say=walk_times), "plus": dict(say=walk_plus), "same": dict(say=walk_same)}

def walk(x, y):
    """A lesson's steps. A product has squares of its own only when there is something to add to it."""
    out = []
    for said in explain(*multiply(x, y)[:4], WALK):
        if said[0].get("last"):
            out.append({k: said[0][k] for k in ("open", "look", "col", "say")})
            continue
        t, low, high = said
        u, opens = t["unit"], low["puts"] + high["puts"]
        where = f"{PLACE[u].capitalize()}s below the line, {PLACE[10 * u]}s on top." if high["puts"] else f"Write the {PLACE[u]}s below the line."
        if low["adds"]:
            out.append(dict(open=t["open"], look=t["look"], col=t["col"], side=t["side"], fresh=1, say=f"{t['does']} {t['say']}"))
            out.append(dict(open=opens, look=["p0", "p1", low["top"]], col=t["col"], side=t["side"], say=f"Add the {some(low['adds'], u)} on top. {where}"))
        else:
            out.append(dict(open=opens, look=t["look"], col=t["col"], say=f"{t['does']} {where}"))
    return out

def add_filled(s):
    s.gives(1, s.of(0))
    if s.value(0) != "_":
        return dict(digit=s.value(0), square=square(s.args[0]))

def add_plus(s):
    """The first adds what is on top to the lower digit, the second adds the upper digit to that."""
    u = s.of(0)
    s.gives(1, u), s.gives(2, 10 * u), s.gives(3, u)
    out = dict(unit=u)
    if s.args[1][0] == "K" and s.value(1):
        out.update(top=s.value(1), square=square(s.args[1]))
    if s.args[3][0] == "Z":
        out.update(low=[square(s.args[3]), str(s.value(3))], col=s.args[3][1])
    return out

def add_either(s):
    s.gives(1, s.of(0)), s.gives(2, s.of(0))
    return dict(high=[square(s.args[2]), str(s.value(2))]) if s.value(2) else dict()

def add_write(s):
    a, (_, (_, _, K, _, i)) = s.args[0], s.asker
    if a[0] == "Z" and s.value(0) != "_":
        return dict(last=[square(a), str(s.value(0))], unit=s.unit[K, i], look=square((K, i)), col=i)

ADD = {"filled": dict(say=add_filled), "plus": dict(say=add_plus), "either": dict(say=add_either), "write": dict(say=add_write)}

def walk_add(x, y):
    signs = digits(X=x, Y=y) + [(("K", 0), 0)]
    unit = {**{(n, i): 10 ** i for n in "XY" for i in range(9)}, ("K", 0): 1}
    out = []
    for said in explain(PROGRAM, ("sum", ("X", "Y", "K", "Z", 0)), signs, unit, ADD):
        e = {k: v for s in said for k, v in s.items() if k not in ("digit", "square")}
        u, look = e["unit"], [s["square"] for s in said if "square" in s]
        if "last" in e:
            out.append(dict(open=[e["last"]], look=[e["look"]], col=e["col"], say=f"Only the {some(int(e['last'][1]), u)} on top is left. Write it below the line."))
            continue
        given = [some(s["digit"], u) for s in said if "digit" in s][::-1]          # the lower digit comes first
        what = ([f"the {some(e['top'], u)} on top"] if "top" in e else []) + given
        where = f"{PLACE[u].capitalize()}s below the line, {PLACE[10 * u]}s on top." if "high" in e else f"Write the {PLACE[u]}s below the line."
        say = f"Only {what[0]} here." if len(what) == 1 else f"Add {', '.join(what[:-1])} and {what[-1]}."
        out.append(dict(open=[e["low"], *([e["high"]] if "high" in e else [])], look=look, col=e["col"], say=f"{say} {where}"))
    return out

DIGITS = {"times": dict(say=times), "plus": dict(say=plus), "same": dict(say=same)}


# ---- fractions: a top counts parts, and the bottom says how many of them make a whole -----------------------------------

PART = {2: "half", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth", 9: "ninth", 10: "tenth", 28: "twenty-eighth", 49: "forty-ninth"}

def parts(v, u):
    n = PART[u.denominator]
    return f"{v} {n if v == 1 else 'halves' if n == 'half' else n + 's'}"

def look(s):
    """Tops of different parts compare only how many, and bottoms compare how big: the more parts in a whole, the smaller."""
    r, x, y = s.value(2), s.value(0), s.value(1)
    if s.of(0) is None:
        return "" if r == "=" else f"A {PART[x]} is {'bigger' if r == '<' else 'smaller'} than a {PART[y]}."
    return f"{parts(x, s.of(0))} and {parts(y, s.of(1))}: the first has {dict(zip('<=>', ('fewer', 'as many', 'more')))[r]} parts."

def decide(s):
    """How many settles it once both count the same parts."""
    s.alike(0, 1)
    r = s.value(2)
    return f"Now both count {parts(2, s.of(0))[2:]}: {s.value(0)} is {dict(zip('<=>', ('less than', 'the same as', 'more than')))[r]} {s.value(1)}, so {dict(zip('<=>', ('the second is bigger', 'they are the same', 'the first is bigger')))[r]}."

def judge(s):
    return f"More parts and bigger parts both count for the same one, so the {'first' if s.value(2) == '>' else 'second'} is bigger."

def recount(s):
    """Cutting every part into n makes n times as many, each n times smaller."""
    u, n = s.of(0), s.value(1)
    s.gives(2, u / n)
    return f"Cut each {PART[u.denominator]} into {n}: {parts(s.value(0), u)} is {parts(s.value(2), u / n)}."

FRACTIONS = {"compare": dict(say=look, whole=1), ("settle", "compare"): dict(say=decide, whole=1), "judge": dict(say=judge), ("settle", "multiply"): dict(say=recount, whole=1)}


# ---- trying it ----------------------------------------------------------------------------------------------------------

def multiply(x, y):
    signs = digits(X=x) + [(("C", 0), 0)]
    return PROGRAM, ("along", ("X", y, "C", "R", 0, 0)), signs, {**{("X", i): 10 ** i for i in range(9)}, ("C", 0): 1}, DIGITS

def compare(a, b, c, d, program=PROGRAM):
    return program, ("comparefractions", ("A", "B", "C", "D", ("r", 0))), digits(A=a, B=b, C=c, D=d), {"A": Fraction(1, b), "C": Fraction(1, d)}, FRACTIONS

if __name__ == "__main__":
    if sys.argv[1:]:                                    # python3 annotate.py 283×6 386+57: the walks for multiply.html and lesson.html
        print(json.dumps({q: walk_add(*map(int, q.split("+"))) if "+" in q else walk(*map(int, q.split("×"))) for q in sys.argv[1:]}, ensure_ascii=False, separators=(",", ":")))
        sys.exit()
    for title, job in [("283 × 6", multiply(283, 6)), ("4070 × 8", multiply(4070, 8)), ("3/4 and 5/7", compare(3, 4, 5, 7)), ("3/4 and 2/5", compare(3, 4, 2, 5)),
                       ("3/4 and 5/7, with a wrong step put into the program", compare(3, 4, 5, 7, PROGRAM.replace("multiply(C, B, F), compare(E, F, r)", "multiply(C, D, F), compare(E, F, r)")))]:
        print(f"\n{title}")
        try:
            for k, text in enumerate(explain(*job), 1):
                print(k, text)
        except (ValueError, KeyError) as e:
            print("refused:", type(e).__name__, e)
