#!/usr/bin/env python3
"""What one problem writer is given, and how it adds its problem (procedure/tasks.md job 5; P, "A skill's problems").

    python3 procedure/problem_brief.py <subject> brief '<skill id>'                 # the writer's brief, as markdown
    python3 procedure/problem_brief.py <subject> add '<skill id>' '<givens json>' '<answer json>' '<why>'   # add one problem

The brief is written by code from what job 5 may see: the skill's definition and those of the skills it
contains and its cases use (skills.json, as procedure/component_brief.py writes them), the component library,
and the skill's problems written so far. `add` judges the writer's answer on the writer's givens by the skill's
rule `result` (procedure/rules.py, which prints only a verdict), refuses the problem unless the verdict is right,
refuses it if a listed wrong method (wrong.py) gives a right answer on it, else appends it to the skill's set.
The writer never opens content/<subject>/procedure/ except wrong.py.
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "procedure"))
import component_brief as CB  # noqa: E402

GOVERNING = [
    ("procedure/P.md", ["every paragraph of \"A skill's problems\""]),
    ("procedure/tasks.md", ["\"The jobs\", job 5"]),
    ("interfaces/README.md", ["\"No textbook questions\"", "\"Aim high\"", "\"When a rule seems to stand in the way\"", "\"Several designs first\"", "\"Components are building blocks, not problems\"", "\"Built to be contained\"", "\"Decoration\"", "\"Spare and abstract\"", "\"The example uses the same tools\""]),
    ("docs/design.md", ["\"How rarely guessing can pass\"", "\"Which problem comes up\""]),
    ("AGENTS.md", ["\"One thing at a time\"", "\"Makers focus; the orchestrator keeps the library\" (you may build new components, or extend this one, whenever your problem needs them)", "\"Would you be proud of it?\""]),
]


def proc(subject):
    return ROOT / "content" / subject / "procedure"


def the_set(subject, sid):
    f = proc(subject) / "problems" / f"{sid}.json"
    return json.loads(f.read_text()) if f.exists() else {"node": sid, "problems": []}


def judge(subject, sid, givens, answer):
    """right / wrong / out for an answer on givens, by the skill's rule `result`; "no rule" where it has none."""
    r = subprocess.run([sys.executable, str(ROOT / "procedure" / "rules.py"), "judge", str(ROOT / "content" / subject),
                        sid, "result", json.dumps(givens), json.dumps(answer)], capture_output=True, text=True)
    return r.stdout.strip() or r.stderr.strip()


def wrong_methods(subject, sid):
    """The skill's listed wrong methods (wrong.py WRONG[sid]): [(name, f)], f(givens) -> its answer, or None."""
    f = proc(subject) / "wrong.py"
    if not f.exists():
        return []
    import importlib.util
    spec = importlib.util.spec_from_file_location(f"wrong_{subject}", f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    out = []
    for w in getattr(m, "WRONG", {}).get(sid, []):
        out.append((w["name"], w["answer"]))
    return out


def brief(subject, sid):
    skills, names, P = CB.load(subject)
    defs = skills["skills"]
    if sid not in defs:
        sys.exit(f"{subject} has no skill {sid!r}")
    d, have = defs[sid], CB.library_index(subject)
    s = the_set(subject, sid)
    out = [f"# Write one problem for one {subject} skill: `{sid}`", "",
           "Your whole job is one problem for this skill, added to its set (procedure/tasks.md job 5). The problem is yours to design, not only its values: what the player starts from, how the givens are shown, which components it brings in and how they are arranged and linked, and what end state passes (P, \"The problem writer is free\"). "
           "Read these first, and write to them:", ""]
    out += [f"- `{p}`: " + "; ".join(ts) for p, ts in GOVERNING]
    out += ["", f"Never open content/{subject}/procedure/ (the collected problems, their solutions and the skill side's tools), "
            f"except content/{subject}/procedure/wrong.py, nor docs/theory/archive/.", "",
            "## The skill", "", CB.definition(subject, sid, d, names, P), ""]
    used = d["contains"] + [c for c in d.get("extras", []) if c not in d["contains"]]
    if used:
        out += ["## The skills it contains, and those some of its problems also use", ""]
        for c in used:
            out += [f"### `{c}`", "", CB.definition(subject, c, defs[c], names, P), ""]
    comp = f"interfaces/src/library/{subject}/{CB.module_name(sid)}.tsx"
    out += ["## Its component", "",
            (f"`{comp}`. Your problem generally uses it, composed with whatever else the problem needs (interfaces/README.md, \"Components are building blocks, not problems\"). Look at givens on it from `interfaces/`: "
             f"`node --import tsx scripts/look.ts {subject} '{sid}' '<givens json>' <out dir>`."
             if sid in have else "None yet in the library: report this and write nothing."), ""]
    out += ["## The problems written so far", ""]
    out += [f"{i}. `{json.dumps(p['givens'], ensure_ascii=False)}`: {p.get('why', '')}" for i, p in enumerate(s["problems"], 1)] or ["None yet."]
    out += ["", "## What you do", "",
            "1. Choose what your problem is for, and design how it is posed: a case no problem shows yet, if any, else one the set shows least, "
            "and the well-known wrong methods of the skill that it must defeat (P, \"It must take the skill to pass\").",
            f"2. Work your problem through on the component, and check your answer with `python3 procedure/rules.py judge "
            f"content/{subject} '{sid}' result '<givens json, by name>' '<answer json>'`: it prints right, wrong or out "
            "(givens the skill doesn't take), and nothing else.",
            f"3. The skill's well-known wrong methods are listed in content/{subject}/procedure/wrong.py, each with its source "
            "(procedure/tasks.md job 6); the add tool refuses a problem one of them passes. A wrong method you reasoned out "
            "yourself is not listed, but your problem may still defeat it.",
            f"4. Add it: `python3 procedure/problem_brief.py {subject} add '{sid}' '<givens json>' '<answer json>' '<why>'`, from the "
            "repository root. `why` says the case it shows and the wrong methods it is there to defeat.",
            "5. Open the screenshot look.ts wrote and look at your problem as the player will see it. Then look at the whole "
            "problem once more, and change it if any part of it isn't something you're proud of.", ""]
    return "\n".join(out)


def add(subject, sid, givens, answer, why):
    g, a = json.loads(givens), json.loads(answer)
    v = judge(subject, sid, g, a)
    if v != "right":
        sys.exit(f"refused: the skill's rule `result` gives {v} on that answer and those givens")
    for name, fn in wrong_methods(subject, sid):
        try:
            w = fn(g)
        except Exception:
            w = None
        # a method that may give any of several answers (wrong.py `Any`) passes if one of them does
        if w is not None and any(judge(subject, sid, g, x) == "right" for x in (w.ways if hasattr(w, "ways") else [w])):
            sys.exit(f"refused: the listed wrong method {name} passes it")
    s = the_set(subject, sid)
    if any(p["givens"] == g for p in s["problems"]):
        sys.exit("refused: the set already has a problem with these givens")
    s["problems"].append({"givens": g, "answer": a, "why": why})
    f = proc(subject) / "problems" / f"{sid}.json"
    f.write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n")
    print(f"added as problem {len(s['problems'])}")


def main(argv):
    if len(argv) >= 3 and argv[1] == "brief" and len(argv) == 3:
        print(brief(argv[0], argv[2]))
    elif len(argv) == 6 and argv[1] == "add":
        add(argv[0], argv[2], argv[3], argv[4], argv[5])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
