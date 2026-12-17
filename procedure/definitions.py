"""The skill definitions: what the skill side hands the making side (procedure/tasks.md, "What crosses between them").

    python3 procedure/definitions.py content/<subject>      (run after procedure/dag.py)

Writes content/<subject>/skills.json. The making side gets only the skill graph and each skill's definition, written
out by code that leaves out every number and every piece of wording from the collected problems. For each node of
dag.json:

  takes, produces   what the skill takes in and what it produces, as job 3 wrote them in labels.json's skill list
  takes             ends with how large its values get: the power of ten that covers every number in its problems'
                    givens and in what its steps work on in any solution (P step 3, "Naming the skill each step
                    uses", rule 1), and each given says the same of itself
  givens            the name of each given its problems hand over, as the collected problems' "gives" name them
                    (and as "sampled" digests them), with the kind of value it is: from the forms of its problems
                    (labels.json forms), from the form a choosing skill is named by, or as job 3 wrote it in the
                    skill list for a skill no collected problem asks for. A given only some problems have says so
  contains          the skills its solutions use, its prerequisites in dag.json
  own_steps         the skills of the steps that are its own (labels from the same list)
  extras            the skills only some of its problems use: they unlock those problems, not the skill
  method_steps      the steps its method takes (P step 3, naming item 1): {steps, uses}, the skills its steps use and
                    "own" for a step of its own, and which works on which's result; no order beyond that, since
                    steps that don't depend on each other have none. Absent for a skill with no solution of its own
  rules             {rule name: its words}: what each of its own steps does, and "result", what the skill produces
                    from its givens (P step 3, "Each step's rule"; content/<subject>/procedure/rules/). Only the
                    words cross; a move is judged by `procedure/rules.py judge`, which prints only a verdict
  result            the kind of value it produces, in the same words as its givens' kinds, read from the answer steps'
                    values of its collected solutions (P step 2; procedure/tasks.md, "What passes between the two
                    groups")
  sampled           the SHA-256 digest of each of its collected problems' givens, so a tool can answer yes or no to
                    whether a new problem matches a collected one without the making side reading them

The collected problems, their solutions and the step records stay on the skill side.
"""
import hashlib
import re
import json
import pathlib
import sys


def digest(gives):
    return hashlib.sha256(json.dumps(gives, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()


KIND = {"w": "a whole number", "whole": "a whole number", "frac": "a fraction", "mixed": "a mixed number",
        "dec": "a decimal", "s": "text (an amount with its unit, a time, a name or a statement, as written)",
        "NoneType": "nothing", "bool": "true or false"}


def split_top(t):
    """t's parts separated by commas outside brackets"""
    out, depth, cur = [], 0, ""
    for ch in t:
        if ch in "[{":
            depth += 1
        elif ch in "]}":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    return out + [cur] if cur else out


def kind_words(code):
    """A form's code for one given (w, frac, [w], {a:w,b:s}, ...) in words."""
    if code.startswith("[") and code.endswith("]"):
        inner = sorted({kind_words(c) for c in split_top(code[1:-1])})
        return "an empty list" if not inner else "a list, each item " + " or ".join(inner)
    if code.startswith("{") and code.endswith("}"):
        parts = [x.split(":", 1) if ":" in x else [x, "s"] for x in split_top(code[1:-1])]
        if parts and all(re.fullmatch(r"[a-z][a-z_]+", k) for k, _ in parts):
            return "a record of " + "; ".join(f"{k}: {kind_words(v)}" for k, v in parts)
        # keys that are themselves data (labels, units, positions): only what the values are
        inner = sorted({kind_words(v) for _, v in parts})
        return "a record keyed by labels or numbers, each value " + " or ".join(inner)
    return KIND.get(code, code)


def merged_records(codes):
    """Several record codes with named fields, as one record whose fields some problems lack say so; else None."""
    recs = []
    for c in set(codes):
        if not (c.startswith("{") and c.endswith("}")):
            return None
        parts = [x.split(":", 1) if ":" in x else [x, "s"] for x in split_top(c[1:-1])]
        if not parts or not all(re.fullmatch(r"[a-z][a-z_]+", f) for f, _ in parts):
            return None
        recs.append(dict(parts))
    if len(recs) < 2:
        return None
    fields = sorted(set().union(*recs))
    return ["a record of " + "; ".join(
        f"{f}: " + " or ".join(sorted({kind_words(r[f]) for r in recs if f in r}))
        + ("" if all(f in r for r in recs) else " (only in some problems)") for f in fields)]


def value_kind(v):
    """A value's kind in the words its givens' kinds use."""
    if isinstance(v, bool):
        return KIND["bool"]
    if v is None:
        return KIND["NoneType"]
    if isinstance(v, int):
        return KIND["w"]
    if isinstance(v, float):
        return KIND["dec"]
    if isinstance(v, str):
        return KIND["s"]
    if isinstance(v, list):
        inner = sorted({value_kind(x) for x in v})
        return "an empty list" if not inner else "a list, each item " + " or ".join(inner)
    if isinstance(v, dict):
        if v and all(re.fullmatch(r"[a-z][a-z_]+", k) for k in v):
            return "a record of " + "; ".join(f"{k}: {value_kind(x)}" for k, x in sorted(v.items()))
        inner = sorted({value_kind(x) for x in v.values()})
        return "a record keyed by labels or numbers, each value " + " or ".join(inner)
    return str(type(v).__name__)


def result_inputs(rules):
    """[(name, whether it may be left out)] of the inputs a skill's rule `result` takes, or None where it has none."""
    import inspect
    r = rules.get("result")
    if not r:
        return None
    f = r.get("check") or r.get("run")
    ps = list(inspect.signature(f).parameters.values())[1 if "check" in r else 0:]
    if any(q.kind in (q.VAR_POSITIONAL, q.VAR_KEYWORD) for q in ps):
        return None
    return [(q.name, q.default is not q.empty) for q in ps]


def givens_of(forms):
    """{given: kind} over the forms of a skill's problems; a given some forms lack says so."""
    per = []
    for f in forms:
        if "|" not in f:
            continue
        per.append({k: v for k, v in (x.split(":", 1) for x in split_top(f.split("|", 1)[1]) if ":" in x)})
    if not per:
        return None
    out = {}
    for k in sorted(set().union(*per)):
        ks = merged_records([d[k] for d in per if k in d]) or sorted({kind_words(d[k]) for d in per if k in d})
        out[k] = " or ".join(ks) + ("" if all(k in d for d in per) else " (only in some problems)")
    return out


NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")


def numbers(v):
    """Every number written in a value: whole numbers, and the numbers in text (numerators, denominators, whole
    parts, decimals, the amounts in measures)."""
    if isinstance(v, bool) or v is None:
        return []
    if isinstance(v, (int, float)):
        return [abs(v)]
    if isinstance(v, str):
        return [float(x.replace(",", "")) for x in NUM.findall(v)]
    if isinstance(v, list):
        return [x for i in v for x in numbers(i)]
    if isinstance(v, dict):
        return [x for i in v.values() for x in numbers(i)]
    return []


def power_of_ten(m):
    """The power of ten that covers m: the least 10^k (k at least 0) with m at most 10^k."""
    p = 1
    while p < m:
        p *= 10
    return p


def size(p):
    return f"{int(p):,}"


def build(subject):
    subject = pathlib.Path(subject)
    proc = subject / "procedure"
    dag = json.loads((subject / "dag.json").read_text())
    problems = json.loads((proc / "skill_problems.json").read_text())
    collected = {p["id"]: p for p in json.loads((proc / "domain/collect/collected.json").read_text())}
    labels = json.loads((proc / "labels.json").read_text())
    forms = labels.get("forms") or {}
    # how large a skill's values get (P step 3, "Naming the skill each step uses", rule 1): the largest number in
    # the givens of its problems, and in what its step works on wherever a solution's step uses it
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    import solutions
    _, divided, _ = solutions.read(subject)
    import rules as R
    step_rules = R.load(subject)
    on_steps, input_kinds = {}, {}  # input_kinds: skill -> input name -> the kinds steps using it record
    for key, lab in labels["steps"].items():
        k, st = key.rsplit(".", 1)
        rec = next((x for x in divided.get(k, {}).get("steps", []) if x["id"] == st), None)
        if rec is not None:
            if "inputs" in rec:  # written as values: what it works on, exactly
                on_steps.setdefault(lab, []).extend(numbers(rec["inputs"]))
                for name, v in rec["inputs"].items():
                    input_kinds.setdefault(lab, {}).setdefault(name, set()).add(value_kind(v))
                continue
            text = str(rec["produces"]).split(": ")[0].split(" = ")[0]
            on_steps.setdefault(lab, []).extend(numbers(text))
    # the kind of each skill's result: its answer steps' values, wherever its solutions' steps are written as values
    # (a step still written as a sentence says nothing of it)
    result_kinds = {}
    for k, d in divided.items():
        vals = {s["id"]: s["produces"] for s in d["steps"]}
        if all("inputs" in s for s in d["steps"] if s["id"] in d["answer"]):
            ans = [vals[a] for a in d["answer"]]
            result_kinds.setdefault(labels["solutions"][k], set()).add(value_kind(ans if len(ans) > 1 else ans[0]))
    by_form = {}
    for pid, f in forms.items():
        by_form.setdefault(f, []).append(pid)
    skills = {}
    for n in dag["nodes"]:
        g = n["id"]
        ps = by_form.get(g[len("choose:"):], []) if g.startswith("choose:") else problems.get(g, [])
        per_given = {}
        for pid in ps:
            for key, v in (collected[pid].get("gives") or {}).items():
                per_given.setdefault(key, []).extend(numbers(v))
        every = [x for v in per_given.values() for x in v] + on_steps.get(g, [])
        bound = power_of_ten(max(every)) if every else None
        if g.startswith("choose:"):
            givens = givens_of([g[len("choose:"):]])
        else:
            givens = (labels["skills"].get(g) or {}).get("givens") or \
                givens_of(sorted({forms[p] for p in problems.get(g, []) if p in forms}))
            names = result_inputs(step_rules.get(g, {}))
            if names is not None:
                # what the skill takes is what its rule `result` takes, by those names (P step 3, "Each step's
                # rule": the rule works for any values the skill takes); each one's kind as its problems write it,
                # else as the steps that use it whole record it. An input the rule lets be left out says so.
                kinds = {k: v.replace(" (only in some problems)", "") for k, v in (givens or {}).items()}
                seen = input_kinds.get(g, {})
                givens = {k: (kinds.get(k) or " or ".join(sorted(seen.get(k, ()))) or "(its kind isn't written anywhere)")
                          + (" (may be left out)" if optional else "") for k, optional in names}
        if givens and bound:
            # what its steps work on isn't told apart by given, so each given is held to the skill's bound
            givens = {k: v + f", every number in it at most {size(bound)}" for k, v in givens.items()}
        takes = n["takes"] + (f"; every number in what it takes is at most {size(bound)}" if bound else "")
        skills[n["id"]] = {"takes": takes, "givens": givens, "produces": n["produces"], "contains": n["prereqs"],
                           "own_steps": n["own_steps"], "extras": n["extras"],
                           **({"method_steps": n["method_steps"]} if n.get("method_steps") else {}),
                           **({"rules": {r: x["words"] for r, x in step_rules[g].items()}} if g in step_rules else {}),
                           **({"result": " or ".join(sorted(result_kinds[g]))} if result_kinds.get(g) else {}),
                           "sampled": sorted({digest(collected[p].get("gives") or {}) for p in problems.get(n["id"], [])})}
    return {"schema": "skill-definitions/5", "subject": dag["subject"],
            "build": "procedure/definitions.py (procedure/tasks.md, \"What crosses between them\")",
            "base": dag["base"], "skills": skills}


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        sys.exit(2)
    d = build(argv[0])
    (pathlib.Path(argv[0]) / "skills.json").write_text(json.dumps(d, indent=1, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"definitions: {len(d['skills'])} skills")


if __name__ == "__main__":
    main(sys.argv[1:])
