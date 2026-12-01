#!/usr/bin/env python3
"""The small independent checker (note 66 §4): did the declared tools make what is stored?

Usage:
    python3 procedure/verify.py            # every subject's ledger and the kernel
    python3 procedure/verify.py --commit   # the same, plus: kernel changes since HEAD carry a new decision
    python3 procedure/verify.py --full     # also rebuild every reproducible stage in a clean export and compare

It knows only four things, and implements no rule of procedure P:

  1. A pipeline (content/<s>/procedure/pipeline.json, or a folder named in procedure/pipelines.json)
     declares, per stage, the commands
     that make it, the files it reads (inputs) and the files it alone writes (outputs).
  2. The ledger (content/<s>/procedure/ledger.json) records, for the last run of each stage through
     procedure/pipeline.py, the hash of every input and every output.
  3. The kernel (procedure/kernel.json) lists the files whose edits change what counts as correct
     (constructors, checks, gates, productions, pipelines, this file) and, for each, the hash that was
     blessed and the governing text that blessed it.
  4. HEAD, through git.

Findings:
  error   an output differs from what its stage's last run wrote (edited by hand, or written by
          running a tool outside the pipeline); a kernel file whose hash was not blessed; a blessing
          whose reason does not resolve; with --commit, a kernel file changed since HEAD whose
          blessing is not a decisions.md heading added since HEAD (procedure class).
  warn    a stage whose inputs changed since it ran (stale: rerun it), or never run through the
          pipeline, or a review that does not cover the stage's current outputs.

This file is in the kernel. The commit hook runs HEAD's copy of it, not the working tree's, so an
edit to it is judged by the version before the edit.
Exit 0 with no errors, 1 otherwise.
"""
import fnmatch, hashlib, json, os, pathlib, re, shutil, subprocess, sys, tempfile

def _root():
    """The repository: this file's, or, when HEAD's copy is piped to python (the commit hook), the cwd's."""
    f = pathlib.Path(globals().get("__file__", "<stdin>"))
    if f.is_file():
        return f.resolve().parent.parent
    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
    return pathlib.Path(top or ".").resolve()


ROOT = _root()
KERNEL = "procedure/kernel.json"
BASE = os.environ.get("VERIFY_BASE", "HEAD")   # what --commit compares against (the pre-push gate sets it)
HOOKS = "procedure/githooks"


def install_hooks(root=ROOT):
    """Point git at the committed hooks (procedure/githooks): the commit, merge and push gates and the
    snapshot after a sent ask. Every procedure tool calls this, so a clone is gated from its first use
    of any tool; it does nothing when already set or outside a git checkout."""
    if not (root / HOOKS).is_dir() or git("rev-parse", "--git-dir", root=root) is None:
        return
    if (git("config", "core.hooksPath", root=root) or "").strip() != HOOKS:
        subprocess.run(["git", "config", "core.hooksPath", HOOKS], cwd=root, capture_output=True)


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def rel(p, root=ROOT):
    return pathlib.Path(p).resolve().relative_to(root.resolve()).as_posix()


def git(*args, root=ROOT):
    r = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


# ---------------------------------------------------------------- what a stage owns (one implementation)

REGISTRY = "procedure/pipelines.json"


def registry(root=ROOT):
    """Pipelines that are not a subject's: {name: folder holding pipeline.json and ledger.json}."""
    p = root / REGISTRY
    return json.loads(p.read_text())["pipelines"] if p.exists() else {}


def subjects(root=ROOT):
    """Every pipeline's name: the subjects (content/<s>/procedure/pipeline.json) and the registry's."""
    subj = {p.parent.parent.name for p in (root / "content").glob("*/procedure/pipeline.json")}
    return sorted(subj | {n for n, d in registry(root).items() if (root / d / "pipeline.json").is_file()})


def base_dir(subject, root=ROOT):
    """The folder a pipeline's commands run in, its relative globs start from, and its ledger sits in."""
    reg = registry(root)
    return root / reg[subject] if subject in reg else root / "content" / subject / "procedure"


def missing_tools(stage):
    """Programs a stage 'requires' that are not on PATH (status says so; verify --full skips it)."""
    return [t for t in stage.get("requires", []) if shutil.which(t) is None]


def pipeline(subject, root=ROOT):
    base = base_dir(subject, root)
    return base, json.loads((base / "pipeline.json").read_text())


def expand(base, patterns, root=ROOT):
    """Repo-relative paths of the existing files the patterns name. A pattern starting with '/' is
    relative to the repository root, any other to the subject's procedure folder. '!pat' excludes."""
    inc, exc = [], []
    for pat in patterns:
        (exc if pat.startswith("!") else inc).append(pat.lstrip("!"))

    def files(pat):
        b = root if pat.startswith("/") else base
        return {rel(p, root) for p in b.glob(pat.lstrip("/")) if p.is_file()}
    out = set().union(*(files(p) for p in inc)) if inc else set()
    for p in exc:
        out -= files(p)
    return sorted(out)


def owns(base, stage, path, root=ROOT):
    """Whether repo-relative path is one of the stage's outputs (it need not exist)."""
    def match(pat):
        full = (root.as_posix() + pat) if pat.startswith("/") else (base / pat).as_posix()
        return fnmatch.fnmatch((root / path).as_posix(), full)
    pats = stage.get("outputs", [])
    return any(match(p) for p in pats if not p.startswith("!")) and \
        not any(match(p[1:]) for p in pats if p.startswith("!"))


def hashes(paths, root=ROOT):
    return {p: sha(root / p) for p in paths}


def ledger(subject, root=ROOT):
    p = base_dir(subject, root) / "ledger.json"
    return json.loads(p.read_text()) if p.exists() else {"stages": {}, "reviews": {}}


# ---------------------------------------------------------------- what changed since a commit (note 115 R2)

def stat(path):
    """A file's stat as [mtime_ns, ctime_ns, size, inode], or None if it is missing. A write changes it
    even when the content is put back; ctime cannot be set back by the writer."""
    try:
        s = os.stat(path)
    except OSError:
        return None
    return [s.st_mtime_ns, s.st_ctime_ns, s.st_size, s.st_ino]


def head(root=ROOT):
    """The commit checked out, or None outside a git checkout or before the first commit."""
    out = git("rev-parse", "--verify", "-q", "HEAD^{commit}", root=root)
    return out.strip() if out else None


def has_commit(b, root=ROOT):
    """Whether commit b is in this clone (one made and never pushed is not in a fresh clone)."""
    return bool(b) and git("cat-file", "-e", f"{b}^{{commit}}", root=root) is not None


def differs(b, paths, root=ROOT):
    """Of the repo-relative paths, those git reports different between commit b and the working tree:
    changed, removed, or not in b. Git's record of what changed, never a digest of ours (note 115 R2)."""
    paths, out = sorted(set(paths)), set()
    for i in range(0, len(paths), 400):
        chunk = paths[i:i + 400]
        d = git("diff", "--name-only", "--no-renames", "-z", b, "--", *(":(literal)" + p for p in chunk), root=root)
        t = git("ls-tree", "-r", "--name-only", "-z", "--full-tree", b, "--", *chunk, root=root)
        if d is None or t is None:
            return set(paths)
        out |= set(filter(None, d.split("\0"))) | (set(chunk) - set(filter(None, t.split("\0"))))
    return out


def blob(b, p, root=ROOT):
    """The file p as commit b holds it, or None."""
    r = subprocess.run(["git", "cat-file", "blob", f"{b}:{p}"], cwd=root, capture_output=True)
    return r.stdout if r.returncode == 0 else None


def form(p, data):
    """What a reader of p is affected by (note 115 R2): a .json file's parsed value (types and key order
    kept, layout dropped), a .py file's syntax tree (comments and layout dropped). None for any other file,
    whose every change counts."""
    import ast
    try:
        if p.endswith(".json"):
            return json.dumps(json.loads(data))
        if p.endswith(".py"):
            return ast.dump(ast.parse(data))
    except (ValueError, SyntaxError):
        return None
    return None


def same_form(b, p, root=ROOT):
    """Whether p, which git reports changed since b, is still equal to b's by what affects results."""
    old = blob(b, p, root)
    try:
        new = (root / p).read_bytes()
    except OSError:
        return False
    if old is None:
        return False
    a = form(p, old)
    return a is not None and a == form(p, new)


def stat_holds(p, v, root=ROOT):
    """Whether p, which was not committed when it was read, is as it was read: its stat is unchanged. In
    the commit and push gates the tree verified is an export, so the stat is the checkout's (VERIFY_WORKTREE)
    and git must report the checkout's file equal to the staged one (or the pushed commit's,
    VERIFY_TREEISH)."""
    wt = os.environ.get("VERIFY_WORKTREE")
    if not wt:
        return stat(root / p) == v
    if stat(pathlib.Path(wt) / p) != v:
        return False
    tree = os.environ.get("VERIFY_TREEISH")
    r = subprocess.run(["git", "diff", "--quiet", *([tree] if tree else []), "--", ":(literal)" + p], cwd=root,
                       env=dict(os.environ, GIT_WORK_TREE=wt), capture_output=True)
    return r.returncode == 0


def changed(b, files, root=ROOT):
    """files maps a repo-relative path to None (read as commit b holds it) or to its stat when read (it was
    not committed then). The ones changed since by what affects results (note 115 R2), all of them when b
    is not in this clone."""
    if not has_commit(b, root):
        return sorted(files)
    at_b = [p for p, v in files.items() if v is None]
    out = [p for p in differs(b, at_b, root) if not same_form(b, p, root)]
    out += [p for p, v in files.items() if v is not None and not stat_holds(p, v, root)]
    return sorted(out)


def stage_state(subject, stage, led, root=ROOT):
    """'no tool' | 'not run' | 'stale' | 'current', and the files that make it stale (note 115 R4): the
    matched inputs differ from those it ran on, one changed since by what affects results, one changed
    while it ran, or an output it wrote is gone. Outputs are compared with nothing."""
    base = base_dir(subject, root)
    if not stage.get("run"):
        outs = expand(base, stage.get("outputs", []), root)
        return ("no tool", outs) if outs else ("no tool", [])
    rec = led["stages"].get(stage["id"])
    if rec is None or "base" not in rec:
        return "not run", []
    gone = sorted(set(rec["outputs"]) - set(expand(base, stage["outputs"], root)))
    diff = set(expand(base, stage["inputs"], root)) ^ set(rec["inputs"])
    diff |= set(rec.get("moved", [])) | set(gone)
    if diff:
        return "stale", sorted(diff)
    ch = changed(rec["base"], rec["inputs"], root)
    return ("stale", ch) if ch else ("current", [])


def review_state(subject, rv, led, root=ROOT):
    """Whether the last passing review covers the current outputs of the stages it reviews."""
    base, spec = pipeline(subject, root)
    stages = {s["id"]: s for s in spec["stages"]}
    rec = led.get("reviews", {}).get(rv["id"])
    cur = hashes(sorted({p for s in rv["of"] for p in expand(base, stages[s]["outputs"], root)}), root)
    if rec is None:
        return "none recorded"
    if rec["verdict"] != "pass":
        return f"last verdict {rec['verdict']} ({rec['file']})"
    return "covers the current outputs" if rec["outputs"] == cur else f"outputs changed since the pass ({rec['file']})"


# ---------------------------------------------------------------- the kernel

def kernel(root=ROOT):
    return json.loads((root / KERNEL).read_text())


def kernel_files(k, root=ROOT):
    return {c: expand(root, ["/" + g.lstrip("/") for g in k["classes"][c]], root) for c in k["classes"]}


def headings(text):
    return {m.strip() for m in re.findall(r"^##\s+(.+)$", text or "", re.M)}


GOVERNING = ("docs/reviews/*", "docs/reviews/**/*", "docs/theory/*.md", "content/*/reviews/*", "content/*/reviews/**/*")


def resolves(because, root=ROOT, path=None):
    """A reason resolves if it is a '## ' heading of docs/decisions.md, or a governing file (a review or
    a theory note, note 66 §4 item 2) other than the blessed file itself."""
    dec = (root / "docs" / "decisions.md").read_text()
    if because in headings(dec):
        return True
    f = because.split("#")[0]
    return (root / f).is_file() and f != path and any(fnmatch.fnmatch(f, g) for g in GOVERNING)


def entry(heading, text):
    m = re.search(r"^## " + re.escape(heading) + r"\s*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1) if m else None


def licenses(heading, path, text):
    """Whether the decisions.md entry names path (or a glob matching it) on its '**Licenses:**' line
    (procedure/decide.py add --licenses), so a blessing is tied to the entry that licenses it."""
    body = entry(heading, text)
    m = re.search(r"^\*\*Licenses:\*\* (.+)$", body or "", re.M)
    return bool(m) and any(fnmatch.fnmatch(path, g) for g in re.findall(r"`([^`]+)`", m.group(1)) if names_files(g))


def names_files(g):
    """A licence names files: a path, or a glob of one folder level per segment whose file name keeps
    an extension (procedure/*.py, content/*/procedure/pipeline.json; not **, procedure/* or *).
    Tool review 2 of pipeline, R2."""
    d, _, name = g.rpartition("/")
    if "*" not in g and "?" not in g and "[" not in g:
        return bool(d) and bool(name)      # a path names its file, with or without an extension (git hooks have none)
    return "**" not in g and bool(d) and bool(re.search(r"\.[A-Za-z0-9]+$", name)) and name.replace("*", "") not in ("", ".")


def check_kernel(commit, root=ROOT):
    errs = []
    k = kernel(root)
    blessed = k["files"]
    head = json.loads(git("show", f"{BASE}:{KERNEL}", root=root) or '{"files": {}}')
    head_k = head["files"]
    head_dec = headings(git("show", f"{BASE}:docs/decisions.md", root=root))
    dec_text = (root / "docs" / "decisions.md").read_text() if (root / "docs" / "decisions.md").is_file() else ""
    if commit and head.get("classes") is not None and head["classes"] != k["classes"] \
            and (k.get("classes_because") in head_dec or not resolves(k.get("classes_because", ""), root)):
        errs.append("kernel: the kernel's classes changed; set classes_because to a decisions.md heading added in this commit")
    seen = set()
    for cls, files in kernel_files(k, root).items():
        for f in files:
            seen.add(f)
            b = blessed.get(f)
            if b is None:
                errs.append(f"kernel: {f} is not blessed (python3 procedure/pipeline.py bless {f} --because '<decision heading>')")
                continue
            if b["sha256"] != sha(root / f):
                errs.append(f"kernel: {f} changed since it was blessed ({b['because']}); bless the change with its governing text")
                continue
            if not resolves(b["because"], root, f):
                errs.append(f"kernel: {f}'s blessing '{b['because']}' is neither a decisions.md heading nor a governing "
                            f"file (a review or a theory note other than {f})")
            new = head_k.get(f, {}).get("sha256") != b["sha256"]
            head_text = git("show", f"{BASE}:docs/decisions.md", root=root) or ""
            # the existing entry must license f as it stood in BASE: a Licenses line edited in this commit does not count
            if commit and cls == "procedure" and new and b["because"] in head_dec and not licenses(b["because"], f, head_text):
                # note 87 R3: an existing entry may bless a change that carries out its text, if it already licenses f
                errs.append(f"kernel: {f} is procedure; its change needs a decisions.md entry added in this commit, or an "
                            f"existing entry whose text the change carries out and whose **Licenses:** line names it "
                            f"('{b['because']}' was already in {BASE} and does not)")
            elif commit and new and b["because"] in headings(dec_text) and not licenses(b["because"], f, dec_text):
                errs.append(f"kernel: {f} is blessed by '{b['because']}', whose **Licenses:** line does not name it "
                            f"(procedure/decide.py add --licenses {f})")
    for f in blessed:
        if f not in seen:
            errs.append(f"kernel: {f} is blessed but no longer exists or is no longer kernel (bless --remove it)")
    return errs


# ---------------------------------------------------------------- ownership (docs/workflow-correction.md W8)

def owners(root=ROOT):
    p = root / "procedure" / "owners.json"
    return json.loads(p.read_text())["tools"] if p.exists() else []


def owner_of_stage(subject, sid, root=ROOT):
    return next((t for t in owners(root) if any(fnmatch.fnmatch(f"{subject}/{sid}", g) for g in t.get("stages", []))), None)


def check_owners(root=ROOT):
    """Input parse of procedure/owners.json: one tool per file and per stage, reviewer not the builder."""
    errs, by_file, by_stage = [], {}, {}
    stages = {f"{s}/{st['id']}" for s in subjects(root) for st in pipeline(s, root)[1]["stages"]}
    for t in owners(root):
        if t.get("builder") and t.get("builder") == t.get("reviewer"):
            errs.append(f"owners: {t['id']} has the same thread as builder and reviewer (W8)")
        for pat in t.get("stages", []):
            hits = sorted(x for x in stages if fnmatch.fnmatch(x, pat))
            if not hits and t.get("status") != "missing":
                errs.append(f"owners: {t['id']} names stage {pat}, which no pipeline declares")
            for st in hits:
                if st in by_stage:
                    errs.append(f"owners: stage {st} belongs to both {by_stage[st]} and {t['id']} (one tool per stage)")
                by_stage[st] = t["id"]
        for f in expand(root, ["/" + g for g in t.get("files", [])], root):
            if f in by_file:
                errs.append(f"owners: {f} belongs to both {by_file[f]} and {t['id']} (one builder per file, W8)")
            by_file[f] = t["id"]
    return errs


# ---------------------------------------------------------------- tool reviews (W8; owners.json)

TOOL_REVIEWS = "procedure/tool-reviews.json"


RECORDS = {KERNEL, "procedure/tool-reviews.json"}   # written by the tool as records, not part of what is reviewed


def tool_files(tool, root=ROOT):
    return [f for f in expand(root, ["/" + g for g in tool.get("files", [])], root) if f not in RECORDS]


def tool_reviews(root=ROOT):
    p = root / TOOL_REVIEWS
    return json.loads(p.read_text()) if p.exists() else {}


def tool_review_state(tool, root=ROOT):
    """Whether the tool's last review passed and covers its files as they are now."""
    rec = tool_reviews(root).get(tool["id"])
    if rec is None:
        return "no review recorded"
    if rec["verdict"] != "pass":
        return f"last verdict {rec['verdict']} ({rec['file']})"
    cur = hashes(tool_files(tool, root), root)
    changed = sorted(k for k in set(cur) | set(rec["files"]) if cur.get(k) != rec["files"].get(k))
    return "reviewed; covers the current files" if not changed else \
        f"files changed since the pass ({rec['file']}): {changed[:3]}"


# ---------------------------------------------------------------- theory notes (the index and the files agree)

def theory_findings(root=ROOT):
    """docs/theory/README.md and the numbered notes agree: every note has a row and every row a file,
    a number is used once (an open problem and its resolution may share one), and the counter is above
    every number in use. procedure/note.py and ask.py send are the allocator; this re-derives it."""
    th = root / "docs" / "theory"
    if not (th / "README.md").is_file():
        return []
    idx = (th / "README.md").read_text()
    m = re.search(r"Next free number: \*\*(\d+)\*\*", idx)
    errs = [] if m else ["notes: docs/theory/README.md has no 'Next free number: **N**'"]
    rows = set(re.findall(r"\]\(([0-9][^)/#]*\.md)\)", idx))
    # a note's own row is the table row whose first cell links it; two such rows are two live versions
    # (decision 2026-11-30 "Packages are installed, not tracked, and CI is split by cost": 71 and 72 had one each, unseen by the set above)
    own = re.findall(r"^\| \[[0-9]+\]\(([0-9][^)/#]*\.md)\)", idx, re.M)
    errs += [f"notes: {f} has {own.count(f)} rows in docs/theory/README.md; keep the one that agrees with the note"
             for f in sorted(set(own)) if own.count(f) > 1]
    by = {}
    for f in th.glob("[0-9]*.md"):
        by.setdefault(int(f.name.split("-")[0]), []).append(f.name)
    files = {n for ns in by.values() for n in ns}
    errs += [f"notes: {f} has no row in docs/theory/README.md" for f in sorted(files - rows)]
    errs += [f"notes: the index links {f}, which does not exist" for f in sorted(rows - files)]
    for n, names in sorted(by.items()):
        if len(names) > 1 and not (len(names) == 2 and sum("-open-problem-" in x for x in names) == 1
                                   and sum(x.endswith("-resolution.md") for x in names) == 1):
            errs.append(f"notes: number {n} is used by {sorted(names)}; only an open problem and its resolution share a number")
    if m and by and int(m.group(1)) <= max(by):
        errs.append(f"notes: the index's next free number {m.group(1)} is not above the highest note, {max(by)}")
    return errs


# ---------------------------------------------------------------- decisions (supersession banners)

def banner(heading):
    """The line procedure/decide.py writes into a superseded text, and the one verify looks for."""
    return f'**Superseded** by [decisions.md, "{heading}"]'


def decision_findings(root=ROOT):
    """Every target an entry's '**Supersedes:**' line names carries that entry's banner."""
    errs = []
    if not (root / "docs" / "decisions.md").is_file():
        return []
    dec = (root / "docs" / "decisions.md").read_text()
    for m in re.finditer(r"^## (.+?)\n(.*?)(?=^## |\Z)", dec, re.M | re.S):
        sup = re.search(r"^\*\*Supersedes:\*\* (.+)$", m.group(2), re.M)
        if not sup:
            continue
        for t in re.findall(r"`([^`]+)`", sup.group(1)):
            path, _, anchor = t.partition("#")
            f = root / path
            if not f.is_file():
                errs.append(f"decisions: '{m.group(1)}' supersedes {t}, which does not exist")
                continue
            sec = section(f.read_text(), anchor)
            if sec is None:
                errs.append(f"decisions: '{m.group(1)}' supersedes {t}; {path} has no heading '{anchor}'")
            elif banner(m.group(1)) not in sec:
                errs.append(f"decisions: '{m.group(1)}' supersedes {t}, which has no banner pointing back under that heading")
    return errs


def section(text, anchor):
    """The text under a heading (up to the next heading of the same or a higher level), or under the
    file's title when anchor is empty; None if there is no such heading."""
    lines = text.split("\n")
    pat = (r"#+\s+" + re.escape(anchor.strip()) + r"\s*") if anchor else r"#\s+.*"
    at = next((i for i, l in enumerate(lines) if re.fullmatch(pat, l)), None)
    if at is None:
        return None
    level = len(lines[at]) - len(lines[at].lstrip("#"))
    end = next((j for j in range(at + 1, len(lines))
                if re.match(r"#+\s", lines[j]) and len(lines[j]) - len(lines[j].lstrip("#")) <= level), len(lines))
    return "\n".join(lines[at + 1:end])


HEADING_FORMAT = re.compile(r"\d{4}-\d{2}-\d{2}\. \S.*")


def new_heading_findings(root=ROOT):
    """--commit: a decisions.md heading added since BASE has procedure/decide.py's format."""
    old = headings(git("show", f"{BASE}:docs/decisions.md", root=root))
    if not old or not (root / "docs" / "decisions.md").is_file():
        return []
    new = headings((root / "docs" / "decisions.md").read_text()) - old
    return [f"decisions: '{h}' was added since {BASE} but not in decide.py's format 'YYYY-MM-DD. Title' "
            f"(entries are written by python3 procedure/decide.py add)" for h in sorted(new) if not HEADING_FORMAT.fullmatch(h)]


def frozen_ask_findings(root=ROOT):
    """A8: a sent ask changes only in its banner or by appended addenda (check_ask.frozen_errors)."""
    if not (root / "procedure" / "check_ask.py").is_file():
        return []
    sys.path.insert(0, str(root / "procedure"))
    try:
        import check_ask
    finally:
        sys.path.pop(0)
    return [f"ask {p.name}: {e}" for p in check_ask.asks_to_check() for e in check_ask.frozen_errors(p)]


# ---------------------------------------------------------------- coverage (every file is claimed)

COVERAGE = "procedure/coverage.json"


def coverage_findings(root=ROOT):
    """Files under the coverage roots that nothing claims: no stage's output, no kernel class,
    and no glob of procedure/coverage.json ('documents', 'code', 'chosen', 'frozen'). Returns
    {root: [files]}."""
    p = root / COVERAGE
    if not p.exists():
        return {}
    cov = json.loads(p.read_text())
    claimed = set()
    for s in subjects(root):
        base, spec = pipeline(s, root)
        claimed |= {rel(base / f, root) for f in ("pipeline.json", "ledger.json")}
        for st in spec["stages"]:
            claimed |= set(expand(base, st.get("outputs", []), root))   # a stage's inputs say who reads, not who writes
    for fs in kernel_files(kernel(root), root).values():
        claimed |= set(fs)
    for kind in ("documents", "code", "chosen", "frozen"):
        claimed |= set(expand(root, [("!/" + g[1:]) if g.startswith("!") else "/" + g for g in cov.get(kind, [])], root))
    tracked = set(filter(None, (git("ls-files", "-z", root=root) or "").split("\0")))
    out = {}
    for r in cov["roots"]:
        left = sorted(f for f in tracked if f.startswith(r) and f not in claimed)
        if left:
            out[r] = left
    return out


# ---------------------------------------------------------------- the generated status file (docs/status.md, note 87 R6)

STATUS = "docs/status.md"

BLOCK = re.compile(r"<!-- status:begin.*?<!-- status:end -->", re.S)
MARK = {"current": "✓", "stale": "✱", "not run": "○", "no tool": "·"}


def status_block(root=ROOT):
    """The block between the markers in docs/status.md: each pipeline's stages and reviews, and each tool's
    review state. Generated by pipeline.py; verify compares it."""
    out = ["<!-- status:begin: generated by `python3 procedure/pipeline.py status --write`; do not edit -->",
           "", "Pipelines (✓ current, ✱ stale, ○ not run, · no tool):", ""]
    for s in subjects(root):
        _, spec = pipeline(s, root)
        led = ledger(s, root)
        st = ", ".join(f"{MARK[stage_state(s, x, led, root)[0]]} {x['id']}" for x in spec["stages"])
        rv = "; ".join(f"{r['id']}: {review_state(s, r, led, root)}" for r in spec.get("reviews", []))
        out.append(f"- **{s}:** {st}." + (f" Reviews: {rv}." if rv else ""))
    out += ["", "Tools (procedure/owners.json):", ""]
    for t in owners(root):
        out.append(f"- `{t['id']}`: {t['status']}; builder {'assigned' if t.get('builder') else 'none'}, "
                   f"reviewer {'assigned' if t.get('reviewer') else 'none'}; {tool_review_state(t, root)}.")
    out += ["", "<!-- status:end -->"]
    return "\n".join(out)


def status_text(root=ROOT):
    return ("# Status of every pipeline and tool\n\nGenerated; CLAUDE.md 'Status of the work' links here and "
            "`python3 procedure/pipeline.py status` prints the same.\n\n" + status_block(root) + "\n")


def block_findings(root=ROOT):
    p = root / STATUS
    if not p.is_file():
        return [f"{STATUS} is missing (python3 procedure/pipeline.py status --write)"] if (root / "CLAUDE.md").is_file() else []
    m = BLOCK.search(p.read_text())
    return [] if m and m.group(0) == status_block(root) else \
        [f"{STATUS} is out of date: python3 procedure/pipeline.py status --write"]


# ---------------------------------------------------------------- reproduction in a clean export

def export_head(dest, root=ROOT):
    """The working tree as it stands, without untracked files, copied to dest (tracked files only).
    Installed packages (node_modules beside a tracked package.json) are linked, not copied: they are
    the toolchain, like python3, not a stage's input."""
    files = (git("ls-files", "-z", root=root) or "").split("\0")
    for f in filter(None, files):
        src = root / f
        if src.is_file():
            (dest / f).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest / f)
        if f.endswith("package.json") and (src.parent / "node_modules").is_dir() and not (dest / f).parent.joinpath("node_modules").exists():
            (dest / f).parent.joinpath("node_modules").symlink_to(src.parent / "node_modules")


def stdout_target(base, stage, root=ROOT):
    """The declared output a single-command stage's stdout is written to, or None. Refuses a target
    that is not one of the stage's outputs, or a stage with more than one command."""
    t = stage.get("stdout")
    if t is None:
        return None
    if len(stage.get("run", [])) != 1:
        raise ValueError(f"{stage['id']}: 'stdout' is allowed only on a stage with one command")
    path = (root / t.lstrip("/")) if t.startswith("/") else (base / t)
    r = rel(path.parent, root) + "/" + path.name
    if not owns(base, stage, r, root):
        raise ValueError(f"{stage['id']}: 'stdout' target {t} is not one of the stage's outputs")
    return path


def run_stage(subject, stage, root):
    """Run a stage's commands in its pipeline's folder under root; the one way a command is executed
    (pipeline.py run and the clean rebuild both call it). Raises RuntimeError on a failing command."""
    base = base_dir(subject, root)
    out = stdout_target(base, stage, root)
    for cmd in stage["run"]:
        r = subprocess.run(cmd, cwd=base, capture_output=True, text=True, env=dict(os.environ, PIPELINE_STAGE=stage["id"]))
        if r.returncode != 0:
            raise RuntimeError(f"{subject}/{stage['id']}: {' '.join(cmd)} exited {r.returncode}:\n{(r.stdout + r.stderr)[-2000:]}")
        if out is not None:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(r.stdout)
        elif r.stdout:
            sys.stdout.write(r.stdout)


def reproduce(subject, upto, root=ROOT):
    """Run the stages up to and including `upto` in a clean copy; return {stage: (differing files)}."""
    _, spec = pipeline(subject, root)
    out = {}
    with tempfile.TemporaryDirectory() as tmp:
        t = pathlib.Path(tmp)
        export_head(t, root)
        base_t, base = base_dir(subject, t), base_dir(subject, root)
        for st in spec["stages"]:
            if not st.get("run"):
                continue
            if missing_tools(st):
                out[st["id"]] = None   # cannot be rebuilt here; later stages may read its outputs
                break
            run_stage(subject, st, t)
            if st.get("reproducible", True):
                a = hashes(expand(base_t, st["outputs"], t), t)
                b = hashes(expand(base, st["outputs"], root), root)
                # a unit's trace (procedure/resume.py trace_path: <base>/traces/...) is provenance, like the
                # ledger: the rebuild recomputes every unit outside the pipeline and writes none, so the
                # traces are not compared; the records they name are (pipeline review 29 F4)
                tr = rel(base, root) + "/traces/"
                out[st["id"]] = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k) and not k.startswith(tr))
            if st["id"] == upto:
                break
    return out


# ---------------------------------------------------------------- main

def main(argv):
    commit, full = "--commit" in argv, "--full" in argv
    errs, warns = [], []
    install_hooks()
    errs += check_kernel(commit) + check_owners() + theory_findings() + decision_findings() + frozen_ask_findings()
    if commit:
        errs += new_heading_findings()
    warns += block_findings()
    for r, left in coverage_findings().items():
        warns.append(f"coverage: {len(left)} file(s) under {r} claimed by no stage, kernel class or procedure/coverage.json, "
                     f"e.g. {left[:3]}")
    for t in owners():
        if t["status"] == "built" and tool_review_state(t) != "reviewed; covers the current files":
            warns.append(f"tool {t['id']}: built, {tool_review_state(t)} (python3 procedure/pipeline.py review-tool)")
    # the files this change touches: a gate is judged by the commit that changes its inputs (note 115 R4)
    touched = set(filter(None, (git("diff", "--name-only", "--no-renames", "-z", BASE) or "").split("\0"))) \
        if commit else set()
    for s in subjects():
        _, spec = pipeline(s)
        led = ledger(s)
        for st in spec["stages"]:
            state, files = stage_state(s, st, led)
            where = f"{s}/{st['id']}"
            if state == "stale" and commit and st.get("gate") and set(files) & touched:
                errs.append(f"{where}: a gate whose inputs this change touches and that has not passed on them "
                            f"({len(files)}, e.g. {files[:3]}); run it before committing: "
                            f"python3 procedure/pipeline.py run {s} {st['id']}")
            elif state == "stale":
                warns.append(f"{where}: stale ({len(files)} input(s) changed, e.g. {files[:3]}); python3 procedure/pipeline.py run {s} {st['id']}")
            elif state == "not run":
                warns.append(f"{where}: never run through the pipeline; its outputs have no provenance")
        for rv in spec.get("reviews", []):
            r = review_state(s, rv, led)
            if r != "covers the current outputs":
                warns.append(f"{s}/{rv['id']}: {r}")
        if full:
            last = [st["id"] for st in spec["stages"] if st.get("run") and led["stages"].get(st["id"])]
            if last:
                for sid, diff in reproduce(s, last[-1]).items():
                    if diff is None:
                        (errs if os.environ.get("VERIFY_REQUIRE_ALL") else warns).append(f"{s}/{sid}: not rebuilt, needs {missing_tools(next(x for x in spec['stages'] if x['id'] == sid))}; "
                                     f"it and the stages after it are unchecked by --full here")
                    elif diff:
                        errs.append(f"{s}/{sid}: a clean rebuild differs from the stored outputs in {len(diff)} file(s), e.g. {diff[:3]}")
    for w in warns:
        print("warn ", w)
    for e in errs:
        print("ERROR", e)
    print(f"verify: {len(errs)} error(s), {len(warns)} warning(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
