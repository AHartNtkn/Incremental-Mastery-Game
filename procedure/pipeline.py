#!/usr/bin/env python3
"""The one write path for derived artefacts (note 66 §3): run procedure P's stages in order, record
what each read and wrote, and show where the work stands.

    python3 procedure/pipeline.py status [subject]           # the order of work, each step's state, what to do next
    python3 procedure/pipeline.py run <subject> <stage>|all  # run the stage (and any stale stage before it)
    python3 procedure/pipeline.py adopt <subject> <stage>    # record outputs already stored, if a clean rebuild reproduces them
    python3 procedure/pipeline.py review-form <subject> <review>   # the review's question and the form its file takes
    python3 procedure/pipeline.py review <subject> <review> --verdict pass|fail --file <review file> --by '<thread>'
    python3 procedure/pipeline.py tools                      # each tool: status, builder, reviewer, review state
    python3 procedure/pipeline.py review-tool <tool> --verdict pass|fail --file <review> --by '<reviewer thread>'
    python3 procedure/pipeline.py status --write             # regenerate docs/status.md
    python3 procedure/pipeline.py bless <path> --because '<decisions.md heading or file>'   [--remove]
    python3 procedure/pipeline.py classify <class> <glob> --because '<decisions.md heading new in this commit>' [--remove]

Pipelines: every content/<subject>/procedure/pipeline.json, and each folder named in
procedure/pipelines.json (pipelines that are not a subject's: research certificates, the game). A
stage may declare "stdout": "<output>" (one command; run writes its stdout there) and
"requires": ["<program>"] (status and run say when it is missing; verify --full skips it).

A stage is declared in content/<subject>/procedure/pipeline.json: its commands, the files it reads and
the files it alone writes. `run` executes the commands from the subject's procedure folder in the
declared order and records in ledger.json the hash of every input as it was when the run started
and of every output after it (note 93 R1). Other files may change while a stage runs (another thread's
edits): they are listed, never refused or undone. An input changed during the run leaves the stage
stale, so the ledger never claims an input the run may not have read. The commands get
PIPELINE_INPUTS_DIGEST, one hash of all the inputs as they were at the start, which tells procedure/resume.py
it runs in the pipeline: a tool that works unit by unit runs each unit through it, and a unit is kept while
everything its computation used is unchanged (note 114, replacing note 93 R2), so a run that is cut off
resumes where it stopped and a change that no unit used recomputes nothing. Commands run with a fresh
bytecode cache, so they execute their source as it is. Outputs are never edited by hand (the edit guard refuses
it); a stored output that differs from its stage's last run is reported by procedure/verify.py.

What this tool decides is only the bookkeeping. What each stage computes is the subject's tools and
procedure/construct.py; whether a stage's result is right is the reviews and check.py.
"""
import argparse, datetime, hashlib, json, os, pathlib, shutil, subprocess, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import verify as V  # noqa: E402  (one implementation of what a stage owns and how it is hashed)

ROOT = V.ROOT


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def write_json(p, obj):
    p.write_text(json.dumps(obj, indent=1, ensure_ascii=False, sort_keys=True) + "\n")


def ledger_path(subject):
    return V.base_dir(subject) / "ledger.json"


def snapshot(base):
    """Hashes of every file a run could have touched: the pipeline's folder (ignored files included) and
    every file of the repository that differs from HEAD or is untracked (a clean tracked file that a
    run changes shows up in the second snapshot and not the first)."""
    out = {V.rel(p): V.sha(p) for p in base.rglob("*")
           if p.is_file() and "__pycache__" not in p.parts and "node_modules" not in p.parts}
    st = V.git("status", "--porcelain", "-z", "-uall") or ""
    for ent in filter(None, st.split("\0")):
        f = ent[3:]
        if "__pycache__" in f or "node_modules" in f:
            continue
        out[f] = V.sha(ROOT / f) if (ROOT / f).is_file() else "deleted"
    return out


# ---------------------------------------------------------------- status: the lever frame

def status(subject):
    base, spec = V.pipeline(subject)
    led = V.ledger(subject)
    print(f"{subject}: order of work (note 15 §7.16; CLAUDE.md 'Order of work for a subject')")
    nxt = None
    for i, st in enumerate(spec["stages"], 1):
        state, files = V.stage_state(subject, st, led)
        mark = {"current": "✓", "stale": "✱", "hand-edited": "✗", "not run": "○", "no tool": "·"}[state]
        need = V.missing_tools(st) if st.get("run") else []
        print(f" {mark} {i}. {st['id']:14} {state:12} {st.get('governs', '')}" + (f"   (needs {', '.join(need)})" if need else ""))
        own = V.owner_of_stage(subject, st["id"])
        if own is not None:
            print(f"      tool {own['id']} ({own['status']}): builder {own.get('builder') or 'unassigned'}; "
                  f"reviewer {own.get('reviewer') or 'unassigned'}")
        if files and state in ("stale", "hand-edited"):
            print(f"      {', '.join(files[:4])}{' …' if len(files) > 4 else ''}")
        if state == "no tool" and st.get("note"):
            print(f"      {st['note']}")
        if nxt is None and state in ("stale", "hand-edited", "not run") and not need:
            nxt = st
    for rv in spec.get("reviews", []):
        print(f"   review {rv['id']:14} {V.review_state(subject, rv, led)}   ({rv.get('governs', '')})")
        print(f"      question: {rv.get('question') or 'none declared'}   (form: pipeline.py review-form {subject} {rv['id']})")
    if nxt:
        print(f"next: python3 procedure/pipeline.py run {subject} {nxt['id']}   (read first: {nxt.get('governs', '')})")
    else:
        print("next: every stage with a tool is current; see the reviews above and the stages without a tool")


# ---------------------------------------------------------------- run

def run(subject, target, force=False):
    base, spec = V.pipeline(subject)
    ids = [s["id"] for s in spec["stages"]]
    if target != "all" and target not in ids:
        sys.exit(f"{subject} has no stage {target}; stages: {ids}")
    led = V.ledger(subject)
    upto = ids.index(target) if target != "all" else len(ids) - 1
    for st in spec["stages"][:upto + 1]:
        if not st.get("run"):
            if st["id"] == target:
                sys.exit(f"{subject}/{st['id']}: no tool makes this stage yet. {st.get('note', '')}")
            continue
        state, files = V.stage_state(subject, st, led)
        if state == "current" and not (force and st["id"] == target):
            continue
        need = V.missing_tools(st)
        if need:
            sys.exit(f"{subject}/{st['id']}: needs {', '.join(need)}, which is not installed here; the ledger is unchanged")
        try:
            out = V.stdout_target(base, st)
        except ValueError as e:
            sys.exit(f"{subject}/{e}; fix pipeline.json (a kernel change)")
        if state == "hand-edited":
            print(f"{subject}/{st['id']}: overwriting outputs that differ from its last run: {files[:5]}")
        before = snapshot(base)
        import resume  # noqa: E402  (one implementation of an input's stat, note 93 R1/R2; only run needs it)
        paths = V.expand(base, st["inputs"])
        stats = {k: resume.stat(ROOT / k) for k in paths}
        dirs = scanned_dirs(base, st)                                 # pipeline review 20 F1: a file added
        dir_stats = {d: resume.stat(d) for d in dirs}                 # and removed under a glob moves its dir                                   # before the hashes, so a change while
        ins = V.hashes(paths)                                         # hashing shows at the end (note 93 R1)
        digest = hashlib.sha256(json.dumps(ins, sort_keys=True).encode()).hexdigest()
        # procedure/resume.py stamps a unit only while every input's stat is still its start stat, so a unit
        # that may have read a changed input is never kept, in a run that finishes or one cut off (review 19 F1)
        fd, stats_file = tempfile.mkstemp(prefix="pipeline-inputs-", suffix=".json")
        with os.fdopen(fd, "w") as f:
            json.dump({**{str(ROOT / k): v for k, v in stats.items()}, **dir_stats}, f)
        print(f"{subject}/{st['id']}: running {' ; '.join(' '.join(c) for c in st['run'])}"
              + (f" > {V.rel(out)}" if out else ""), flush=True)
        cache = tempfile.mkdtemp(prefix="pipeline-pycache-")   # note 114: code runs from its source, never a stale .pyc
        try:
            for cmd in st["run"]:
                r = subprocess.run(cmd, cwd=base, stdout=subprocess.PIPE if out else None, text=True,
                                   env=dict(os.environ, PIPELINE_STAGE=st["id"], PIPELINE_INPUTS_DIGEST=digest,
                                            PIPELINE_INPUTS_STATS=stats_file,
                                            PYTHONDONTWRITEBYTECODE="1", PYTHONPYCACHEPREFIX=cache))
                if r.returncode != 0:
                    sys.exit(f"{subject}/{st['id']}: {' '.join(cmd)} exited {r.returncode}; the ledger is unchanged")
                if out is not None:
                    out.parent.mkdir(parents=True, exist_ok=True)
                    out.write_text(r.stdout)
        finally:
            os.unlink(stats_file)
            shutil.rmtree(cache, ignore_errors=True)
        after = snapshot(base)
        changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
        stray = [p for p in changed if not V.owns(base, st, p) and p not in (V.rel(ledger_path(subject)), V.STATUS)]
        if stray:
            # note 93 R1: other work goes on while a stage runs; a change outside the stage's outputs is listed,
            # never undone or refused. If the stage's own tools wrote it, declare it as an output.
            print(f"{subject}/{st['id']}: also changed during the run (not the stage's outputs; left as they are): "
                  f"{stray[:8]}{' …' if len(stray) > 8 else ''}")
        outs = V.expand(base, st["outputs"])
        if not outs and not st.get("gate"):
            sys.exit(f"{subject}/{st['id']}: the stage wrote no outputs; the ledger is unchanged")
        # note 93 R1: an input that changed during the run, even one changed and put back (its stat differs),
        # leaves the stage stale: its ledger hash is marked so it never equals a stored file. Units are safe
        # without more: resume.py stamped none after the change began.
        now_ins = V.hashes(V.expand(base, st["inputs"]))
        moved = sorted(k for k in set(ins) | set(now_ins) if ins.get(k) != now_ins.get(k))
        moved += sorted(k for k in ins if k not in moved and resume.stat(ROOT / k) != stats[k])
        moved += sorted(V.rel(pathlib.Path(d)) + "/" for d in dirs if resume.stat(d) != dir_stats[d])
        moved_dirs = [m for m in moved if m.endswith("/")]
        stale = {k for k in ins if k in moved or any(k.startswith(m) for m in moved_dirs)} \
            or (set(ins) if moved_dirs else set())   # a moved directory with no input left marks them all
        rec_ins = {k: (f"changed-during-run:{v}" if k in stale else v) for k, v in ins.items()}
        led["stages"][st["id"]] = {"ran": now(), "commands": st["run"], "inputs": rec_ins, "outputs": V.hashes(outs)}
        write_json(ledger_path(subject), led)
        print(f"{subject}/{st['id']}: recorded {len(outs)} outputs ({len(changed)} changed)")
        if moved:
            print(f"{subject}/{st['id']}: inputs changed during the run, so it is stale: {moved[:5]}; rerun it")
    refresh_block()


def scanned_dirs(base, st):
    """The directories a stage's glob inputs scan (every subdirectory for **), as absolute paths, so a
    file added there and removed again during a run is seen (pipeline review 20 F1). A directory that also
    receives the stage's outputs is left out: its own writes would move it on every run. There only the
    set of matched inputs is compared, by the hashes at the end, a residual. Python's bytecode caches are
    kept out of input directories by PYTHONDONTWRITEBYTECODE in the commands' environment."""
    out_dirs = {str((ROOT / o[1:]) if o.startswith("/") else (base / o)).rsplit("/", 1)[0]
                for o in st.get("outputs", []) if not o.startswith("!")}
    dirs = set()
    for pat in st.get("inputs", []):
        if pat.startswith("!") or not any(c in pat for c in "*?["):
            continue
        b = ROOT if pat.startswith("/") else base
        parent = pat.lstrip("/").rsplit("/", 1)[0] if "/" in pat.lstrip("/") else ""
        if not parent:
            dirs.add(str(b))
        elif not any(c in parent for c in "*?["):
            dirs.add(str(b / parent))
        else:
            dirs |= {str(d) for d in b.glob(parent) if d.is_dir()}
            if "**" in parent:
                dirs.add(str(b / parent.split("**")[0]).rstrip("/"))
    return sorted(d for d in dirs if d not in out_dirs and not any(d.startswith(o + "/") for o in out_dirs if "**" in o))


def adopt(subject, target):
    """Record already-stored outputs only when a clean rebuild of HEAD's working tree reproduces them."""
    base, spec = V.pipeline(subject)
    st = next((s for s in spec["stages"] if s["id"] == target), None)
    if st is None or not st.get("run"):
        sys.exit(f"{subject}/{target}: no such stage with a tool")
    led = V.ledger(subject)
    for prev in spec["stages"]:
        if prev["id"] == target:
            break
        if prev.get("run") and V.stage_state(subject, prev, led)[0] != "current":
            sys.exit(f"{subject}/{target}: adopt {prev['id']} first (stages are recorded in order)")
    diff = V.reproduce(subject, target).get(target)
    if diff is None:
        need = V.missing_tools(st)
        sys.exit(f"{subject}/{target}: " + (f"needs {', '.join(need)} to be rebuilt" if need else
                 "not reproducible by declaration; run it instead"))
    if diff:
        sys.exit(f"{subject}/{target}: a clean rebuild differs in {len(diff)} file(s), e.g. {diff[:5]}; "
                 f"the stored outputs are not what the tools make. Run the stage instead")
    led["stages"][target] = {"ran": now(), "adopted": True, "commands": st["run"],
                             "inputs": V.hashes(V.expand(base, st["inputs"])),
                             "outputs": V.hashes(V.expand(base, st["outputs"]))}
    write_json(ledger_path(subject), led)
    print(f"{subject}/{target}: reproduced byte for byte in a clean export; recorded")
    refresh_block()


# A review answers one declared question (note 15 §7.16 rule 2 for the trace review: "would a careful
# teacher accept this as showing every step a learner takes?"). Its file states the question, a verdict,
# the findings that answer the question, and hands every other finding on to the stage it belongs to,
# so a finding outside the question cannot fail the review (decisions.md, "A review answers its declared
# question; other findings are handed on to their stage").
SEC_Q, SEC_V, SEC_F, SEC_H = "## Question", "## Verdict", "## Findings on the question", "## Handed on"


def norm(s):
    return " ".join(s.split()).lower()


def sections(text):
    out, cur = {}, None
    for line in text.split("\n"):
        if line.startswith("## "):
            cur = line.strip()
            out[cur] = []
        elif cur:
            out[cur].append(line)
    return out


def items(lines):
    import re
    return [l for l in lines if re.match(r"^\s{0,3}(?:[-*]|\d+\.)\s+\S", l)]


def review_form_errors(subject, rv, text, verdict, stage_ids):
    """What keeps a review file from being recorded: the declared question absent, a verdict that does not
    match, a fail with no finding on the question, a handed-on finding that names no stage."""
    import re
    q = rv.get("question")
    if not q:
        return [f"{subject}/{rv['id']} declares no question; add \"question\": \"<the one question this review answers>\" "
                f"to its entry under \"reviews\" in pipeline.json, quoted from the rule it governs ({rv.get('governs', '?')})"]
    errs, sec = [], sections(text)
    if norm(q) not in norm("\n".join(sec.get(SEC_Q, []))):
        errs.append(f"the file's '{SEC_Q}' section does not state the declared question: {q!r}")
    vtext = norm("\n".join(sec.get(SEC_V, []))[:400])
    said = "fail" if "not accepted" in vtext else ("pass" if "accepted" in vtext else None)
    if said is None:
        errs.append(f"the file's '{SEC_V}' section says neither 'Accepted' nor 'Not accepted'")
    elif said != verdict:
        errs.append(f"--verdict {verdict}, but the file's verdict is {'Not accepted' if said == 'fail' else 'Accepted'}")
    if verdict == "fail" and not items(sec.get(SEC_F, [])):
        errs.append(f"a fail needs at least one finding listed under '{SEC_F}': only findings on the question fail this review; "
                    f"list the others under '{SEC_H}', each as - `<stage>`: ...")
    for l in sec.get(SEC_H, []):
        if not l.strip() or l[0] in " \t":
            continue   # a blank line, or an indented continuation or sub-bullet of the item above
        m = re.match(r"^(?:[-*]|\d+\.)\s+`([^`]+)`", l)
        if not m or m.group(1) not in stage_ids:
            errs.append(f"each line under '{SEC_H}' is an item naming a stage of {subject} (one of {sorted(stage_ids)}), "
                        f"as - `<stage>`: ...: {l.strip()[:80]!r}")
    return errs


# A review of something a player handles (compiled items, interfaces, the game's screens) also looks at it
# rendered and says whether it is acceptable: "Would you be proud of this?" (decisions.md, "Reviews of what a
# player handles look at it rendered"). The articulated checks catch what their categories name; this step
# catches what fits none of them. A review entry (pipeline.json) or tool (owners.json) asks for it with
# "look": true.
SEC_SAW, SEC_PROUD = "## What I saw", "## Would I be proud of it?"
IMAGE_MAGIC = (b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff", b"RIFF")
LOOK_FORM = f"""{SEC_SAW}

![<what this is: item, mode, state>](<screenshot committed with this review, e.g. img/<name>.png>)

<what is on the screen, in plain words: what the player sees, what they would do, what looks wrong or odd>

(one image and one description per item or screen looked at; render them now, e.g. cd interfaces && npm run dev,
then a Playwright page.screenshot; a screenshot already in the repository is refused)

{SEC_PROUD}

Yes. | No. <why, in a few sentences: would a careful teacher and a careful designer ship this as it stands?>"""


def look_errors(text, verdict, review_file):
    """What keeps a look from counting: no rendered image on file, an image with no description of what was
    seen, no yes or no on pride, or 'No' with a pass. Returns (errors, {image: sha256}, warnings): an image
    that is not a PNG, JPEG or WebP by its signature, not under the review's folder, or a blob already in
    HEAD is a warning printed and kept in the record, not a refusal (note 87 R5)."""
    import re
    sec, errs, warns = sections(text), [], []
    saw = sec.get(SEC_SAW, [])
    imgs = [(i, m.group(1)) for i, l in enumerate(saw) for m in re.finditer(r"!\[[^\]]*\]\(([^)\s]+)\)", l)]
    looked = {}
    here = (ROOT / review_file).parent.resolve()
    committed = None
    for k, (i, path) in enumerate(imgs):
        f = (here / path).resolve()
        if not f.is_file():
            errs.append(f"{path}: no such file; save the screenshot and link it")
            continue
        if here not in f.parents:
            warns.append(f"{path}: not under the review's folder ({V.rel(here) if ROOT in here.parents or here == ROOT else here}/)")
        head = f.read_bytes()[:12]
        if not any(head.startswith(m) for m in IMAGE_MAGIC) or not (head[:4] != b"RIFF" or head[8:12] == b"WEBP"):
            warns.append(f"{path}: not a PNG, JPEG or WebP by its signature")
        if committed is None:
            tree = V.git("ls-tree", "-r", "HEAD") or ""
            committed = {l.split()[2] for l in tree.splitlines() if l.split()[1:2] == ["blob"]}
        if (V.git("hash-object", str(f)) or "").strip() in committed:
            warns.append(f"{path}: the same image is already committed; is it of what is there now?")
        end = imgs[k + 1][0] if k + 1 < len(imgs) else len(saw)
        words = len(" ".join(re.sub(r"!\[[^\]]*\]\([^)]*\)", "", l) for l in saw[i:end]).split())
        if words < 12:
            errs.append(f"{path}: say what you saw in it, in at least a sentence or two ({words} words)")
        try:
            looked[V.rel(f)] = V.sha(f)
        except ValueError:
            looked[str(f)] = V.sha(f)
    if not looked and not any("no such file" in e for e in errs):
        errs.append(f"'{SEC_SAW}' holds no rendered image (![...](path)): a look is of the thing rendered, not of its code")
    proud = " ".join(sec.get(SEC_PROUD, [])).strip()
    ans = proud.split()[0].strip(".,:;").lower() if proud else ""
    if ans not in ("yes", "no"):
        errs.append(f"'{SEC_PROUD}' starts with Yes or No")
    elif len(proud.split()) < 12:
        errs.append(f"'{SEC_PROUD}': give the reason, not only {ans}")
    elif ans == "no" and verdict == "pass":
        errs.append("not proud of it is not accepted: a 'No' here is a fail")
    for w in warns:
        print(f"look warning: {w}", file=sys.stderr)
    return errs, looked, warns


def review_form(subject, rid):
    base, spec = V.pipeline(subject)
    rv = next((r for r in spec.get("reviews", []) if r["id"] == rid), None)
    if rv is None:
        sys.exit(f"{subject} declares no review {rid}")
    q = rv.get("question") or "<declare \"question\" on this review in pipeline.json first>"
    stages = ", ".join(f"`{s['id']}`" for s in spec["stages"])
    print(f"""# <title>

Reviewed: {subject} stages {', '.join(rv['of'])}, at <commit>. Governing: {rv.get('governs', '?')}.

{SEC_Q}

{q}

{SEC_V}

Accepted. | Not accepted.

{SEC_F}

- F1. <a finding that answers the question; only these can fail the review>

{SEC_H}

- `<stage>`: <a finding about another stage's work; it does not count toward this verdict>
  (stages: {stages})

Record it: python3 procedure/pipeline.py review {subject} {rid} --verdict pass|fail --file <this file> --by '<thread>'""")
    if rv.get("look"):
        print("\n" + LOOK_FORM)


def review(subject, rid, verdict, file, by):
    base, spec = V.pipeline(subject)
    rv = next((r for r in spec.get("reviews", []) if r["id"] == rid), None)
    if rv is None:
        sys.exit(f"{subject} declares no review {rid}")
    builders = {t.get("builder") for s in rv["of"] for t in [V.owner_of_stage(subject, s)] if t and t.get("builder")}
    if by in builders:
        sys.exit(f"{subject}/{rid}: {by!r} builds the reviewed stages' tool; a review is another thread's (W8, §7.16 rule 2)")
    if not (ROOT / file).is_file():
        sys.exit(f"{file}: the review must be a file in the repository")
    errs = review_form_errors(subject, rv, (ROOT / file).read_text(), verdict, {s["id"] for s in spec["stages"]})
    looked, lwarn = {}, []
    if rv.get("look"):
        le, looked, lwarn = look_errors((ROOT / file).read_text(), verdict, file)
        errs += le
    if errs:
        sys.exit(f"{subject}/{rid}: not recorded (python3 procedure/pipeline.py review-form {subject} {rid}):\n  - "
                 + "\n  - ".join(errs))
    led = V.ledger(subject)
    stages = {s["id"]: s for s in spec["stages"]}
    for s in rv["of"]:
        state = V.stage_state(subject, stages[s], led)[0]
        if state not in ("current", "no tool"):
            sys.exit(f"{subject}/{s} is {state}: a verdict binds to outputs the pipeline made; run it first")
    outs = sorted({p for s in rv["of"] for p in V.expand(base, stages[s]["outputs"])})
    led.setdefault("reviews", {})[rid] = {"verdict": verdict, "file": file, "by": by, "recorded": now(), "outputs": V.hashes(outs),
                                          **({"looked": looked} if looked else {}), **({"look_warnings": lwarn} if lwarn else {})}
    write_json(ledger_path(subject), led)
    print(f"{subject}/{rid}: {verdict} recorded against {len(outs)} outputs")
    refresh_block()


def bless(path, because, remove=False):
    k = V.kernel()
    p = V.rel(ROOT / path)
    if remove:
        k["files"].pop(p, None)
    else:
        cls = next((c for c, fs in V.kernel_files(k).items() if p in fs), None)
        if cls is None:
            sys.exit(f"{p} is not a kernel file (procedure/kernel.json 'classes')")
        if not V.resolves(because, path=p):
            sys.exit(f"'{because}' is neither a '## ' heading of docs/decisions.md nor a governing file "
                     f"(a review or a theory note, not {p} itself)")
        dec = (ROOT / "docs" / "decisions.md").read_text()
        fresh = because not in V.headings(V.git("show", "HEAD:docs/decisions.md"))
        if because in V.headings(dec) and fresh and not V.licenses(because, p, dec):
            sys.exit(f"'{because}' does not name {p} on its **Licenses:** line. The entry that licenses a kernel change "
                     f"names the files it governs: python3 procedure/decide.py add ... --licenses {p}")
        if cls == "procedure" and not fresh and not V.licenses(because, p, V.git("show", "HEAD:docs/decisions.md") or ""):
            sys.exit(f"{p} is procedure: changing it changes what counts as correct, so it needs a decisions.md "
                     f"entry added in this commit that names the rule it implements (CLAUDE.md rule 12), or, when the "
                     f"change only carries out an existing entry's text, that entry with {p} on its **Licenses:** line "
                     f"(note 87 R3). '{because}' is already in HEAD and does not license {p}")
        k["files"][p] = {"sha256": V.sha(ROOT / p), "because": because, "class": cls, "blessed": now()}
    write_json(ROOT / V.KERNEL, k)
    print(f"{p}: {'removed from' if remove else 'blessed in'} the kernel")


def tools():
    """Each tool of procedure/owners.json: status, builder, reviewer, and whether its review is current."""
    for t in V.owners():
        print(f"{t['id']:16} {t['status']:8} builder {t.get('builder') or 'unassigned'}")
        print(f"{'':16} {'':8} reviewer {t.get('reviewer') or 'unassigned'}; {V.tool_review_state(t)}")
        for w in t.get("work", []):
            print(f"{'':16} {'':8} work: {w}")


def review_tool(tid, verdict, file, by):
    """Bind a tool reviewer's verdict to the hashes of the tool's files (W8). The reviewer is the thread
    owners.json names, never the builder; a change to any of the files afterwards shows in status."""
    t = next((x for x in V.owners() if x["id"] == tid), None)
    if t is None:
        sys.exit(f"procedure/owners.json has no tool {tid}")
    if not t.get("reviewer"):
        sys.exit(f"{tid} has no reviewer in procedure/owners.json; the coordinator assigns one (W8)")
    if by != t["reviewer"]:
        sys.exit(f"--by must be {tid}'s reviewer as owners.json names it: {t['reviewer']!r}")
    if by == t.get("builder"):
        sys.exit(f"{tid}: the builder cannot review its own tool (W8)")
    if not (ROOT / file).is_file():
        sys.exit(f"{file}: the review must be a file in the repository")
    looked, lwarn = {}, []
    if t.get("look"):
        errs, looked, lwarn = look_errors((ROOT / file).read_text(), verdict, file)
        if errs:
            sys.exit(f"{tid}: not recorded; owners.json asks this tool's reviews to look at what the player sees:\n  - "
                     + "\n  - ".join(errs) + "\n\nThe form:\n\n" + LOOK_FORM)
    files = V.tool_files(t)
    if not files:
        sys.exit(f"{tid} has no files yet; there is nothing to review")
    k = V.kernel()["files"]
    unblessed = [f for f in files if f in k and k[f]["sha256"] != V.sha(ROOT / f)]
    if unblessed:
        sys.exit(f"{tid}: {unblessed[:3]} changed since blessed; a verdict binds to blessed files")
    recs = V.tool_reviews()
    recs[tid] = {"verdict": verdict, "file": file, "by": by, "recorded": now(), "files": V.hashes(files),
                 **({"looked": looked} if looked else {}), **({"look_warnings": lwarn} if lwarn else {})}
    write_json(ROOT / V.TOOL_REVIEWS, recs)
    print(f"{tid}: {verdict} recorded against {len(files)} files")
    refresh_block()


def refresh_block(force=False):
    """Rewrite docs/status.md, the generated status of every pipeline and tool (note 87 R6), when it exists
    (or force: create it)."""
    p = ROOT / V.STATUS
    if not (p.is_file() or force):
        return
    new = V.status_text()
    if not p.is_file() or p.read_text() != new:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(new)
        print(f"{V.STATUS}: regenerated")


def classify(cls, pattern, because, remove=False):
    """Add or remove a glob in a kernel class. Changing the classes changes what counts as correct, so
    it needs a decisions.md heading added in this commit (verify --commit checks classes_because)."""
    k = V.kernel()
    if cls not in k["classes"]:
        sys.exit(f"no kernel class {cls}; classes: {sorted(k['classes'])}")
    if because in V.headings(V.git("show", "HEAD:docs/decisions.md")) or because not in V.headings((ROOT / "docs" / "decisions.md").read_text()):
        sys.exit(f"'{because}' must be a '## ' heading of docs/decisions.md added in this commit")
    globs = k["classes"][cls]
    if remove:
        if pattern not in globs:
            sys.exit(f"{pattern} is not in class {cls}")
        globs.remove(pattern)
    elif pattern not in globs:
        globs.append(pattern)
    k["classes_because"] = because
    write_json(ROOT / V.KERNEL, k)
    new = [f for f in V.kernel_files(k)[cls] if f not in k["files"]]
    print(f"class {cls}: {'removed' if remove else 'added'} {pattern}" +
          (f"; now bless {new}" if new and not remove else ""))


def preview(subject, family, out=None):
    """Render one family's items from the current inputs, for a look (decision 'A family's items can be
    previewed without a pipeline run'). The subject declares the commands in pipeline.json:

        "preview": {"run": [[cmd, ...], ...], "governs": "...", "note": "..."}

    with '{family}' and '{out}' substituted ('{out}' is an empty folder for the images). They run in a
    scratch copy of the working tree (tracked and untracked files, node_modules linked). The real tree's
    changed and untracked files are compared around each command, and a change there is printed, never
    undone and not refused (note 87 R4: the commit gate stays the gate for derived files). Residual: a
    write inside a git-ignored path (an installed node_modules) is not seen. The images
    are copied to `out` (default a new temporary folder) with preview.json: the subject, family, HEAD,
    whether the tree differed from HEAD, and each image's hash. Refuses when nothing was rendered."""
    import shutil, tempfile
    base, spec = V.pipeline(subject)
    pv = spec.get("preview")
    if not pv or not pv.get("run"):
        reg = ROOT / "procedure/owners.json"
        owner = next((t.get("builder") for t in (json.loads(reg.read_text())["tools"] if reg.exists() else [])
                      if f"{subject}/interfaces" in (t.get("stages") or [])), None)
        sys.exit(f"{subject} declares no preview in pipeline.json; its commands come from the subject's tools and "
                 f"the builder of its interfaces stage ({owner or 'none declared for ' + subject + '/interfaces'})")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        files = (V.git("ls-files", "-z", "-co", "--exclude-standard") or "").split("\0")
        for f in filter(None, files):
            src = ROOT / f
            if src.is_file():
                (tmp / f).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, tmp / f)
            if f.endswith("package.json") and (src.parent / "node_modules").is_dir() and not (tmp / f).parent.joinpath("node_modules").exists():
                (tmp / f).parent.joinpath("node_modules").symlink_to(src.parent / "node_modules")
        cbase = tmp / V.rel(base)
        imgs = tmp / ".preview"
        imgs.mkdir()

        def real_tree():
            # pipeline review 12: a linked node_modules resolves '..' and module paths into the real
            # repository, so the copy alone does not keep writes out; the real tree is compared too
            st = V.git("status", "--porcelain", "-z", "-uall") or ""
            return {e[3:]: (V.sha(ROOT / e[3:]) if (ROOT / e[3:]).is_file() else "deleted")
                    for e in filter(None, st.split("\0"))}
        before = real_tree()
        for cmd in pv["run"]:
            cmd = [c.replace("{family}", family).replace("{out}", str(imgs)) for c in cmd]
            r = subprocess.run(cmd, cwd=cbase, env=dict(os.environ, PIPELINE_PREVIEW=family))
            after = real_tree()
            stray = sorted(f for f in set(before) | set(after) if before.get(f) != after.get(f))
            if stray:
                # note 87 R4: listed, never undone and not refused; the commit gate stays the gate for derived files
                print(f"{subject} preview {family}: the repository changed while {' '.join(cmd)} ran: {stray[:8]}. "
                      "If the command wrote them, fix it and undo them; edits of your own made meanwhile need nothing. "
                      "Nothing was touched.", file=sys.stderr)
                before = after
            if r.returncode != 0:
                sys.exit(f"{subject} preview {family}: {' '.join(cmd)} exited {r.returncode}; nothing was rendered")
        got = sorted(p for p in imgs.rglob("*") if p.is_file() and any(p.read_bytes()[:12].startswith(m) for m in IMAGE_MAGIC))
        if not got:
            sys.exit(f"{subject} preview {family}: the commands rendered no image into {{out}}")
        dest = pathlib.Path(out).resolve() if out else pathlib.Path(tempfile.mkdtemp(prefix=f"preview-{subject}-"))
        dest.mkdir(parents=True, exist_ok=True)
        shas = {}
        names = {}
        for p in got:
            names.setdefault(p.relative_to(imgs).as_posix().replace("/", "__"), []).append(p)
        clash = sorted(n for n, ps in names.items() if len(ps) > 1)
        if clash:
            sys.exit(f"{subject} preview {family}: images whose names collide once flattened: {clash[:5]}; rename them")
        for name, (p,) in names.items():
            shutil.copy2(p, dest / name)
            shas[name] = V.sha(dest / name)
        head = (V.git("rev-parse", "HEAD") or "").strip()
        dirty = bool((V.git("status", "--porcelain") or "").strip())
        (dest / "preview.json").write_text(json.dumps({"subject": subject, "family": family, "head": head,
                                                        "tree_differs_from_head": dirty, "images": shas}, indent=1) + "\n")
    for n in shas:
        print(dest / n)
    print(f"{len(shas)} image(s) of {subject}/{family} at {dest} (preview.json records the commit); "
          "attach one to a look ('## What I saw') by saving it next to the review")


def main(argv):
    V.install_hooks()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("status"); a.add_argument("subject", nargs="?")
    a.add_argument("--write", action="store_true", help="regenerate docs/status.md")
    sub.add_parser("tools")
    a = sub.add_parser("review-tool"); a.add_argument("tool")
    a.add_argument("--verdict", choices=["pass", "fail"], required=True); a.add_argument("--file", required=True)
    a.add_argument("--by", required=True, help="the reviewer thread, exactly as owners.json names it")
    a = sub.add_parser("run"); a.add_argument("subject"); a.add_argument("stage"); a.add_argument("--force", action="store_true")
    a = sub.add_parser("adopt"); a.add_argument("subject"); a.add_argument("stage")
    a = sub.add_parser("review-form"); a.add_argument("subject"); a.add_argument("review")
    a = sub.add_parser("review"); a.add_argument("subject"); a.add_argument("review")
    a.add_argument("--verdict", choices=["pass", "fail"], required=True); a.add_argument("--file", required=True)
    a.add_argument("--by", required=True, help="the reviewing thread; refused if it builds the reviewed stages' tool")
    a = sub.add_parser("preview"); a.add_argument("subject"); a.add_argument("family")
    a.add_argument("--out", help="folder for the images (default: a new temporary folder)")
    a = sub.add_parser("bless"); a.add_argument("path"); a.add_argument("--because", default="")
    a.add_argument("--remove", action="store_true")
    a = sub.add_parser("classify"); a.add_argument("cls"); a.add_argument("pattern")
    a.add_argument("--because", required=True); a.add_argument("--remove", action="store_true")
    o = ap.parse_args(argv)
    if o.cmd == "status":
        if o.write:
            refresh_block(force=True)
            return
        for s in ([o.subject] if o.subject else V.subjects()):
            status(s)
    elif o.cmd == "tools":
        tools()
    elif o.cmd == "review-tool":
        review_tool(o.tool, o.verdict, o.file, o.by)
    elif o.cmd == "run":
        run(o.subject, o.stage, o.force)
    elif o.cmd == "adopt":
        adopt(o.subject, o.stage)
    elif o.cmd == "review-form":
        review_form(o.subject, o.review)
    elif o.cmd == "review":
        review(o.subject, o.review, o.verdict, o.file, o.by)
    elif o.cmd == "preview":
        preview(o.subject, o.family, o.out)
    elif o.cmd == "bless":
        if not o.remove and not o.because:
            sys.exit("--because '<decisions.md heading or file>' is required")
        bless(o.path, o.because, o.remove)
    elif o.cmd == "classify":
        classify(o.cls, o.pattern, o.because, o.remove)


if __name__ == "__main__":
    main(sys.argv[1:])
