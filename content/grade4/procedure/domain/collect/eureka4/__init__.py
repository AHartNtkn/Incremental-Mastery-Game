"""Eureka Math (A Story of Units) grade 4, Teacher Edition, modules 1-7 (P step 1). Great Minds, 2015; free download,
CC BY-NC-SA 4.0 for non-commercial use. Each module's problems are in m<k>.py (a large module in m<k>a.py, m<k>b.py); this file holds what they share.

One call per problem the edition solves in full: W(ref, form, solution, kind="worked", **givens).

ref       "M<k> L<n> <part>": CD P<j> for the Concept Development's Problem j (and what follows it, such as
          "CD P4 4 tens" for a repeat the text works), AP for the Application Problem, PS <item> for the sample
          student Problem Set the lesson prints, and so on, with enough to find the place again.
kind      "worked" where the teaching text works the problem (Concept Development); "solved" where the edition
          prints a solution or sample student work for a problem it sets (Application Problem, sample Problem Set).
solution  the solution as the edition shows it (where it shows more than one method, a list of them, each a
          complete solution, in the order the edition shows them), one entry per line it writes, over the things themselves: the
          values, figures and relations it works on, with the story's people and objects left out (P "A source's
          story is presentation") and in our own words where the edition's are not needed. Nothing is added
          that the edition does not show, and nothing it shows is left out.
givens    what the problem gives, by name, as in forms.py.

Only problems with a full solution are collected here: where the edition shows only an answer, the problem is
not collected.
"""
PROBLEMS = []


def make(module):
    def W(ref, form, solution, kind="worked", **givens):
        assert ref.startswith(f"M{module} "), ref
        assert kind in ("worked", "solved"), kind
        methods = solution if solution and isinstance(solution[0], list) else [solution]
        assert all(m and all(isinstance(x, str) and x for x in m) for m in methods), ref
        solution = [list(m) for m in methods] if len(methods) > 1 else list(solution)
        PROBLEMS.append({"source": "EM4", "ref": ref, "form": form, "kind": kind, "givens": givens,
                         "solution": solution})
    return W
