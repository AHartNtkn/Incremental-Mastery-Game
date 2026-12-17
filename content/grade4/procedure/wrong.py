"""The well-known wrong methods of grade 4's skills (P, "A skill's problems": "It must take the skill to
pass").

WRONG[skill id] lists the wrong ways of doing that skill that the research on children's arithmetic
documents, each with its source. A wrong method is a function from a problem's givens (a dict, keyed and
written as skills.json's `givens` says) to the answer it gives, or None where it gives none. Each skill's
entries are written by the job that finds its wrong methods (procedure/tasks.md job 6). procedure/problem_brief.py `add` refuses any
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
  [F92]   K. C. Fuson (1992), Research on whole number addition and subtraction. In D. Grouws (ed.),
          Handbook of Research on Mathematics Teaching and Learning, 243-275.
  [LTT04] E. Levenson, D. Tirosh and P. Tsamir (2004), Elementary school students' use of
          mathematically-based and practically-based explanations: The case of multiplication.
          Proceedings of the 28th Conference of the International Group for the Psychology of
          Mathematics Education (PME28), vol. 3, 241-248.
          https://emis.univie.ac.at/proceedings/PME28/RR/RR026_Levenson.pdf
  [D19]   A. Downton, J. Russo and S. Hopkins (2019), The case of disappearing and reappearing zeros:
          A disconnection between procedural knowledge and conceptual understanding. Proceedings of
          the 42nd annual conference of the Mathematics Education Research Group of Australasia
          (MERGA), 236-243. https://files.eric.ed.gov/fulltext/ED604504.pdf
  [N20]   S. Rose (2020), A closer focus: Common misconceptions in maths. NFER, 28 August 2020.
          https://www.nfer.ac.uk/assessment-hub/a-closer-focus-common-misconceptions-in-maths/
  [S15]   M. Soltanlou, S. Pixner and H.-C. Nuerk (2015), Contribution of working memory in
          multiplication fact network in children may shift from verbal to visuo-spatial: a
          longitudinal investigation. Frontiers in Psychology 6, 1062 (operand-related errors).
"""


class Any:
    """The answers a wrong method gives where it leaves a choice open, each equally likely."""
    def __init__(self, ways):
        self.ways = list(ways)


WRONG = {}


def _round_digit(n):
    """d for n = d * 10^k (one nonzero digit then k >= 1 zeros); None for any other n."""
    t = str(n)
    return int(t[0]) if len(t) > 1 and t[0] != "0" and set(t[1:]) == {"0"} else None


def _zero_is_nothing(g):
    # [LTT04]: "3 times 0 (or 0 times 3) equals 3": the zero factor changes nothing.
    if g["b"] == 0:
        return g["a"]
    if g["a"] == 0:
        return g["b"]
    return None


def _zeros_ignored(g):
    # [D19] p. 237, [N20] §1: a factor written as a digit at a place is read as that digit alone.
    f = lambda n: _round_digit(n) or n
    return f(g["a"]) * f(g["b"])


def _operand_table_error(g):
    # [S15]: the answer is in an operand's table, here one step off: 7 x 4 -> 24 (= 6 x 4).
    a, b = g["a"], g["b"]
    if not (2 <= a <= 9 and 2 <= b <= 9):
        return None
    return Any(sorted({a * (b - 1), a * (b + 1), (a - 1) * b, (a + 1) * b}))


WRONG["multiply"] = [
    {"name": "zero is nothing: a number times 0 stays the number",
     "source": "[LTT04] results on 3 x 0: 'all (except for one) of the younger students, who answered "
               "incorrectly, claimed that 3 times 0 (or 0 times 3) equals 3'",
     "answer": _zero_is_nothing},
    {"name": "the zeros are ignored: a digit at a place is multiplied as the bare digit",
     "source": "[D19] literature review: 'many students appear to ignore the zeros'; [N20] §1: pupils treated "
               "the tens digit 'as if it were in the ones column'",
     "answer": _zeros_ignored},
    {"name": "a fact answered from a neighbouring fact (answer in an operand's table)",
     "source": "[S15]: 'an operand-related error is when a participant responds with 24 when "
               "presented with the problem 7 x 4'",
     "answer": _operand_table_error},
]
