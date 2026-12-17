"""The skill side's files for P steps 1 to 3, how each is written, and a reader that refuses a malformed one.

    python3 procedure/solutions.py content/<subject>      check every file below and print counts

Every path is under content/<subject>/procedure/.

domain/collect/collected.json   (P step 1; written by job 1, read by jobs 2 and 3; procedure/tasks.md)
    A list, one entry per collected problem: everything job 2 may see, and nothing that says where a problem
    came from.
      id         the problem's id (no dots: ids are joined with dots in labels.json; likewise solution and step ids)
      gives      {name: value}: what the problem gives, as the things themselves (P "A source's story is
                 presentation"); a step works on a given by its name
      asks       what the problem asks for, as the things themselves
      solutions  [{id, ours, text}]: every worked solution of the problem, one per source that prints one, and
                 ours where step 1 has us write one (ours: true). text is the solution as written.

divided/<problem>.<solution>.json   (P step 2; written by job 2)
    One worked solution divided into its steps:
      problem, solution   the ids above
      steps      [{id, works_on, produces, decides?, answers?}], each after the steps it works on; the list's
                 order means nothing beyond that, since steps that don't depend on each other have no order
                   works_on   what the step works on: "given:<name>" for what the problem gives, or the id of
                              an earlier step
                   produces   what it produces, written the way the problem's givens are (numbers, lists, points
                              and so on), never as a sentence (P step 2)
                   inputs     (where a rule applies to the step: procedure/rules.py) {name: value}, the values it
                              works on, each taken from what works_on refers to
                   rule       (where the step's skill has several own rules) the one it uses
                   decides    (only for a step that decides which step comes next or what a step works on) the
                              ids of the later steps it decides
                   answers    (only for a group of steps that together answer another collected problem) that
                              problem's id: the group is this one step
      answer     the ids of the steps whose results are what the problem asks for

labels.json   (P step 3; written by job 3)
      skills     {skill id: {takes, produces}}: the list "Naming the skill each step uses" keeps
      solutions  {"<problem>.<solution>": skill id}: the skill each solution's method is, so the skill the
                 problem belongs to by that solution ("Problems that differ only in what they give",
                 "Different methods and different questions")
      steps      {"<problem>.<solution>.<step>": skill id, "base" or "gather"}: the skill each step uses, or the base,
                 or "gather" for a step that only gathers, counts or puts in the order they fix the results of one
                 skill on several inputs (P step 3, "Different methods and different questions": part of using that
                 skill, no step of its own); otherwise the base
                 ("Where the graph starts"). A step that uses a result several methods produce names the question
                 (method_of), not one of its methods, since it can be done by any of them (P step 4), except inside a
                 method of that same question, where it names the method it uses. A step with
                 `answers` is labelled with the skill of the problem it answers.
      method_of  {skill id: question}: the question each method answers. Skills sharing a question are its
                 methods; P step 4 puts before a skill only the method with the fewest skills before it.
      exclusive_cases  {skill id: [[skill id, skill id]]}: for a skill, pairs of extra steps that problems of one
                 form call for and that no single hard problem can cover together ("Problems that differ only in
                 what they give"). Empty where job 3 judged that one hard problem covers every variation.
      hard_problems  ["<problem>.<solution>"]: solutions of ours that step 1 wrote as hard problems step 4 asked
                 for (P step 1, "Hard problems step 4 asks for"); a form of a skill with one settles what that form
                 needs, so step 4 asks for no other
      result_steps  {"<problem>.<solution>": [step ids]}: where a solution goes on past its skill's result (doing more
                 with it, such as writing it another way), the steps that give the skill's result; elsewhere the
                 solution's answer steps give it. Only those steps and the steps they work on belong to the skill
                 (P step 4, "Only the steps from B's inputs to B's result belong to B")
      forms      {problem id: form id}: problems of one form ("Problems that differ only in what they give")
      solvable   {problem id: [skill ids]}: every skill whose method can solve the problem, where that is more
                 than its collected solutions show (for "Choosing between them is a skill of its own only where
                 other problems of the same form can be solved with just one of them")

lookup/answers.json   the yes/no answers to lookup/questions.json (procedure/lookup.py)

The reader below checks only what the files must be for steps 3 and 4 to run on them: ids that exist, steps that
work on what exists before them, every result used, and every step labelled. Whether a division follows P step 2
is job 2's work, not something a reader can see.
"""
import json
import pathlib
import sys


class FormatError(Exception):
    pass


def read(subject):
    """(collected, divided, labels) for a subject, or FormatError listing every fault."""
    proc = pathlib.Path(subject) / "procedure"
    faults = []
    collected = {p["id"]: p for p in json.loads((proc / "domain/collect/collected.json").read_text())}
    for pid, p in collected.items():
        for x in [pid, *(s["id"] for s in p.get("solutions") or [])]:
            if "." in x:
                faults.append(f"{x}: an id holds a dot, which joins ids in labels.json")
    divided = {}
    for f in sorted((proc / "divided").glob("*.json")):
        d = json.loads(f.read_text())
        key = f"{d.get('problem')}.{d.get('solution')}"
        if f.stem != key:
            faults.append(f"{f.name}: named {f.stem}, holds {key}")
        divided[key] = d
        faults += [f"{key}: {m}" for m in check_divided(d, collected)]
    labels_path = proc / "labels.json"
    labels = json.loads(labels_path.read_text()) if labels_path.exists() else None
    for pid, p in collected.items():
        for s in p.get("solutions") or []:
            if f"{pid}.{s['id']}" not in divided:
                faults.append(f"{pid}.{s['id']}: collected, not divided (P step 2)")
    if labels is not None:
        faults += check_labels(labels, collected, divided)
    if faults:
        raise FormatError("\n".join(faults))
    return collected, divided, labels


def check_divided(d, collected):
    out = []
    p = collected.get(d.get("problem"))
    if p is None:
        return [f"problem {d.get('problem')} is not collected"]
    if d.get("solution") not in {s["id"] for s in p.get("solutions") or []}:
        out.append(f"solution {d.get('solution')} is not one of the problem's")
    seen, used = set(), set()
    steps = d.get("steps") or []
    if not steps:
        out.append("no steps")
    for s in steps:
        sid = s.get("id")
        if not sid or sid in seen or "." in sid:
            out.append(f"step id {sid!r} missing, repeated or holding a dot")
        if "produces" not in s:
            out.append(f"{sid}: records nothing it produces")
        for w in s.get("works_on") or []:
            if w.startswith("given:"):
                if w[6:] not in (p.get("gives") or {}):
                    out.append(f"{sid}: works on {w}, which the problem doesn't give")
            elif w not in seen:
                out.append(f"{sid}: works on {w}, no earlier step")
            used.add(w)
        if s.get("answers") is not None and s["answers"] not in collected:
            out.append(f"{sid}: answers {s['answers']}, not a collected problem")
        seen.add(sid)
    ids = [s.get("id") for s in steps]
    for s in steps:
        for t in s.get("decides") or []:
            if t not in ids or ids.index(t) <= ids.index(s["id"]):
                out.append(f"{s['id']}: decides {t}, no later step")
    answer = d.get("answer") or []
    if not answer:
        out.append("no answer steps")
    for a in answer:
        if a not in seen:
            out.append(f"answer {a} is not a step")
    for s in steps:
        if s["id"] not in used and s["id"] not in answer and not s.get("decides"):
            out.append(f"{s['id']}: its result is used by nothing")
    return out


def check_labels(labels, collected, divided):
    out = []
    skills = labels.get("skills") or {}
    method_of = labels.get("method_of") or {}
    by_q = {}
    for sk, q in method_of.items():
        by_q.setdefault(q, set()).add(sk)
    multi = {q for q, ms in by_q.items() if len(ms) > 1}
    for sk in method_of:
        if sk not in skills:
            out.append(f"method_of: {sk} is not a listed skill")
    for k in divided:
        own = labels.get("solutions", {}).get(k)
        if own not in skills:
            out.append(f"{k}: no skill for its method (labels.json solutions)")
        for s in divided[k]["steps"]:
            lab = labels.get("steps", {}).get(f"{k}.{s['id']}")
            if lab in ("base", "gather") or lab in multi:
                continue
            if lab not in skills:
                out.append(f"{k}.{s['id']}: unlabelled, or labelled with no listed skill")
            elif method_of.get(lab) in multi and method_of.get(lab) != method_of.get(own):
                out.append(f"{k}.{s['id']}: uses {lab}, one of the methods of {method_of[lab]}; "
                           f"a step uses the question, by whichever method (P step 4)")
    for sk, pairs in (labels.get("exclusive_cases") or {}).items():
        for c in [sk, *(x for p in pairs for x in p)]:
            if c not in skills:
                out.append(f"exclusive_cases: {c} is not a listed skill")
    for k, ids in (labels.get("result_steps") or {}).items():
        if k not in divided:
            out.append(f"result_steps: {k} is no divided solution")
            continue
        have = {s["id"] for s in divided[k]["steps"]}
        for x in ids:
            if x not in have:
                out.append(f"result_steps: {k}.{x} is not a step")
    for pid in labels.get("forms") or {}:
        if pid not in collected:
            out.append(f"forms: {pid} is not collected")
    return out


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        sys.exit(2)
    try:
        collected, divided, labels = read(argv[0])
    except FormatError as e:
        print(e, file=sys.stderr)
        sys.exit(1)
    print(f"{len(collected)} collected problems, {len(divided)} divided solutions, "
          f"{'labelled' if labels else 'not labelled yet'}")


if __name__ == "__main__":
    main(sys.argv[1:])


def result_steps(labels, key, d):
    """The steps that give a solution's skill's result: labels.json result_steps where job 3 names them, else the
    solution's answer steps."""
    return list((labels.get("result_steps") or {}).get(key) or d["answer"])


def skill_part(labels, key, d):
    """The ids of the steps that belong to the solution's skill: those that give its result and every step they
    work on (P step 4, "Only the steps from B's inputs to B's result belong to B")."""
    feeds = {s["id"]: [w for w in s.get("works_on") or []] for s in d["steps"]}
    keep, todo = set(), result_steps(labels, key, d)
    while True:
        while todo:
            x = todo.pop()
            if x in feeds and x not in keep:
                keep.add(x)
                todo.extend(feeds[x])
        # a step that only decides what comes next has no result a later step works on: it belongs to the skill
        # where what it decides on is the skill's (P step 3, "Which steps are skills")
        todo = [s["id"] for s in d["steps"] if s.get("decides") and s["id"] not in keep
                and all(w not in feeds or w in keep for w in feeds[s["id"]])]
        if not todo:
            return keep
