"""Refuse to build a skill graph whose units were not produced by procedure P.

Every DAG builder calls require_procedure_p(<subject dir>) before doing
anything (decision 2026-11-25: skills come only from procedure P; done means
the governing procedure produced the work). It prints the findings of
check.py and exits 1 when the subject is not compliant.

Since note 66 it also refuses when any stage of the subject's pipeline that
has a tool is not current in its ledger: an output edited by hand, written
outside procedure/pipeline.py, or made from inputs that have since changed.
"""
import os, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from check import Checker  # noqa: E402
import verify  # noqa: E402


def provenance_findings(subject):
    name = pathlib.Path(subject).resolve().name
    if not (pathlib.Path(subject) / "procedure" / "pipeline.json").exists():
        return [f"Provenance: {subject} has no procedure/pipeline.json (note 66)"]
    _, spec = verify.pipeline(name)
    led = verify.ledger(name)
    out = []
    stages = spec["stages"]
    caller = os.environ.get("PIPELINE_STAGE")      # set by pipeline.py run for the stage being run
    ids = [st["id"] for st in stages]
    if caller in ids:                              # a stage needs the stages before it, not itself
        stages = stages[:ids.index(caller)]
    for st in stages:
        if st.get("run"):
            state, files = verify.stage_state(name, st, led)
            if state != "current":
                out.append(f"Provenance: stage {st['id']} is {state} {files[:3]}; "
                           f"run python3 procedure/pipeline.py run {name} {st['id']} (note 66)")
    return out


def require_procedure_p(subject):
    errs = Checker(subject).run() + provenance_findings(subject)
    if errs:
        print(f"Refusing to build {subject}: its units were not produced by procedure P "
              f"(decision 2026-11-25; procedure/README.md). {len(errs)} findings:", file=sys.stderr)
        for e in errs:
            print("  -", e, file=sys.stderr)
        sys.exit(1)
