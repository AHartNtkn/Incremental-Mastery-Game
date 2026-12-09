"""The yes/no lookup job 3 asks the sources through (procedure/tasks.md job 3; CLAUDE.md "Keep out of view what
the work must not depend on").

Job 3 must not see the sources, but three of step 3's rules ask about them:
  asked     "Which steps are skills": does some outside source ask for this skill's result as the whole answer
            of a problem, whether or not that source solves the problem?
  case      "Problems that differ only in what they give": do the sources teach this case's extra step
            separately and set exercises just for it?
  own_right "A skill isn't one problem's quirk": does the subject's material teach this kind of problem in its
            own right?

    python3 procedure/lookup.py questions content/<subject>   write lookup/questions.json from labels.json
    python3 procedure/lookup.py check content/<subject>       check lookup/answers.json against the questions

A question carries only what job 3 wrote: the skill's takes and produces from labels.json, and for a case the
extra step's skill. Someone on the collecting side, who sees the sources (job 1), answers each one in
lookup/answers.json as {question id: true or false} and nothing else; `check` refuses anything else, so no
source material comes back. A question needs no answer where the collected problems already settle it: a skill
some collected problem's solution is labelled with is asked for by an outside source (P step 1 collects only
outside problems and ours, and ours are marked).
"""
import hashlib
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import solutions  # noqa: E402


def qid(kind, *parts):
    return kind + ":" + hashlib.sha256(json.dumps(parts, sort_keys=True).encode()).hexdigest()[:12]


def settled_asked(collected, labels):
    """Skills that a collected outside problem is solved by: asked for by an outside source, no question needed."""
    ours = {f"{p}.{s['id']}" for p, q in collected.items() for s in q.get("solutions") or [] if s.get("ours")}
    return {sk for k, sk in (labels.get("solutions") or {}).items() if k not in ours}


def skill_of(labels, lab):
    """The listed skill a label names: itself, or for a case label "<skill>+<case step>" (labels.json
    method_case_steps), its skill."""
    if lab in (labels.get("skills") or {}):
        return lab
    for sk, cases in (labels.get("method_case_steps") or {}).items():
        if any(lab == f"{sk}+{c}" for c in cases):
            return sk
    return lab


def multi_method_questions(labels):
    """{question: [its methods]} for every question that several skills answer (labels.json method_of)."""
    out = {}
    for sk, q in (labels.get("method_of") or {}).items():
        out.setdefault(q, []).append(sk)
    return {q: sorted(ms) for q, ms in out.items() if len(ms) > 1}


def problems_using(labels):
    """{skill: the collected problems that need it}: those it solves, and those whose solutions use it as a step."""
    out = {}
    for k, sk in (labels.get("solutions") or {}).items():
        out.setdefault(sk, set()).add(k.split(".")[0])
    for k, sk in (labels.get("steps") or {}).items():
        if sk != "base":
            out.setdefault(skill_of(labels, sk), set()).add(k.split(".")[0])
    return out


def questions(collected, divided, labels):
    skills = labels["skills"]
    out = {}
    known = settled_asked(collected, labels)
    multi = multi_method_questions(labels)
    known |= {q for q, ms in multi.items() if set(ms) & known}
    used = {skill_of(labels, v) for v in (labels.get("steps") or {}).values() if v != "base"}
    for sk in sorted(used - known):
        out[qid("asked", sk)] = {"kind": "asked", "skill": sk, **skills[sk]}
    for sk, cases in sorted((labels.get("method_case_steps") or {}).items()):
        for c in cases:
            out[qid("case", sk, c)] = {"kind": "case", "skill": sk, **skills[sk], "extra_step": {"skill": c, **skills[c]}}
    for sk, ps in sorted(problems_using(labels).items()):
        if len(ps) == 1 and sk in skills:
            out[qid("own_right", sk)] = {"kind": "own_right", "skill": sk, **skills[sk]}
    return out


def answers(proc, qs):
    """{question id: bool}, refusing anything but a boolean per asked question."""
    path = proc / "lookup" / "answers.json"
    a = json.loads(path.read_text()) if path.exists() else {}
    bad = [k for k, v in a.items() if k not in qs or not isinstance(v, bool)]
    if bad:
        raise solutions.FormatError("lookup/answers.json holds something other than a yes or no to a question: "
                                    + ", ".join(sorted(bad)))
    return a


def main(argv):
    if len(argv) != 2 or argv[0] not in ("questions", "check"):
        print(__doc__)
        sys.exit(2)
    subject = pathlib.Path(argv[1])
    proc = subject / "procedure"
    collected, divided, labels = solutions.read(subject)
    if labels is None:
        sys.exit("no labels.json yet: step 3 writes the questions from its labels")
    qs = questions(collected, divided, labels)
    if argv[0] == "questions":
        (proc / "lookup").mkdir(exist_ok=True)
        (proc / "lookup" / "questions.json").write_text(json.dumps(qs, indent=1, sort_keys=True, ensure_ascii=False) + "\n")
        print(f"{len(qs)} questions")
    else:
        a = answers(proc, qs)
        print(f"{len(a)} of {len(qs)} questions answered")


if __name__ == "__main__":
    main(sys.argv[1:])
