"""The well-known wrong methods of grade 4's skills (P, "A skill's problems": "It must take the skill to
pass").

WRONG[node] lists the wrong ways of doing that skill that the research on children's arithmetic
documents, each with its source. A wrong method is a function from a problem to the answer it gives: from
the givens (as the family's statement shows them) for a node that is a family, and from the step's inputs
for a node that is one step. It returns None where it gives no answer. tools/problems.py refuses any
problem of the skill on which a listed wrong method reaches a passing answer.

What is listed, and why (our rule):

  - Only methods a source documents as common. A method nobody has seen children use is not listed,
    however plausible.
  - A method that gives the same answer whatever the problem (always "carry", always "<") is guessing,
    not a method this file lists: no single problem of a decision can defeat both constant answers, so
    such guessing is held off by the bound on what a player without the skill passes a posing
    (engine/skillfree.ts posingRate, which the packager checks for every problem), not here.
  - A wrong method is listed under every skill whose problems it can pass. Most bugs of a column procedure
    are wrong ways of doing the whole procedure (a child who never carries is doing column addition
    wrongly, and passes every addition with no carry), so they are listed under the procedure, where a
    problem can defeat them.

Sources:
  [BB78]  J. S. Brown and R. R. Burton (1978), Diagnostic models for procedural bugs in basic
          mathematical skills. Cognitive Science 2, 155-192.
  [V90]   K. VanLehn (1990), Mind Bugs: The Origins of Procedural Misconceptions. MIT Press.
  [HMM95] M. Hegarty, R. E. Mayer and C. A. Monk (1995), Comprehension of arithmetic word problems: a
          comparison of successful and unsuccessful problem solvers. Journal of Educational Psychology 87,
          18-32. Unsuccessful solvers translate directly: they take the numbers in the statement and the
          operation its keyword suggests, without building a model of the situation.
  [F92]   K. C. Fuson (1992), Research on whole number addition and subtraction. In D. Grouws (ed.),
          Handbook of Research on Mathematics Teaching and Learning, 243-275.
"""

import json
from pathlib import Path


def _digits(n):
    return [int(c) for c in str(n)][::-1]


def _columns(xs):
    ds = [_digits(x) for x in xs]
    w = max(len(d) for d in ds)
    return [sum(d[k] for d in ds if k < len(d)) for k in range(w)]


def no_carry(xs):
    """Each column's sum written as its ones digit, the carry dropped [BB78, V90]."""
    return int("".join(str(c % 10) for c in reversed(_columns(xs))))


def whole_column_sums(xs):
    """Each column's whole sum written below it, nothing carried: 58 + 67 = 1115 [BB78]."""
    return int("".join(str(c) for c in reversed(_columns(xs))))


class Any:
    """The answers a wrong method gives where it leaves a choice open, each equally likely."""
    def __init__(self, ways):
        self.ways = list(ways)


# numbers a story may write as words ("twice", "three times as many"): ../number_words.json
_WORDS = json.loads((Path(__file__).resolve().parent.parent / "number_words.json").read_text())["words"]


def _story_numbers(v):
    """The numbers written in a story's clauses, as numerals or words, in the order they appear; the text
    with every number word written as its numeral, lower case."""
    import re
    text = " ".join(x["text"] for x in v if isinstance(x, dict) and "text" in x).lower()
    text = re.sub(r"[a-z]+", lambda m: str(_WORDS.get(m.group(0), m.group(0))), text)
    return [int(m.replace(",", "")) for m in re.findall(r"\d[\d,]*", text)], text


def keyword_times(v):
    """Direct translation [HMM95]: "times" in the statement means multiply the numbers it shows."""
    nums, text = _story_numbers(v)
    return ["×", *nums] if "times" in text and nums else None


def keyword_times_pair(v):
    """Direct translation [HMM95] where more numbers are shown than the operation takes: the number of the
    keyword phrase ("4 times as many", "twice as long"), or of the first "times" where there is no such phrase,
    multiplied by one of the other numbers shown, taken at random."""
    import re
    nums, text = _story_numbers(v)
    m = (re.search(r"(\d[\d,]*)\s+(?:times\s+)?as\s+(?:many|much|long|tall|high|heavy|far|wide|old|big)\b", text)
         or re.search(r"(\d[\d,]*)\s+times", text))
    if not m:
        return None
    k = int(m.group(1).replace(",", ""))
    others = [x for x in dict.fromkeys(nums) if x != k]
    return Any(["×", k, x] for x in others) if others else None


WRONG = {
    "rel.times_as_many": [
        {"name": "multiplying the numbers shown because the statement says \"times\"", "source": "[HMM95]",
         "answer": keyword_times},
        {"name": "the number before \"times\" multiplied by another number shown, taken at random", "source": "[HMM95]",
         "answer": keyword_times_pair},
    ],
    "add.fact": [
        {"name": "counting on from the first number, counted with it", "source": "[F92]",
         "answer": lambda v: v[0] + v[1] - 1},
        {"name": "multiplying instead", "source": "[F92]",
         "answer": lambda v: v[0] * v[1]},
    ],
    "add_multi": [
        {"name": "never carrying", "source": "[BB78], [V90]",
         "answer": lambda g: no_carry([g["a"], g["b"]])},
        {"name": "writing each column's whole sum", "source": "[BB78]",
         "answer": lambda g: whole_column_sums([g["a"], g["b"]])},
    ],
}
