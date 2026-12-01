#!/usr/bin/env python3
"""Build a research ask by the construction of docs/research-asks.md, one step at a time (note 66 §5;
note 105 R1-R5, R7, R8).

    python3 procedure/ask.py new <slug>                  # start a draft: docs/ask-drafts/<slug>.json
    python3 procedure/ask.py next <slug>                 # the next step: its text, its artefact's shape
    python3 procedure/ask.py set <slug> A<n> <file.json> # store step n's artefact (refused if it does not parse)
    python3 procedure/ask.py stop <slug> A<n> --because '<why>'   # an exit only judgment can see (A1's; R3's two readings)
    python3 procedure/ask.py render <slug>               # the note as it would be sent
    python3 procedure/ask.py review <slug> --reader A|B --file <review.md> --verdict pass|fail --rendered <the render the reader read>
    python3 procedure/ask.py send <slug> --title '<title>' --section '<theory index heading>'
    python3 procedure/ask.py grade <note> --grade A|B|C|D [--amends A<n>] [--reason '<why a regrade>']

The tool owns the order and the derived parts; the author writes only the judgments.

  - A step is accepted only after the step before it, and storing a step drops every later one,
    since they were built from the old artefact. It also voids the readings of R8.
  - Every source must resolve: a '## ' heading of docs/decisions.md, or a repository path, optionally
    with '#anchor' or ' §section' after it.
  - A1 names the rows of CLAUDE.md's table "Find what governs your task" that the decision lands in,
    the decision's components (each with its values and its scope) and options that set every
    component (R5).
  - A2 accounts for every unit those rows link: each is cited by an input row or marked "does not
    bear" with a reason (R1). An objective or constraint row quotes its source; a summary row is
    sourced to code (R2). A row with no source, or on a note still in flight, is A2's exit.
  - A4's verdict decides whether there is an ask at all: 'infinite_or_tie' and 'separated' stop it
    (write Claude's research note instead); only 'unseparated' goes on.
  - A5 gives one unknown per unseparated comparison, U1, U2, ... in A4's order (decision 2026-12-01
    "Research asks: any place where optimal is unclear, and one unknown per comparison"). Each names the components it decides, the instances it ranges over (`on`), the terms
    its value turns on with quotes from their sources (R3), and either a quantity with a derived cut
    or an indicator with one proposition (R4).
  - A6 takes only which option each cell selects, per unknown. The cells are generated from the unknown, and each
    'not determined' row is built here, mapped to A1's status quo and labelled no-decision.
  - A7's questions, one per unknown, are generated from the unknown, its `on`, the inputs and the cut. The author chooses
    only the answer form and fallbacks (instances in `on`, each with the cell it decides).
  - Every exit saves the draft with the step that stopped it and stages it with git, so the commit
    of the note that states the exit carries it (R7). A form refusal does not save.
  - send needs two passing readings by different readers on the current draft (R8, `review`). It
    numbers the note from the theory index, writes it, adds its index row, runs
    procedure/check_ask.py on the result (a reproduction: it should never fail here) and deletes the
    draft, numbering through procedure/note.py's allocator (the one allocator of theory numbers). The
    snapshot the researchers read is written by the post-commit hook once the commit that sends it is
    made on main (A8: committing sends), not by send.
    Committing it sends it (A8); after that only its banner and dated addenda change.
  - grade files an answered ask in the grade table of docs/reviews/research-question-quality.md; C
    and D are refused unless the step that let the ask through is amended in the same commit.
"""
import argparse, datetime, json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DRAFTS = ROOT / "docs" / "ask-drafts"
THEORY = ROOT / "docs" / "theory"
STEPS = ["A1", "A2", "A3", "A4", "A5", "A6", "A7"]
CODE = {".py", ".ts", ".tsx", ".js", ".mjs", ".sh"}
QUOTED = {"objective", "constraint"}
KINDS = {"objective", "model", "operating point", "constraint", "parameter"}

SHAPES = {
    "A1": {"decided": "what is decided", "lands": ["<file, constant, rule or decision where the result lands>"],
           "rows": ["<each row of CLAUDE.md's table 'Find what governs your task' whose task the decision lands in>"],
           "components": [{"name": "<a separate thing that lands>", "values": ["<each value its landing place can take>"],
                           "excluded": [{"value": "<a listed value no option sets>", "source": "<what excludes it>"}],
                           "scope": ["<A3 instance where its setting takes effect>"],
                           "family": None}],
           "options": [{"label": "<short label>", "setting": {"<component>": "<one of its values>"}}],
           "status_quo": "<the label of the option that runs now>"},
    "A2": {"inputs": [{"name": "<short name, cited by A5>", "kind": "objective|model|operating point|constraint|parameter",
                       "quote": "<the source's own words (required for objective and constraint rows, and model rows not sourced to code)>",
                       "value": "<a summary, only for a row sourced to code>",
                       "source": "<decisions.md heading, or path[#anchor]>"}],
           "disposal": [{"unit": "<a unit `next` listed>", "input": "<the A2 input that cites it>"},
                        {"unit": "<a unit>", "does_not_bear": "<one line: why>"}],
           "search": {"components": ["<where the decision lands>"], "terms": ["<search terms used in decisions.md and principles.md>"]}},
    "A3": {"start_states": "<the states the game starts from, and the model under which states are reachable>",
           "instances": [{"name": "<instance>", "description": "<what it is>", "source": "<source>",
                          "simplest": True, "operating_point": False}]},
    "A4": {"evaluations": {"<each A1 option label>": {"value": "<objective value or bounds, on the simplest instance and at the operating point>",
                                                       "finite": True}},
           "family_arguments": {"<each component stated as a family>": "<the argument that evaluates it over its range>"},
           "free_guarantee": "<what every option attains by these derivations alone>",
           "derivation": "<the derivation, in Markdown>",
           "verdict": "infinite_or_tie | separated | unseparated",
           "unseparated": [["<option>", "<option>"]]},
    "A5": {"unknowns": [{"id": "U1", "comparison": ["<option>", "<option>"], "decides": ["<the components the pair differs on>"],
                         "on": ["<A3 instances the unknown ranges over: at least the scope of what it decides>"],
                         "definition": "<the quantity or proposition, on `on`, from A2's inputs>",
                         "terms": [{"term": "<a term the value turns on>", "input": "<the A2 input that defines it>",
                                    "quote": "<the source's words that define it>"}],
                         "kind": "quantity | indicator", "proxy_for": None,
                         "cut": "<quantity: the value where the choice flips>", "at_cut": "below | above",
                         "cut_from": "status_quo | free_guarantee | input:<A2 name>", "cut_derivation": "<why the choice flips there>",
                         "proposition": "<indicator: the one proposition P>"}]},
    "A6": {"rows": {"U1": {"below": "<option selected (quantity)>", "above": "<option selected>",
                           "holds": "<option selected (indicator)>", "fails": "<option selected>"}},
           "likely_no_decision": False},
    "A7": {"questions": {"U1": {"form": "value | bound | side", "fallbacks": [{"instance": "<an instance in `on`>", "decides": "<a cell of A6>"}]}}},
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


def stage(slug):
    """git add the draft, so the commit of the note that states the exit carries it (R7)."""
    p = draft_path(slug)
    if p.resolve().is_relative_to(ROOT):
        subprocess.run(["git", "add", "--", str(p.relative_to(ROOT))], cwd=ROOT, capture_output=True)


def exit_at(d, step, artefact, msg):
    """An exit of the construction: save the draft with every step it reached and the step that stopped
    it, stage it, and stop (R7)."""
    if artefact is not None:
        d["steps"] = {**{k: v for k, v in d["steps"].items() if STEPS.index(k) < STEPS.index(step)}, step: artefact}
    d["exit"] = {"step": step, "reason": msg, "date": datetime.date.today().isoformat()}
    save(d["slug"], d)
    stage(d["slug"])
    die(f"{msg}\nThe draft is saved with this exit and staged: commit it with the note that states the exit (R7).")


# ---------------------------------------------------------------- sources, sections and quotes

def slug(heading):
    """The anchor a Markdown renderer gives a heading (GitHub's rule)."""
    h = re.sub(r"[`*]", "", heading.strip().lower())
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")


def headings(text):
    """[(level, anchor, line index)] of a Markdown text, outside code fences, duplicates numbered."""
    out, seen, fence = [], {}, False
    for i, l in enumerate(text.split("\n")):
        if l.lstrip().startswith("```"):
            fence = not fence
        m = None if fence else re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", l)
        if m:
            s = slug(m.group(2)); n = seen.get(s, 0); seen[s] = n + 1
            out.append((len(m.group(1)), s if n == 0 else f"{s}-{n}", i))
    return out


def section(text, anchor):
    """The text of the heading `anchor`: to the next heading of the same or a higher level; for a '# '
    title, the text before the first '## ' (note 105 R1). None if no heading has that anchor."""
    lines, hs = text.split("\n"), headings(text)
    for k, (lv, a, i) in enumerate(hs):
        if a == anchor:
            stop = (lambda l2: l2 <= 2) if lv == 1 else (lambda l2: l2 <= lv)
            if lv == 1:
                j = next((i2 for l2, _, i2 in hs[k + 1:] if l2 == 2), len(lines))
            else:
                j = next((i2 for l2, _, i2 in hs[k + 1:] if stop(l2)), len(lines))
            return "\n".join(lines[i:j])
    return None


def decision_body(heading):
    dec = (ROOT / "docs" / "decisions.md").read_text()
    m = re.search(r"^##\s+" + re.escape(heading.strip()) + r"\s*$(.*?)(?=^## |\Z)", dec, re.M | re.S)
    return m.group(1) if m else None


def resolves(src):
    src = (src or "").strip()
    if not src:
        return False
    if decision_body(src) is not None:
        return True
    path = re.split(r"[#\s]", src, maxsplit=1)[0]
    return (ROOT / path).exists()


def source_path(src):
    return None if decision_body(src or "") is not None else re.split(r"[#\s]", (src or "").strip(), maxsplit=1)[0]


def source_text(src):
    """The text a quote from `src` must lie in: a decision's body, a linked heading's section, or the file."""
    body = decision_body(src or "")
    if body is not None:
        return body
    path, _, anchor = (src or "").strip().partition("#")
    path = re.split(r"\s", path, maxsplit=1)[0]
    f = ROOT / path
    if not f.is_file():
        return None
    text = f.read_text()
    if anchor:
        return section(text, anchor.strip()) or text
    return text


def is_code(src):
    p = source_path(src)
    return bool(p) and (ROOT / p).is_file() and pathlib.Path(p).suffix in CODE


norm = lambda s: " ".join((s or "").split())


def blocks(text):
    """Paragraphs and list items (and table rows) of a Markdown text, each as one string."""
    out, cur = [], []
    item = re.compile(r"^\s*([-*+]|\d+[.)])\s+|^\s*\|")
    for l in text.split("\n"):
        if not l.strip():
            if cur: out.append("\n".join(cur)); cur = []
        elif item.match(l) and cur:
            out.append("\n".join(cur)); cur = [l]
        else:
            cur.append(l)
    if cur:
        out.append("\n".join(cur))
    return out


def enclosing(src, quote):
    """The paragraph or list item of `src` that holds `quote` (R2: what is sent is the whole of it), or None."""
    text, q = source_text(src), norm(quote)
    if text is None or not q:
        return None
    b = next((norm(b) for b in blocks(text) if q in norm(b)), None)
    return re.sub(r"^([-*+]|\d+[.)])\s+", "", b) if b else None


# ---------------------------------------------------------------- R1: the governing units of CLAUDE.md's rows

def task_rows():
    """{task: [link targets]} of CLAUDE.md's table 'Find what governs your task' (its second and third columns)."""
    t = (ROOT / "CLAUDE.md").read_text()
    m = re.search(r"^## Find what governs your task\s*$(.*?)(?=^## )", t, re.M | re.S)
    out = {}
    for l in (m.group(1) if m else "").split("\n"):
        cells = [c.strip() for c in l.strip().strip("|").split("|")] if l.startswith("| ") else []
        if len(cells) >= 3 and cells[0] not in ("Task",) and not set(cells[0]) <= set("-"):
            out[cells[0]] = re.findall(r"\]\(([^)\s]+)\)", " | ".join(cells[1:]))
    return out


def units(rows):
    """The units of the rows A1 names (R1): a linked heading's section; a linked document with no heading
    named, as its '## ' sections, or as one unit if it has none; a linked decision entry; a code file or
    directory, as one unit. Refuses a row not in the table and a link that does not resolve."""
    table = task_rows()
    bad = [r for r in rows if r not in table]
    need(not bad, f"A1: {bad} are not rows of CLAUDE.md's table 'Find what governs your task': {list(table)}")
    out, stale = [], []
    for r in rows:
        for target in table[r]:
            if re.match(r"^[a-z]+:", target):
                continue
            path, _, anchor = target.partition("#")
            f = ROOT / path
            if not f.exists():
                stale.append(target); continue
            if anchor:
                if f.is_dir() or section(f.read_text(), anchor) is None:
                    stale.append(target); continue
                u = [target]
            elif f.is_file() and f.suffix == ".md":
                u = [f"{path}#{a}" for lv, a, _ in headings(f.read_text()) if lv == 2] or [path]
            else:
                u = [path]
            out += [x for x in u if x not in out]
    need(not stale, f"A2: CLAUDE.md's table links {stale}, which do not resolve; fix the table first (R1)")
    return out


def cites(src, unit):
    """Whether an input sourced to `src` lies in `unit`: the decision entry it links, or the same file
    (inside the directory, for a directory unit)."""
    path, _, anchor = unit.partition("#")
    sp = source_path(src)
    if sp is None:
        return path == "docs/decisions.md" and slug(src) == anchor
    return sp == path or ((ROOT / path).is_dir() and (sp.rstrip("/") + "/").startswith(path.rstrip("/") + "/"))


def need(cond, msg):
    if not cond:
        die(msg)


def step_text(step):
    t = (ROOT / "docs" / "research-asks.md").read_text()
    m = re.search(rf"^### {step}\..*?(?=^### |^## )", t, re.M | re.S)
    return m.group(0).strip() if m else ""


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


def cells(u):
    """An unknown's cells, generated from its kind and cut (R4): [(key, text)] for the two decided cells."""
    if u.get("kind") == "indicator":
        return [("holds", f"P holds: {u['proposition']}"), ("fails", "P does not hold")]
    lo, hi = ("<", "≥") if u.get("at_cut") == "above" else ("≤", ">")
    return [("below", f"{u['id']} {lo} {u['cut']}"), ("above", f"{u['id']} {hi} {u['cut']}")]


def names_of(s):
    return {i["name"]: i for i in s["A2"]["inputs"]}


def parse_unknown(s, d, a, u, uid, pair, names):
    """One unknown of A5, for A4's unseparated pair `pair` (R3, R4, R5 (c), (d))."""
    need(u.get("id") == uid, f"A5: the unknown for {pair} is {uid}")
    need(sorted(u.get("comparison", [])) == sorted(pair), f"A5: {uid} compares A4's unseparated pair {pair}")
    comps = {c["name"]: c for c in s["A1"]["components"]}
    opt = {o["label"]: o["setting"] for o in s["A1"]["options"]}
    x, y = (opt[o] for o in u["comparison"])
    differ = {c for c in comps if x[c] != y[c]}
    need(set(u.get("decides", [])) <= set(comps), f"A5: {uid} decides components of A1: {list(comps)}")
    need(set(u.get("decides", [])) == differ,
         f"A5: {uid}'s pair differs on {sorted(differ)}; it must decide exactly those. Split any other difference out by adding "
         f"the mixed settings as options, so that A4 compares them (R5 (c))")
    insts = {i["name"] for i in s["A3"]["instances"]}
    on = u.get("on", [])
    need(on and set(on) <= insts, f"A5: {uid}'s `on` lists A3 instances: {sorted(insts)}")
    scope = set().union(*(set(comps[c]["scope"]) for c in u["decides"]))
    need(scope <= set(on), f"A5: {uid}'s `on` must cover the scope of what it decides; missing {sorted(scope - set(on))} (R5 (d))")
    need(u.get("definition"), f"A5: {uid} needs a definition")
    terms = u.get("terms", [])
    need(terms, f"A5: {uid} names the terms its value turns on (an act, a binding, an equality, a method, a cost), each with the "
                "input that defines it and a quote from that input's source (R3)")
    for t in terms:
        need(t.get("term") and t.get("input") in names, f"A5: a term cites an A2 input: {t}")
        need(enclosing(names[t["input"]]["source"], t.get("quote", "")),
             f"A5: the quote for '{t['term']}' is not in {names[t['input']]['source']} (R3, R2)")
    k = u.get("kind")
    need(k in ("quantity", "indicator"), f"A5: {uid}'s kind is quantity or indicator (R4)")
    if k == "indicator":
        need(norm(u.get("proposition")), "A5: an indicator names one proposition P (R4)")
        need(not u.get("cut"), "A5: an indicator has no numeric cut (R4)")
    else:
        for f in ("cut", "cut_derivation"):
            need(u.get(f), f"A5: {uid} needs {f}")
        need(u.get("at_cut") in ("below", "above"), "A5: say which side holds the cut: at_cut below (U ≤ c) or above (U ≥ c) (R4)")
        cf = u.get("cut_from", "")
        if not (cf in ("status_quo", "free_guarantee") or (cf.startswith("input:") and cf[6:] in names)):
            exit_at(d, "A5", a, f"A5 exit (to A2): {uid}'s cut must be derived from the status quo, the free guarantee or a named A2 "
                                f"input; '{cf}' is none of these")
    need(not ({"below", "above"} & set(u)), "A5: the cells are generated from the cut; 'below' and 'above' are not written (R4)")


# ---------------------------------------------------------------- one parser per step

def parse(step, a, d):
    s = d["steps"]
    if step == "A1":
        need(a.get("decided") and a.get("lands"), "A1: state what is decided and where it lands")
        bad = [x for x in a["lands"] if not resolves(x)]
        need(not bad, f"A1: where it lands must be a file or decision that exists: {bad}")
        need(a.get("rows"), "A1: name the rows of CLAUDE.md's table 'Find what governs your task' whose task the decision lands in (R1)")
        units(a["rows"])
        comps = a.get("components", [])
        need(comps, "A1: list the decision's components, the separate things that land (R5 (a))")
        names = [c.get("name") for c in comps]
        need(all(names) and len(set(names)) == len(names), "A1: components have distinct names")
        for c in comps:
            need(c.get("values"), f"A1: component {c['name']} lists the values its landing place can take (R5 (b))")
            need(c.get("scope"), f"A1: component {c['name']} states its scope: the A3 instances where its setting takes effect (R5 (a))")
            fam = c.get("family")
            need(fam is None or (fam.get("parameter") and fam.get("range")),
                 f"A1: component {c['name']} is a family: name its parameter and range (R5 (b))")
            for x in c.get("excluded", []):
                need(x.get("value") in c["values"] and resolves(x.get("source")),
                     f"A1: an excluded value of {c['name']} is one of its values, with a source that resolves: {x}")
        opts = a.get("options", [])
        need(len(opts) >= 2, "A1: at least two options")
        labels = [o.get("label") for o in opts]
        need(all(labels) and len(set(labels)) == len(labels), "A1: options have distinct labels")
        for o in opts:
            st = o.get("setting", {})
            need(set(st) == set(names), f"A1: option {o['label']} sets every component and nothing else: {names} (R5 (a))")
            for c in comps:
                need(st[c["name"]] in c["values"], f"A1: option {o['label']} sets {c['name']} to a value not listed: {st[c['name']]}")
        sets = [json.dumps(o["setting"], sort_keys=True) for o in opts]
        need(len(set(sets)) == len(sets), "A1: two options have the same setting (R5)")
        for c in comps:
            ex = {x["value"] for x in c.get("excluded", [])}
            unset = [v for v in c["values"] if v not in ex and all(o["setting"][c["name"]] != v for o in opts)]
            need(not unset, f"A1: values of {c['name']} that no option sets and no source excludes: {unset} (R5 (b))")
        need(a.get("status_quo") in labels, "A1: the status quo is one of the options' labels")
    elif step == "A2":
        ins = a.get("inputs", [])
        need(ins, "A2: no inputs")
        need(len({i.get("name") for i in ins}) == len(ins), "A2: input names must be distinct")
        kinds = {i.get("kind") for i in ins}
        need(kinds <= KINDS, f"A2: an input's kind is one of {sorted(KINDS)}")
        need({"objective", "model", "operating point"} <= kinds, "A2: the objective, the model and the operating point are inputs")
        bad = [i.get("name") for i in ins if not resolves(i.get("source"))]
        if bad:
            exit_at(d, "A2", a, f"A2 exit: {bad} have no source that resolves. Each is a pending decision: settle it first "
                                f"(CLAUDE.md 'How to settle an open question', or an ask of its own from A1). No ask is built on an open input")
        flight = {i.get("name"): unsettled_note(i.get("source")) for i in ins}
        flight = {k: v for k, v in flight.items() if v}
        if flight:
            exit_at(d, "A2", a, f"A2 exit: {flight} rest on a theory note still in flight (its index status). No ask is built on a "
                                f"note still being written (research-asks.md Q19); settle the note first")
        for i in ins:
            q = i.get("quote")
            if i["kind"] in QUOTED or (i["kind"] == "model" and not is_code(i["source"])):
                need(q, f"A2: {i['name']} is a {i['kind']} row: quote its source's own words (R2)")
            if q:
                need(enclosing(i["source"], q), f"A2: {i['name']}'s quote is not in {i['source']} (whitespace aside), "
                                                f"or spans more than one paragraph or list item (R2)")
            else:
                need(i.get("value"), f"A2: {i['name']} needs a value")
                need(is_code(i["source"]), f"A2: {i['name']} is a summary: its source is the code or script that computes it, "
                                           f"not a data file, directory or document ({i['source']}); or quote the source (R2)")
        us = units(s["A1"]["rows"])
        disp = a.get("disposal", [])
        by = {}
        for x in disp:
            need(x.get("unit") in us, f"A2: {x.get('unit')} is not a unit of the rows A1 names")
            need(x["unit"] not in by, f"A2: {x['unit']} is disposed of twice")
            by[x["unit"]] = x
            if "input" in x:
                inp = next((i for i in ins if i["name"] == x["input"]), None)
                need(inp is not None, f"A2: {x['unit']} is cited by {x['input']}, which is not an input")
                need(cites(inp["source"], x["unit"]), f"A2: {x['input']}'s source ({inp['source']}) is not in {x['unit']}")
            else:
                need(norm(x.get("does_not_bear")), f"A2: {x['unit']}: cite it by an input, or say in one line why it does not bear")
        left = [u for u in us if u not in by]
        need(not left, f"A2: units of the governing documents not accounted for (R1): {left}")
        need(a.get("search", {}).get("terms") and a["search"].get("components"),
             "A2: record the constraint search (components and terms)")
    elif step == "A3":
        inst = a.get("instances", [])
        need(a.get("start_states"), "A3: the start states")
        need(any(i.get("simplest") for i in inst), "A3: name the simplest instance")
        bad = [i.get("name") for i in inst if not resolves(i.get("source"))]
        need(not bad, f"A3: instances need a source that resolves: {bad}")
        names = {i["name"] for i in inst}
        for c in s["A1"]["components"]:
            out = [x for x in c["scope"] if x not in names]
            need(not out, f"A3: component {c['name']}'s scope names {out}, which are not A3 instances (R5 (a)); set A1 again or add them")
        if not any(i.get("operating_point") for i in inst):
            exit_at(d, "A3", a, "A3 exit (to A2): no instance at the operating point can be named from a source")
    elif step == "A4":
        opts = [o["label"] for o in s["A1"]["options"]]
        ev = a.get("evaluations", {})
        need(set(ev) == set(opts), f"A4: evaluate every A1 option and only those: {opts}")
        need(a.get("free_guarantee") and a.get("derivation"), "A4: the free guarantee and the derivation")
        fams = [c["name"] for c in s["A1"]["components"] if c.get("family")]
        need(set(a.get("family_arguments", {})) >= set(fams) and all(norm(a["family_arguments"][f]) for f in fams),
             f"A4: evaluate each family over its range by a stated argument: {fams} (R5 (b))")
        v = a.get("verdict")
        need(v in ("infinite_or_tie", "separated", "unseparated"), "A4: verdict is infinite_or_tie, separated or unseparated")
        if v == "unseparated" and all(not e.get("finite", True) for e in ev.values()):
            die("A4: every option is infinite at the operating point; that is the infinite_or_tie exit")
        if v != "unseparated":
            exit_at(d, "A4", a, {"infinite_or_tie": "A4 exit: the objective does not rank this decision where the game runs. The pending "
                                                   "decision is the objective for that regime: Claude's research note, restarted at A1. No ask.",
                                 "separated": "A4 exit: the derivation decides. Record it as Claude's research note and take the decision. No ask."}[v])
        un = a.get("unseparated", [])
        need(un and all(len(c) == 2 and set(c) <= set(opts) and c[0] != c[1] for c in un), "A4: list the unseparated comparisons as option pairs")
    elif step == "A5":
        un = s["A4"]["unseparated"]
        us = a.get("unknowns", [])
        need(len(us) == len(un), f"A5: one unknown per unseparated comparison of A4: {len(un)} ({un}); several facts about one "
                                 f"setting are one indicator whose P conjoins them")
        for n, (u, pair) in enumerate(zip(us, un), 1):
            parse_unknown(s, d, a, u, f"U{n}", pair, names_of(s))
    elif step == "A6":
        us = s["A5"]["unknowns"]
        rows = a.get("rows", {})
        need(set(rows) == {u["id"] for u in us}, f"A6: one entry per unknown: {[u['id'] for u in us]}")
        for u in us:
            keys = [k for k, _ in cells(u)]
            r = rows[u["id"]]
            need(set(r) == set(keys), f"A6: {u['id']}'s cells are {keys}")
            need(all(r[k] in u["comparison"] for k in keys), f"A6: each cell selects one of {u['id']}'s compared options {u['comparison']}")
            if r[keys[0]] == r[keys[1]]:
                exit_at(d, "A6", a, f"A6 exit: both cells of {u['id']} select {r[keys[0]]}, so the unknown decides nothing. Do not send "
                                    f"the ask with it")
        if a.get("likely_no_decision"):
            exit_at(d, "A6", a, "A6 exit: A4 makes it likely that every answer lands in a no-decision row. Do not send the ask.")
    elif step == "A7":
        us = s["A5"]["unknowns"]
        qs = a.get("questions", {})
        need(set(qs) == {u["id"] for u in us}, f"A7: one question per unknown: {[u['id'] for u in us]}")
        for u in us:
            q = qs[u["id"]]
            forms = ["side"] if u["kind"] == "indicator" else list(FORMS)
            need(q.get("form") in forms, f"A7: {u['id']}'s answer form is one of {forms}")
            keys = [k for k, _ in cells(u)]
            for fb in q.get("fallbacks", []):
                need(fb.get("instance") in u["on"] and fb.get("decides") in keys,
                     f"A7: a fallback is an instance in {u['id']}'s `on` {u['on']} with the cell it decides {keys}: {fb} (R5 (d))")
            extra = set(q) - {"form", "fallbacks"}
            need(not extra, f"A7: nothing else enters a question ({sorted(extra)})")

# ---------------------------------------------------------------- render

def cell(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def input_text(i):
    """What is sent for an input row: the whole paragraph or list item its quote lies in, or the summary (R2)."""
    if i.get("quote"):
        return "“" + enclosing(i["source"], i["quote"]) + "”"
    return i["value"]


def draft_state(d):
    """What a reading is of (R8; note 115 R5): the draft's version, which every set moves, and each quoted
    row's whole paragraph as its source reads now (R2), as values; the rest of the render is a function of
    the draft. A later set, or an edit of a quoted paragraph, changes it and voids the readings. Nothing is
    hashed. send renders the same text with its number and title in place of 'NN' and the slug."""
    return {"version": d.get("version", 0),
            "quoted": [input_text(i) for i in d["steps"]["A2"]["inputs"] if i.get("quote")]}


def marker(d):
    """The line a draft's render carries, naming its version, so a reading names what its reader was given."""
    return f"<!-- ask draft {d['slug']}, version {d.get('version', 0)} -->"


def render(d, number=None, title=None):
    s = d["steps"]
    a1, a2, a3, a4, a5, a6, a7 = (s[k] for k in STEPS)
    sq = a1["status_quo"]
    head = f"# {number or 'NN'}. Open problem: {title or d['slug']}" + ("" if number else "\n\n" + marker(d))
    comps = a1["components"]
    L = [head, "",
         f"**Status:** open. Sent {d.get('sent', 'on commit')}. Procedure only (decision 2026-11-24): no subject content, "
         f"no learner data. Constructed by [`research-asks.md`](../research-asks.md) A1–A7 with `procedure/ask.py`.", "",
         "## Decision record", "",
         f"**Decided:** {a1['decided']}", "",
         "**Lands in:** " + "; ".join(f"`{x}`" for x in a1["lands"]), "",
         "**Components:**", ""] + [
         f"- {c['name']}: takes effect on {', '.join(c['scope'])}; values: " + "; ".join(c["values"])
         + (f" (a family over {c['family']['parameter']} in {c['family']['range']})" if c.get("family") else "") for c in comps] + [
         "", "**Options:**", ""] + [
         f"- {o['label']}{' (status quo)' if o['label'] == sq else ''}: " + "; ".join(f"{c['name']} = {o['setting'][c['name']]}" for c in comps)
         for o in a1["options"]] + [
         "", "## Inputs", "", "| Input | Kind | Value | Source |", "|---|---|---|---|"] + [
         f"| {cell(i['name'])} | {cell(i['kind'])} | {cell(input_text(i))} | {cell(i['source'])} |" for i in a2["inputs"]] + [
         "", "Constraint search: components " + ", ".join(f"`{c}`" for c in a2["search"]["components"])
         + "; terms " + ", ".join(f"“{t}”" for t in a2["search"]["terms"]) + ".", "",
         "## Domain", "", f"**Start states:** {a3['start_states']}", "", "| Instance | What it is | Source | |", "|---|---|---|---|"] + [
         f"| {cell(i['name'])} | {cell(i['description'])} | {cell(i['source'])} | "
         f"{', '.join(t for t, f in (('simplest', i.get('simplest')), ('operating point', i.get('operating_point'))) if f)} |"
         for i in a3["instances"]] + [
         "", "Every quantifier below ranges over the states reachable from the start states in these instances.", "",
         "## What Claude derived", "", "| Option | Value or bounds | Finite |", "|---|---|---|"] + [
         f"| {cell(o)} | {cell(e['value'])} | {'yes' if e.get('finite', True) else 'no'} |" for o, e in a4["evaluations"].items()] + [
         "", f"**Free guarantee:** {a4['free_guarantee']}", "", a4["derivation"], ""] + [
         f"**{c}, over its range:** {arg}" for c, arg in a4.get("family_arguments", {}).items()] + [
         "", "Left unseparated: " + "; ".join(f"{x} against {y}" for x, y in a4["unseparated"]) + ".", "",
         "## Unknowns and cuts", "", "| Unknown | Compares | Definition | Cut | Derivation of the cut |", "|---|---|---|---|---|"]
    for u in a5["unknowns"]:
        uid = u["id"]
        terms = "; ".join(f"“{t['term']}” as {t['input']} defines it: “{t['quote']}”" for t in u["terms"])
        defn = f"{u['definition']} (decides {', '.join(u['decides'])}; on {', '.join(u['on'])}; terms: {terms})"
        if u["kind"] == "indicator":
            L.append(f"| {uid} | {cell(' against '.join(u['comparison']))} | {cell(defn)} | indicator: {cell(u['proposition'])} | — |")
        else:
            L.append(f"| {uid} | {cell(' against '.join(u['comparison']))} | {cell(defn)}"
                     f"{' (proxy for ' + cell(u['proxy_for']) + ')' if u.get('proxy_for') else ''} | {cell(u['cut'])} | "
                     f"{cell(u['cut_derivation'])} (from {cell(u['cut_from'].replace('input:', 'input '))}) |")
    L += ["", "## Outcomes", "", "| Unknown | Answer | Action |", "|---|---|---|"]
    for u in a5["unknowns"]:
        r = a6["rows"][u["id"]]
        for k, text in cells(u):
            L.append(f"| {u['id']} | {cell(text)} | {cell(r[k])} |")
        L.append(f"| {u['id']} | not determined (a bound that straddles the cut, or a partial answer) | {cell(sq)} (no-decision) |")
    L += ["", "## Questions", ""]
    names = ", ".join(i["name"] for i in a2["inputs"])
    for n, u in enumerate(a5["unknowns"], 1):
        q = a7["questions"][u["id"]]
        what = (f"whether {u['proposition']}" if u["kind"] == "indicator" else u["definition"])
        form = "a proof that P holds or a proof that it does not" if u["kind"] == "indicator" else FORMS[q["form"]]
        txt = (f"**Q{n}.** ({u['id']}) Determine {what}, on the instances {', '.join(u['on'])} of the domain above (states reachable "
               f"from the start states), with the inputs of the input table ({names}) and the terms as the unknown table quotes them."
               + ("" if u["kind"] == "indicator" else f" The cut is {u['cut']}.")
               + f" Answer with {form}. A partial answer is welcome and lands in the not-determined row.")
        lab = dict(cells(u))
        if q.get("fallbacks"):
            txt += " Fallbacks: " + "; ".join(f"the same on {f['instance']}, which decides the row “{lab[f['decides']]}”" for f in q["fallbacks"]) + "."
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
    if d.get("exit"):
        e = d["exit"]
        print(f"this draft stopped at {e['step']}'s exit ({e['date']}): {e['reason']}\n"
              f"Resume it by setting again the first step that changes (R7).")
        return
    nxt = next((k for k in STEPS if k not in d["steps"]), None)
    if nxt is None:
        print("every step is done: render it, have it read by two readers (ask.py review), then send it (R8)"); return
    if nxt == "A5":
        print(f"A4 leaves {len(d['steps']['A4'].get('unseparated', []))} unseparated comparison(s): write one unknown for each, "
              f"U1, U2, ... in A4's order")
    print(step_text(nxt) or nxt)
    if nxt == "A2" and "A1" in d["steps"]:
        print("\nThe units to dispose of (R1), from the rows A1 names:")
        for u in units(d["steps"]["A1"].get("rows", [])):
            print(f"  {u}")
    print(f"\nWrite {nxt}'s artefact as JSON of this shape, then: python3 procedure/ask.py set {slug} {nxt} <file.json>\n")
    print(json.dumps(SHAPES[nxt], indent=1, ensure_ascii=False))


def cmd_set(slug, step, file):
    d = load(slug)
    need(step in STEPS, f"steps are {STEPS}")
    i = STEPS.index(step)
    missing = [k for k in STEPS[:i] if k not in d["steps"]]
    need(not missing, f"{step} is built from {', '.join(missing)}; do that first")
    a = json.loads(pathlib.Path(file).read_text())
    d.pop("exit", None)
    parse(step, a, d)
    dropped = [k for k in STEPS[i + 1:] if k in d["steps"]]
    d["steps"] = {k: v for k, v in d["steps"].items() if STEPS.index(k) < i}
    d["steps"][step] = a
    d["version"] = d.get("version", 0) + 1
    save(slug, d)
    print(f"{step} stored" + (f"; dropped {dropped}, built from the old {step}" if dropped else "")
          + ("; the readings recorded for the old draft no longer count (R8)" if d.get("reviews") else ""))
    cmd_next(slug)


def cmd_stop(slug, step, because):
    """An exit only judgment sees: A1's (no place where the result would land), or R3's (a term no source defines, or
    two readings of the sources give different values: A2's exit). Saved and staged like any exit (R7)."""
    d = load(slug)
    need(step in STEPS, f"steps are {STEPS}")
    need(norm(because), "--because says why the construction stops here")
    exit_at(d, step, None, f"{step} exit: {because.strip()}")


def cmd_review(slug, reader, file, verdict, rendered):
    """Record one reading of the rendered draft (R8) against the draft's state (draft_state): refused unless
    the text the reader was given (`rendered`, the output of `render`) names the draft's version now and holds
    every quoted paragraph as its source reads now, so a reading is never bound to text its reader did not
    see. Any later set, or an edit of a paragraph a row quotes, voids it."""
    d = load(slug)
    missing = [k for k in STEPS if k not in d["steps"]]
    need(not missing, f"a reading is of the whole rendered draft; steps not done: {missing}")
    need(reader in ("A", "B"), "--reader is A or B")
    need(verdict in ("pass", "fail"), "--verdict is pass or fail")
    f = pathlib.Path(file)
    need(f.is_file() and f.read_text().strip(), f"{file}: the reader's report, as a file")
    g = pathlib.Path(rendered)
    need(g.is_file(), f"{rendered}: the rendered draft the reader was given (python3 procedure/ask.py render {slug} > <file>)")
    text, state = g.read_text(), draft_state(d)
    need(marker(d) in text and all(cell(q) in text for q in state["quoted"]),
         f"{rendered} is not what the draft renders now (a step was set, or a quoted source changed, "
         f"after the reader was given it): render it again and have it read again (R8)")
    d.setdefault("reviews", []).append({"reader": reader, "verdict": verdict, "state": state,
                                        "file": str(f.resolve().relative_to(ROOT)) if f.resolve().is_relative_to(ROOT) else str(f),
                                        "date": datetime.date.today().isoformat()})
    save(slug, d)
    print(f"reading {reader} recorded: {verdict}")


def readings_pass(d):
    h = draft_state(d)
    return {r["reader"] for r in d.get("reviews", []) if r.get("state") == h and r["verdict"] == "pass"} == {"A", "B"} \
        and not any(r.get("state") == h and r["verdict"] == "fail" for r in d.get("reviews", []))


def cmd_send(slug, title, section):
    d = load(slug)
    missing = [k for k in STEPS if k not in d["steps"]]
    need(not missing, f"steps not done: {missing}")
    need(not d.get("exit"), f"the draft stopped at {d.get('exit', {}).get('step')}'s exit")
    need(readings_pass(d), "send needs two passing readings, by readers A and B, of the draft as it is now, and no failing "
                           "one (R8): python3 procedure/ask.py review <slug> --reader A|B --file <report> --verdict pass|fail --rendered <file>")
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
    a = sub.add_parser("stop"); a.add_argument("slug"); a.add_argument("step"); a.add_argument("--because", required=True)
    a = sub.add_parser("review"); a.add_argument("slug"); a.add_argument("--reader", required=True); a.add_argument("--file", required=True)
    a.add_argument("--verdict", required=True); a.add_argument("--rendered", required=True)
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
    elif o.cmd == "stop":
        cmd_stop(o.slug, o.step.upper(), o.because)
    elif o.cmd == "review":
        cmd_review(o.slug, o.reader.upper(), o.file, o.verdict, o.rendered)
    elif o.cmd == "send":
        cmd_send(o.slug, o.title, o.section)
    elif o.cmd == "grade":
        cmd_grade(o.note, o.grade.upper(), o.amends, o.reason)


if __name__ == "__main__":
    main(sys.argv[1:])
