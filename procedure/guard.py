"""Refuse to build a skill graph whose units were not produced by procedure P.

Every DAG builder calls require_procedure_p(<subject dir>) before doing
anything (decision 2026-11-25: skills come only from procedure P; done means
the governing procedure produced the work). It prints the findings of
check.py and exits 1 when the subject is not compliant.

Why this check exists ("Adding a step to the work", CLAUDE.md):
  1. Failure: the same as check.py's (a hand-written unit list accepted as the skills).
  2. Why it isn't prevented instead: it is the prevention for builders: a DAG builder cannot
     run without check.py running first.
  3. Cost: one call per build.
  4. Removal test: removed together with check.py.
"""
import os, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from check import Checker  # noqa: E402


def require_procedure_p(subject):
    errs = Checker(subject, published=False).run()   # the DAG about to be rebuilt is not an input
    if errs:
        print(f"Refusing to build {subject}: its units were not produced by procedure P "
              f"(decision 2026-11-25; the procedure README (removed 2026-12-07; see git history)). {len(errs)} findings:", file=sys.stderr)
        for e in errs:
            print("  -", e, file=sys.stderr)
        sys.exit(1)
