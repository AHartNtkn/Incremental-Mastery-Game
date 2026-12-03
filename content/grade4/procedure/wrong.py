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
    such guessing is held off where a problem is posed (several problems of different answers together,
    theory/136) and by the guess-rate gate (G14), not here.
  - A wrong method is listed under every skill whose problems it can pass. Most bugs of a column procedure
    are wrong ways of doing the whole procedure (a child who never carries is doing column addition
    wrongly, and passes every addition with no carry), so they are listed under the procedure, where a
    problem can defeat them.

Sources:
  [BB78]  J. S. Brown and R. R. Burton (1978), Diagnostic models for procedural bugs in basic
          mathematical skills. Cognitive Science 2, 155-192.
  [V90]   K. VanLehn (1990), Mind Bugs: The Origins of Procedural Misconceptions. MIT Press.
  [F92]   K. C. Fuson (1992), Research on whole number addition and subtraction. In D. Grouws (ed.),
          Handbook of Research on Mathematics Teaching and Learning, 243-275.
"""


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


WRONG = {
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
