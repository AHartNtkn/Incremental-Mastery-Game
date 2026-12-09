"""The well-known wrong methods of grade 4's skills (P, "A skill's problems": "It must take the skill to
pass").

WRONG[skill id] lists the wrong ways of doing that skill that the research on children's arithmetic
documents, each with its source. A wrong method is a function from a problem's givens (a dict, keyed and
written as skills.json's `givens` says) to the answer it gives, or None where it gives none. Each skill's
entries are written with its problems, by the job that writes them (procedure/tasks.md job 5). tools/problems.py refuses any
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
"""


class Any:
    """The answers a wrong method gives where it leaves a choice open, each equally likely."""
    def __init__(self, ways):
        self.ways = list(ways)


WRONG = {}
