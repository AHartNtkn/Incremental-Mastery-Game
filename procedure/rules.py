"""Each skill's step rules, checked against every collected step that uses the skill (P step 3, "Each step's rule";
P step 2: a step's result is written as values, the way the problem's givens are).

    python3 procedure/rules.py check content/<subject> [skill ...]     every step of those skills (default: all)
    python3 procedure/rules.py todo content/<subject>                   skills with no rules yet, most steps first
    python3 procedure/rules.py past content/<subject>                   solutions that may go on past their skill's result
    python3 procedure/rules.py judge content/<subject> <skill> <rule> '<inputs json>' '<result json>'   right / wrong

A subject's rules are in content/<subject>/procedure/rules/<skill>.py, one file per skill, written by job 3
(procedure/tasks.md), each holding

    RULES = {skill id: {rule name: {"words": ..., "run": f, "same": g?}}}

  words   the rule in plain words, as the making side reads it (procedure/tasks.md, "What passes between the two
          groups"): what the step produces from what it works on, with no value or wording from a collected problem
  run     f(**inputs) -> the step's result, for any values the skill takes. Where several results are right, the
          rule gives "check" instead: check(result, **inputs) -> True or False
  same    g(value) -> a form in which two right results are equal (order that doesn't matter, and so on); default:
          the value itself
  takes   t(**inputs) -> True where the skill takes these values (its definition's takes), on a rule `result` whose
          skill takes less than the other methods of its question. Only picking among methods reads it: where several
          methods produce a result a skill uses, a method counts only on values it takes (procedure/dag.py). A step
          labelled with the question is still checked by the result rule alone

Every skill has a rule named "result": what the skill produces from its givens, by name (the definition's
givens). A step that uses the skill whole, in some other skill's solution, is checked by it, and so is each of the
skill's own solutions: its result steps' values (labels.json result_steps, else its answer steps), together, are
the result on the problem's givens. Each other rule is
one kind of the skill's own steps. A step in one of the skill's own solutions uses the skill's one own rule, or the
rule its `rule` field names where the skill has several.

A step a rule applies to records the values it works on as `inputs`: {name: value}, each taken from what its
`works_on` refers to (procedure/solutions.py). Only what each step works on orders steps; nothing here reads the
order a solution lists its steps in.
"""
import importlib.util
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import solutions  # noqa: E402


def load(subject):
    out = {}
    for f in sorted((pathlib.Path(subject) / "procedure" / "rules").glob("*.py")):
        spec = importlib.util.spec_from_file_location(f"rules_{f.stem}", f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        for sk, rs in m.RULES.items():
            if sk in out:
                raise ValueError(f"{f.name}: rules for {sk} are already in another file")
            out[sk] = rs
    return out


def canon(v):
    return json.dumps(v, sort_keys=True)


def verdict(rule, inputs, result):
    """"right" or "wrong" for one act of a rule; "out" where the inputs aren't ones the rule takes."""
    same = rule.get("same", lambda x: x)
    try:
        if "check" in rule:
            return "right" if rule["check"](result, **inputs) else "wrong"
        return "right" if canon(same(rule["run"](**inputs))) == canon(same(result)) else "wrong"
    except Exception:  # a rule that can't take these values gives no verdict on them
        return "out"


def rule_of(rules, labels, key, sk, step=None):
    """The name of the rule a step labelled sk uses, in solution key."""
    named = (step or {}).get("rule")
    if named:
        return named
    if labels["solutions"][key.rsplit(".", 1)[0]] == sk:
        own = [r for r in rules.get(sk, {}) if r != "result"]
        if len(own) == 1:
            return own[0]
        if own:
            return None  # several own rules and none named
    return "result"


def check(subject, only=None):
    """[(where, what)] for every step a rule disagrees with, or can't be applied to."""
    subject = pathlib.Path(subject)
    rules = load(subject)
    collected, divided, labels = solutions.read(subject)
    gives = {pid: p.get("gives") or {} for pid, p in collected.items()}
    bad, seen = [], {}
    for k, d in sorted(divided.items()):
        vals = {s["id"]: s["produces"] for s in d["steps"]}
        for s in d["steps"]:
            key = f"{k}.{s['id']}"
            sk = labels["steps"][key]
            if sk in ("base", "gather") or (only and sk not in only) or sk not in rules:
                continue
            seen[sk] = seen.get(sk, 0) + 1
            name = rule_of(rules, labels, key, sk, s)
            if name is None or name not in rules[sk]:
                bad.append((key, f"{sk}: no rule {name!r}" if name else f"{sk} has several own rules; the step's `rule` names none"))
            elif "inputs" not in s:
                bad.append((key, f"{sk}.{name}: the step records no inputs"))
            else:
                v = verdict(rules[sk][name], s["inputs"], s["produces"])
                if v != "right":
                    bad.append((key, f"{sk}.{name} gives {v} on inputs {canon(s['inputs'])} and result {canon(s['produces'])}"))
        sk = labels["solutions"][k]
        if sk in rules and (not only or sk in only):
            res = rules[sk].get("result")
            ans = [vals[a] for a in solutions.result_steps(labels, k, d)]
            if res is None:
                bad.append((k, f"{sk}: no rule 'result'"))
            elif verdict(res, gives[d["problem"]], ans if len(ans) > 1 else ans[0]) != "right":
                bad.append((k, f"{sk}.result: the result steps' values aren't the result on the problem's givens"))
    return bad, seen


def past(subject):
    """Solutions that may go on past their skill's result, for job 3 to settle in labels.json result_steps: those
    with no result_steps whose answer is labelled with another skill than the solution's and where an earlier step,
    which the answer works on, already gives a value the skill's rule `result` accepts on the problem's givens.
    [(solution key, [candidate step ids], answer labels)]."""
    subject = pathlib.Path(subject)
    rules = load(subject)
    collected, divided, labels = solutions.read(subject)
    named = labels.get("result_steps") or {}
    out = []
    for k, d in sorted(divided.items()):
        sk = labels["solutions"].get(k)
        res = rules.get(sk, {}).get("result")
        if k in named or res is None:
            continue
        labs = {s["id"]: labels["steps"][f"{k}.{s['id']}"] for s in d["steps"]}
        if all(labs[a] in (sk, "base", "gather") for a in d["answer"]):
            continue
        gives = collected[d["problem"]].get("gives") or {}
        before = set().union(*[solutions.skill_part(labels, k, {**d, "answer": [a]}) for a in d["answer"]]) - set(d["answer"])
        hits = [s["id"] for s in d["steps"] if s["id"] in before and verdict(res, gives, s["produces"]) == "right"]
        if hits:
            out.append((k, hits, [labs[a] for a in d["answer"]]))
    return out


def todo(subject):
    rules = load(subject)
    _, _, labels = solutions.read(subject)
    n = {}
    for sk in labels["steps"].values():
        if sk not in ("base", "gather") and sk not in rules:
            n[sk] = n.get(sk, 0) + 1
    return sorted(n.items(), key=lambda x: (-x[1], x[0]))


def takes(rule, inputs):
    """Whether a rule `result`'s skill takes these values: its `takes`, where it has one, else True."""
    t = (rule or {}).get("takes")
    if t is None:
        return True
    try:
        return bool(t(**inputs))
    except Exception:
        return False


def main(argv):
    if len(argv) >= 2 and argv[0] == "check":
        bad, seen = check(argv[1], set(argv[2:]) or None)
        for w, m in bad:
            print(f"{w}: {m}")
        print(f"{sum(seen.values())} steps of {len(seen)} skills checked; {len(bad)} disagree")
        sys.exit(1 if bad else 0)
    if len(argv) == 2 and argv[0] == "past":
        p = past(argv[1])
        for k, hits, ans in p:
            print(f"{k}: answer by {', '.join(ans)}; the skill's result already at {', '.join(hits)}")
        print(f"{len(p)} solutions may go on past their skill's result (labels.json result_steps)", file=sys.stderr)
        return
    if len(argv) == 2 and argv[0] == "todo":
        t = todo(argv[1])
        print("\n".join(f"{sk} {c}" for sk, c in t))
        print(f"{len(t)} skills have no rules", file=sys.stderr)
        return
    if len(argv) == 6 and argv[0] == "judge":
        rules = load(argv[1])
        r = rules.get(argv[2], {}).get(argv[3])
        print(verdict(r, json.loads(argv[4]), json.loads(argv[5])) if r else "no such rule")
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])

