"""Trials of walkthrough text for comparing fractions, made by the engine in procedure/chr/explain.py. The skills that are
in the game are in content/grade4/methods/lessons.py.
"""
import sys
from fractions import Fraction
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "procedure"))
from chr.explain import explain   # noqa: E402

PROGRAM = (ROOT / "content/grade4/methods/program.chr").read_text()


def digits(**numbers):
    return [s for n, v in numbers.items() for s in [*(((n, i), int(c)) for i, c in enumerate(str(v)[::-1])), ((n, len(str(v))), "_")]]


# ---- digits: a digit counts ones, tens, hundreds ------------------------------------------------------------------------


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

def compare(a, b, c, d, program=PROGRAM):
    return program, ("comparefractions", ("A", "B", "C", "D", ("r", 0))), digits(A=a, B=b, C=c, D=d), {"A": Fraction(1, b), "C": Fraction(1, d)}, FRACTIONS

if __name__ == "__main__":
    for title, job in [("3/4 and 5/7", compare(3, 4, 5, 7)), ("3/4 and 2/5", compare(3, 4, 2, 5)),
                       ("3/4 and 5/7, with a wrong step put into the program", compare(3, 4, 5, 7, PROGRAM.replace("multiply(C, B, F), compare(E, F, r)", "multiply(C, D, F), compare(E, F, r)")))]:
        print(f"\n{title}")
        try:
            for k, text in enumerate(explain(*job), 1):
                print(k, text)
        except (ValueError, KeyError) as e:
            print("refused:", type(e).__name__, e)
