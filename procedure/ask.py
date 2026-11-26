#!/usr/bin/env python3
"""Build a research ask by the construction of docs/research-asks.md, one step at a time (note 66 §5).

    python3 procedure/ask.py new <slug>                  # start a draft: docs/ask-drafts/<slug>.json
    python3 procedure/ask.py next <slug>                 # the next step: its text, its artefact's shape
    python3 procedure/ask.py set <slug> A<n> <file.json> # store step n's artefact (refused if it does not parse)
    python3 procedure/ask.py render <slug>               # the note as it would be sent
    python3 procedure/ask.py send <slug> --title '<title>' --section '<theory index heading>'
    python3 procedure/ask.py grade <note> --grade A|B|C|D [--amends A<n>] [--reason '<why a regrade>']

The tool owns the order and the derived parts; the author writes only the judgments.

  - A step is accepted only after the step before it, and storing a step drops every later one,
    since they were built from the old artefact.
  - Every source (A2 inputs, A3 instances, A1 landing places) must resolve: a '## ' heading of
    docs/decisions.md, or a repository path, optionally with '#anchor' or ' §section' after it.
  - A2 stops the ask while any input has no source (the A2 exit).
  - A4's verdict decides whether there is an ask at all: 'infinite_or_tie' and 'separated' stop it
    (write Claude's research note instead); only 'unseparated' goes on, with the comparisons left.
  - A5 must give exactly one unknown per unseparated comparison of A4, and each cut names what it is
    derived from: the status quo, the free guarantee, or an A2 input by name.
  - A6 takes only which option each side of each cut selects. The 'not determined' row is built here,
    mapped to A1's status quo and labelled no-decision; it cannot be left out or remapped.
  - A7's questions are generated from the unknown, the domain, the inputs and the cut. The author
    chooses only the answer form and fallbacks (A3 instances, each with the A6 row it decides).
    No free text enters a question.
  - send numbers the note from the theory index, writes it, adds its index row, runs
    procedure/check_ask.py on the result (a reproduction: it should never fail here) and deletes the
    draft, numbering through procedure/note.py's allocator (the one allocator of theory numbers). The
    snapshot the researchers read is written by the post-commit hook once the commit that sends it is
    made on main (A8: committing sends), not by send.
    Committing it sends it (A8); after that only its banner and dated addenda change.
  - grade files an answered ask in the grade table of docs/reviews/research-question-quality.md; C
    and D are refused unless the step that let the ask through is amended in the same commit.
"""
import argparse, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DRAFTS = ROOT / "docs" / "ask-drafts"
THEORY = ROOT / "docs" / "theory"
STEPS = ["A1", "A2", "A3", "A4", "A5", "A6", "A7"]

SHAPES = {
    "A1": {"decided": "what is decided", "lands": ["<file, constant, rule or decision where the result lands>"],
           "options": ["<option>", "<option>"], "status_quo": "<one of the options: what runs now>"},
    "A2": {"inputs": [{"name": "<short name, cited by A5>", "kind": "objective|model|operating point|constraint|parameter",
                       "value": "<value>", "source": "<decisions.md heading, or path[#anchor]>"}],
           "search": {"components": ["<where the decision lands>"], "terms": ["<search terms used in decisions.md and principles.md>"]}},
    "A3": {"start_states": "<the states the game starts from, and the model under which states are reachable>",
           "instances": [{"name": "<instance>", "description": "<what it is>", "source": "<source>",
                          "simplest": True, "operating_point": False}]},
    "A4": {"evaluations": {"<each A1 option>": {"value": "<objective value or bounds, on the simplest instance and at the operating point>",
                                                 "finite": True}},
           "free_guarantee": "<what every option attains by these derivations alone>",
           "derivation": "<the derivation, in Markdown>",
           "verdict": "infinite_or_tie | separated | unseparated",
           "unseparated": [["<option>", "<option>"]]},
    "A5": {"unknowns": [{"id": "U1", "comparison": ["<option>", "<option>"], "definition": "<the quantity, on A3's domain, from A2's inputs>",
                         "proxy_for": None, "cut": "<the value where the choice flips>",
                         "cut_from": "status_quo | free_guarantee | input:<A2 name>", "cut_derivation": "<why the choice flips there>",
                         "below": "<what 'below the cut' means for this unknown>", "above": "<what 'above the cut' means>"}]},
    "A6": {"rows": {"U1": {"below": "<option selected>", "above": "<option selected>"}}, "likely_no_decision": False},
    "A7": {"questions": {"U1": {"form": "value | bound | side", "fallbacks": [{"instance": "<A3 instance name>", "decides": "below|above"}]}}},
}

FORMS = {"value": "its value", "bound": "a two-sided bound with its error",
         "side": "a proof of which side of the cut it lies on"}


def die(msg):
    sys.exit(f"ask: {msg}")


def draft_path(slug):
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        die("a slug is lower-case letters, digits and hyphens")
    return DRAFTS / f"{slug}.json"


def load(slug):
    p = draft_path(slug)
    if not p.exists():
        die(f"no draft {slug}; start one with: python3 procedure/ask.py new {slug}")
    return json.loads(p.read_text())


def save(slug, d):
    DRAFTS.mkdir(parents=True, exist_ok=True)
    draft_path(slug).write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")


def resolves(src):
    src = (src or "").strip()
    if not src:
        return False
    dec = (ROOT / "docs" / "decisions.md").read_text()
    if src in {h.strip() for h in re.findall(r"^##\s+(.+)$", dec, re.M)}:
        return True
    path = re.split(r"[#\s]", src, maxsplit=1)[0]
    return (ROOT / path).exists()


UNSETTLED = re.compile(r"in progress|being|open|withdrawn|draft|superseded", re.I)


def unsettled_note(src):
    """The index status of a theory note that is still in flight (A2 exit, Q19), or None."""
    m = re.match(r"docs/theory/(\d+-[^#\s]+\.md)", (src or "").strip())
    if not m:
        return None
    idx = (THEORY / "README.md").read_text() if (THEORY / "README.md").is_file() else ""
    row = re.search(r"^\| \[[^\]]*\]\(" + re.escape(m.group(1)) + r"\) \| [^|]* \| ([^|]*) \|", idx, re.M)
    if row is None:
        return "no row in the theory index"
    st = row.group(1).strip()
    return st if UNSETTLED.search(st) else None


def step_text(step):
    t = (ROOT / "docs" / "research-asks.md").read_text()
    m = re.search(rf"^### {step}\..*?(?=^### |^## )", t, re.M | re.S)
    return m.group(0).strip() if m else ""


def need(cond, msg):
    if not cond:
        die(msg)


# ---------------------------------------------------------------- one parser per step

def parse(step, a, d):
    s = d["steps"]
    if step == "A1":
        need(a.get("decided") and a.get("lands"), "A1: state what is decided and where it lands")
        need(len(a.get("options", [])) >= 2, "A1: at least two options (a finite list or a stated family)")
        need(a.get("status_quo") in a["options"], "A1: the status quo must be one of the options")
        bad = [x for x in a["lands"] if not resolves(x)]
        need(not bad, f"A1: where it lands must be a file or decision that exists: {bad}")
    elif step == "A2":
        ins = a.get("inputs", [])
        need(ins, "A2: no inputs")
        kinds = {i.get("kind") for i in ins}
        need({"objective", "model", "operating point"} <= kinds, "A2: the objective, the model and the operating point are inputs")
        bad = [i.get("name") for i in ins if not resolves(i.get("source"))]
        need(not bad, f"A2 exit: {bad} have no source that resolves. Each is a pending decision: settle it first "
                      f"(CLAUDE.md 'How to settle an open question', or an ask of its own from A1). No ask is built on an open input")
        flight = {i.get("name"): unsettled_note(i.get("source")) for i in ins}
        flight = {k: v for k, v in flight.items() if v}
        need(not flight, f"A2 exit: {flight} rest on a theory note still in flight (its index status). No ask is built on a "
                         f"note still being written (research-asks.md Q19); settle the note first")
        need(len({i["name"] for i in ins}) == len(ins), "A2: input names must be distinct")
        need(a.get("search", {}).get("terms") and a["search"].get("components"),
             "A2: record the constraint search (components and terms)")
    elif step == "A3":
        inst = a.get("instances", [])
        need(a.get("start_states"), "A3: the start states")
        need(any(i.get("simplest") for i in inst), "A3: name the simplest instance")
        need(any(i.get("operating_point") for i in inst), "A3 exit (to A2): name an instance at the operating point")
        bad = [i.get("name") for i in inst if not resolves(i.get("source"))]
        need(not bad, f"A3: instances need a source that resolves: {bad}")
    elif step == "A4":
        opts = s["A1"]["options"]
        ev = a.get("evaluations", {})
        need(set(ev) == set(opts), f"A4: evaluate every A1 option and only those: {opts}")
        need(a.get("free_guarantee") and a.get("derivation"), "A4: the free guarantee and the derivation")
        v = a.get("verdict")
        need(v in ("infinite_or_tie", "separated", "unseparated"), "A4: verdict is infinite_or_tie, separated or unseparated")
        if v == "unseparated" and all(not e.get("finite", True) for e in ev.values()):
            die("A4: every option is infinite at the operating point; that is the infinite_or_tie exit")
        if v != "unseparated":
            save_partial = dict(d); save_partial["steps"] = {**s, "A4": a}
            save(d["slug"], save_partial)
            die({"infinite_or_tie": "A4 exit: the objective does not rank this decision where the game runs. The pending "
                                    "decision is the objective for that regime: Claude's research note, restarted at A1. No ask.",
                 "separated": "A4 exit: the derivation decides. Record it as Claude's research note and take the decision. No ask."}[v])
        un = a.get("unseparated", [])
        need(un and all(len(c) == 2 and set(c) <= set(opts) for c in un), "A4: list the unseparated comparisons as option pairs")
    elif step == "A5":
        un = [sorted(c) for c in s["A4"]["unseparated"]]
        us = a.get("unknowns", [])
        need(sorted(sorted(u.get("comparison", [])) for u in us) == sorted(un),
             f"A5: exactly one unknown per unseparated comparison of A4: {un}")
        names = {i["name"] for i in s["A2"]["inputs"]}
        for k, u in enumerate(us, 1):
            need(u.get("id") == f"U{k}", f"A5: unknowns are numbered U1, U2, … in order (got {u.get('id')})")
            for f in ("definition", "cut", "cut_derivation", "below", "above"):
                need(u.get(f), f"A5: {u['id']} needs {f}")
            cf = u.get("cut_from", "")
            need(cf in ("status_quo", "free_guarantee") or (cf.startswith("input:") and cf[6:] in names),
                 f"A5 exit (to A2): {u['id']}'s cut must be derived from the status quo, the free guarantee or a named A2 input; "
                 f"'{cf}' is none of these")
    elif step == "A6":
        us = s["A5"]["unknowns"]
        rows = a.get("rows", {})
        need(set(rows) == {u["id"] for u in us}, "A6: one entry per unknown")
        for u in us:
            r = rows[u["id"]]
            need(r.get("below") in u["comparison"] and r.get("above") in u["comparison"],
                 f"A6: each side of {u['id']}'s cut selects one of its compared options {u['comparison']}")
            need(r["below"] != r["above"], f"A6: both sides of {u['id']}'s cut select {r['below']}, so the unknown decides "
                                           f"nothing and is not a comparison; that is A6's exit, do not send the ask")
        if a.get("likely_no_decision"):
            save_partial = dict(d); save_partial["steps"] = {**s, "A6": a}
            save(d["slug"], save_partial)
            die("A6 exit: A4 makes it likely that every answer lands in a no-decision row. Do not send the ask.")
    elif step == "A7":
        us = s["A5"]["unknowns"]
        qs = a.get("questions", {})
        need(set(qs) == {u["id"] for u in us}, "A7: one question per unknown")
        insts = {i["name"] for i in s["A3"]["instances"]}
        for uid, q in qs.items():
            need(q.get("form") in FORMS, f"A7: {uid}'s answer form is one of {list(FORMS)}")
            for fb in q.get("fallbacks", []):
                need(fb.get("instance") in insts and fb.get("decides") in ("below", "above"),
                     f"A7: a fallback is an A3 instance with the A6 row it decides: {fb}")
        extra = set().union(*(set(q) for q in qs.values())) - {"form", "fallbacks"}
        need(not extra, f"A7: nothing else enters a question ({sorted(extra)})")


# ---------------------------------------------------------------- render

def cell(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def render(d, number=None, title=None):
    s = d["steps"]
    a1, a2, a3, a4, a5, a6, a7 = (s[k] for k in STEPS)
    sq = a1["status_quo"]
    head = f"# {number or 'NN'}. Open problem: {title or d['slug']}"
    L = [head, "",
         f"**Status:** open. Sent {d.get('sent', 'on commit')}. Procedure only (decision 2026-11-24): no subject content, "
         f"no learner data. Constructed by [`research-asks.md`](../research-asks.md) A1–A7 with `procedure/ask.py`.", "",
         "## Decision record", "",
         f"**Decided:** {a1['decided']}", "",
         "**Lands in:** " + "; ".join(f"`{x}`" for x in a1["lands"]), "",
         "**Options:**", ""] + [f"- {o}{' (status quo)' if o == sq else ''}" for o in a1["options"]] + [
         "", "## Inputs", "", "| Input | Kind | Value | Source |", "|---|---|---|---|"] + [
         f"| {cell(i['name'])} | {cell(i['kind'])} | {cell(i['value'])} | {cell(i['source'])} |" for i in a2["inputs"]] + [
         "", "Constraint search: components " + ", ".join(f"`{c}`" for c in a2["search"]["components"])
         + "; terms " + ", ".join(f"“{t}”" for t in a2["search"]["terms"]) + ".", "",
         "## Domain", "", f"**Start states:** {a3['start_states']}", "", "| Instance | What it is | Source | |", "|---|---|---|---|"] + [
         f"| {cell(i['name'])} | {cell(i['description'])} | {cell(i['source'])} | "
         f"{', '.join(t for t, f in (('simplest', i.get('simplest')), ('operating point', i.get('operating_point'))) if f)} |"
         for i in a3["instances"]] + [
         "", "Every quantifier below ranges over the states reachable from the start states in these instances.", "",
         "## What Claude derived", "", "| Option | Value or bounds | Finite |", "|---|---|---|"] + [
         f"| {cell(o)} | {cell(e['value'])} | {'yes' if e.get('finite', True) else 'no'} |" for o, e in a4["evaluations"].items()] + [
         "", f"**Free guarantee:** {a4['free_guarantee']}", "", a4["derivation"], "",
         "Left unseparated: " + "; ".join(f"{x} against {y}" for x, y in a4["unseparated"]) + ".", "",
         "## Unknowns and cuts", "", "| Unknown | Compares | Definition | Cut | Derivation of the cut |", "|---|---|---|---|---|"] + [
         f"| {u['id']} | {cell(' against '.join(u['comparison']))} | {cell(u['definition'])}"
         f"{' (proxy for ' + cell(u['proxy_for']) + ')' if u.get('proxy_for') else ''} | {cell(u['cut'])} | "
         f"{cell(u['cut_derivation'])} (from {cell(u['cut_from'].replace('input:', 'input '))}) |" for u in a5["unknowns"]] + [
         "", "## Outcomes", "", "| Unknown | Answer | Action |", "|---|---|---|"]
    for u in a5["unknowns"]:
        r = a6["rows"][u["id"]]
        L += [f"| {u['id']} | {cell(u['below'])} | {cell(r['below'])} |",
              f"| {u['id']} | {cell(u['above'])} | {cell(r['above'])} |",
              f"| {u['id']} | not determined (a bound that straddles the cut, or a partial answer) | {cell(sq)} (no-decision) |"]
    L += ["", "## Questions", ""]
    names = ", ".join(i["name"] for i in a2["inputs"])
    insts = ", ".join(i["name"] for i in a3["instances"])
    for k, u in enumerate(a5["unknowns"], 1):
        q = a7["questions"][u["id"]]
        txt = (f"**Q{k}.** ({u['id']}) Determine {u['definition']}, on the domain above (instances {insts}; states reachable "
               f"from the start states), with the inputs of the input table ({names}). The cut is {u['cut']}. "
               f"Answer with {FORMS[q['form']]}. A partial answer is welcome and lands in the not-determined row.")
        if q.get("fallbacks"):
            txt += " Fallbacks: " + "; ".join(f"the same on {f['instance']}, which decides the '{f['decides']}' row" for f in q["fallbacks"]) + "."
        L += [txt, ""]
    return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------- commands

def cmd_new(slug):
    p = draft_path(slug)
    if p.exists():
        die(f"{p.relative_to(ROOT)} exists")
    save(slug, {"slug": slug, "steps": {}})
    print(f"started docs/ask-drafts/{slug}.json")
    cmd_next(slug)


def cmd_next(slug):
    d = load(slug)
    nxt = next((k for k in STEPS if k not in d["steps"]), None)
    if nxt is None:
        print("every step is done: render it, then send it"); return
    print(step_text(nxt) or nxt)
    print(f"\nWrite {nxt}'s artefact as JSON of this shape, then: python3 procedure/ask.py set {slug} {nxt} <file.json>\n")
    print(json.dumps(SHAPES[nxt], indent=1, ensure_ascii=False))


def cmd_set(slug, step, file):
    d = load(slug)
    need(step in STEPS, f"steps are {STEPS}")
    i = STEPS.index(step)
    missing = [k for k in STEPS[:i] if k not in d["steps"]]
    need(not missing, f"{step} is built from {', '.join(missing)}; do that first")
    a = json.loads(pathlib.Path(file).read_text())
    parse(step, a, d)
    dropped = [k for k in STEPS[i + 1:] if k in d["steps"]]
    d["steps"] = {k: v for k, v in d["steps"].items() if STEPS.index(k) < i}
    d["steps"][step] = a
    save(slug, d)
    print(f"{step} stored" + (f"; dropped {dropped}, built from the old {step}" if dropped else ""))
    cmd_next(slug)


def cmd_send(slug, title, section):
    d = load(slug)
    missing = [k for k in STEPS if k not in d["steps"]]
    need(not missing, f"steps not done: {missing}")
    sys.path.insert(0, str(ROOT / "procedure"))
    import check_ask, note
    note.THEORY, note.INDEX = THEORY, THEORY / "README.md"
    try:
        n = note.counter()
    except note.NoteError as e:
        die(str(e))
    text = render(d, n, title)
    fname = lambda k: f"{k}-open-problem-{slug}.md"
    errs = check_ask.check_text(text, THEORY / fname(n))
    need(not errs, "the construction's output fails check_ask (a defect of ask.py, not of the draft): " + "; ".join(errs))
    row = lambda k: f"| [{k}]({fname(k)}) | Question | Open | {cell(d['steps']['A1']['decided'])} |"
    try:
        k, path = note.allocate(fname, row, section)   # the one allocator of note numbers (T5)
    except note.NoteError as e:
        die(str(e))
    need(k == n, f"the index moved while sending ({n} -> {k}); run send again")
    path.write_text(text)
    draft_path(slug).unlink()
    print(f"wrote {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path} and its index row. Committing it sends it; after that it is frozen (A8).")
    print("The researchers' snapshot is written when the commit that sends it lands on main (procedure/githooks/post-commit).")


QUALITY = ROOT / "docs" / "reviews" / "research-question-quality.md"
STEP_FILES = ("docs/research-asks.md", "procedure/ask.py")


def step_range(file, text, step):
    """Lines (1-based, inclusive) of step's text: its '### An.' section in research-asks.md, or its
    branch of parse() in ask.py."""
    lines = text.split("\n")
    if file.endswith(".md"):
        start = next((i for i, l in enumerate(lines) if l.startswith(f"### {step}.")), None)
        stop = lambda l: l.startswith("### ") or l.startswith("## ")
    else:
        start = next((i for i, l in enumerate(lines) if re.match(rf'\s+(el)?if step == "{step}":', l)), None)
        stop = lambda l: re.match(r'\s+elif step == "A\d":', l) or re.match(r"\S", l)
    if start is None:
        return None
    end = next((j for j in range(start + 1, len(lines)) if stop(lines[j])), len(lines))
    return start + 1, end


def touched(diff):
    """New-file line numbers a unified -U0 diff touches (a pure deletion touches the line after it)."""
    out = set()
    for m in re.finditer(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", diff, re.M):
        start, n = int(m.group(1)), int(m.group(2) if m.group(2) is not None else 1)
        out |= set(range(start, start + n)) if n else {start, start + 1}
    return out


def cmd_grade(note, grade, amends=None, reason=None, quality=None, diffs=None):
    """Put an answered ask in its grade's row of the grade table (rule 11, A9).

    - The note must be a research question of the theory index that has been answered (its status
      is not Open).
    - Moving a note that already has a grade needs --reason, recorded under 'Regrades'.
    - C or D says the ask was ill-posed: refused unless --amends names the step (A1-A9) that let it
      through and this commit changes that step: its '### An.' section of research-asks.md or its
      parser in ask.py (git diff against HEAD)."""
    import subprocess, datetime
    q = pathlib.Path(quality) if quality else QUALITY
    need(grade in "ABCD" and len(grade) == 1, "--grade is one of A, B, C, D")
    need(re.fullmatch(r"\d+", note), "the note is its number, e.g. 49")
    idx = (THEORY / "README.md").read_text()
    row = re.search(rf"^\| \[0*{int(note)}\]\([^)]*\) \| ([^|]*) \| ([^|]*) \|", idx, re.M)
    need(row and "question" in row.group(1).lower(), f"note {note} is not a research question in the theory index")
    need(not re.match(r"\s*open\s*$", row.group(2), re.I), f"note {note} is still Open; grade it after the answer (A9)")
    if grade in "CD":
        need(amends and re.fullmatch(r"A[1-9]", amends), f"a {grade} grade needs --amends A<n>: the step that let the ask through")
        hit = []
        for f in STEP_FILES:
            if diffs is not None:      # tests: {file: (diff, the file's new text)}
                d, text = diffs.get(f, ("", (ROOT / f).read_text()))
            else:
                d = subprocess.run(["git", "diff", "-U0", "HEAD", "--", f], cwd=ROOT, capture_output=True, text=True).stdout
                text = (ROOT / f).read_text()
            rng = step_range(f, text, amends)
            if rng and any(rng[0] <= n <= rng[1] for n in touched(d)):
                hit.append(f)
        need(hit, f"--amends {amends}: this commit does not change {amends}'s section of research-asks.md or its parser "
                  f"in ask.py; amend that step first (rule 11)")
    text = q.read_text()
    rows = {g: re.search(rf"^\| {g} \| (.*?) \| (.*?) \|$", text, re.M) for g in "ABCD"}
    need(all(rows.values()), f"{q.name} has no grade table with rows A-D")
    norm = lambda x: str(int(re.match(r"\d+", x).group())) if re.match(r"\d+", x) else x
    was = next((g for g, m in rows.items() if note in [norm(x.strip()) for x in m.group(2).split(",") if x.strip()]), None)
    if was == grade:
        print(f"note {note} is already graded {grade}"); return
    need(was is None or reason, f"note {note} is graded {was}; moving it to {grade} needs --reason")
    for g, m in rows.items():
        notes = [x.strip() for x in m.group(2).split(",") if x.strip()]
        notes = [x for x in notes if norm(x) != note] + ([note.zfill(2)] if g == grade else [])
        notes.sort(key=lambda x: int(re.match(r"\d+", x).group()) if re.match(r"\d+", x) else 0)
        text = text.replace(m.group(0), f"| {g} | {m.group(1)} | {', '.join(notes)} |", 1)
    if was is not None:
        line = f"- {datetime.date.today().isoformat()}: note {note}, {was} to {grade}. {reason.strip()}"
        text = text.rstrip("\n") + ("\n" if "\n## Regrades\n" in text else "\n\n## Regrades\n\nWritten by `ask.py grade`.\n\n") + line + "\n"
    q.write_text(text)
    print(f"note {note}: grade {grade} recorded. Write its finding in the per-note table by hand (that part is judgment).")


def main(argv):
    sys.path.insert(0, str(ROOT / "procedure"))
    import verify
    verify.install_hooks()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("new", "next", "render"):
        sub.add_parser(c).add_argument("slug")
    a = sub.add_parser("set"); a.add_argument("slug"); a.add_argument("step"); a.add_argument("file")
    a = sub.add_parser("send"); a.add_argument("slug"); a.add_argument("--title", required=True); a.add_argument("--section", required=True)
    a = sub.add_parser("grade"); a.add_argument("note"); a.add_argument("--grade", required=True); a.add_argument("--amends")
    a.add_argument("--reason")
    o = ap.parse_args(argv)
    if o.cmd == "new":
        cmd_new(o.slug)
    elif o.cmd == "next":
        cmd_next(o.slug)
    elif o.cmd == "set":
        cmd_set(o.slug, o.step.upper(), o.file)
    elif o.cmd == "render":
        d = load(o.slug)
        missing = [k for k in STEPS if k not in d["steps"]]
        need(not missing, f"steps not done: {missing}")
        sys.stdout.write(render(d))
    elif o.cmd == "send":
        cmd_send(o.slug, o.title, o.section)
    elif o.cmd == "grade":
        cmd_grade(o.note, o.grade.upper(), o.amends, o.reason)


if __name__ == "__main__":
    main(sys.argv[1:])
