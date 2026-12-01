"""Unit-by-unit stages that keep a unit's result exactly as long as nothing it used has changed (note 93 R1,
note 114, which replaces note 93 R2, and note 115 R3, which decides "changed" without comparing bytes).

A stage tool that works unit by unit (a family, a rank record) runs each unit through this helper:

    import resume
    for fid in families:
        out = OUT / f"{fid}.json"
        if resume.kept(out, certify, fid, limit):          # its recorded trace still holds: nothing to do
            print(f"{fid}: kept"); continue
        rec = resume.compute(out, certify, fid, limit)     # runs certify(fid, limit) in its own process

`compute` runs the unit's function in a fresh Python process under a system-call tracer (strace -f), so
every file-system call of that process and of every process it forks is seen as the kernel answered it,
from the interpreter's exec on (note 114 §3, round 10). At the Python level it records only what no system
call shows: each code object's first start (sys.monitoring), which opens are the import machinery loading
a module, what a finder answered from its cache, and each environment variable read. It writes the
function's returned record, and beside it (trace_path) a trace: the commit the run was made on
(PIPELINE_BASE), each repository module that ran with the names of the definitions that ran in it, every
other repository file read, every file outside the repository read with its size and modification time,
the listing of each directory read, the kind each stat and lstat found, each link's target, each access
answer, each variable's value, the start-up state, the Python version, the unit's function and arguments.

`kept` holds the unit while every one of those is unchanged (note 115 R2, R3). A repository file is
unchanged while git reports no change to it since the commit; one git reports changed is still unchanged
when what affects results is: for a module that ran, its skeleton and each definition that ran, by syntax
tree, as that commit holds them and as they are now; for a .json file, its parsed value; for this helper,
its syntax tree. A repository file that was not committed when the unit read it is judged by its stat, so
it holds only in the same checkout. A file outside the repository is unchanged while its size and
modification time are. Nothing is hashed and no bytes are compared. Note 114 Theorem 1: a deterministic
computation whose recorded trace still holds would execute exactly as recorded, so its record would be the
same; a change that touches nothing the unit used (a comment, a docstring, a print in the tool's main
loop, another family's generator) recomputes nothing.

A unit is written without a trace, so the next run recomputes it, when it runs outside the pipeline (no
PIPELINE_BASE), when no tracer is installed, when a declared input's stat moved since the run started
(note 93 R1), when a file it used was changed after the unit's process was created, when it started a
process by exec, changed directory, used a socket, read the whole environment or a variable whose name
marks a secret, when it made a system call the reader does not model, or when its record is a refusal
(`unstamped_if`). Residuals (note 114 §5): nondeterminism (the clock, unseeded randomness, hash-seed
order), getenv from C, file metadata other than kind used as data, kernel tunables during a run, code that
reads its own docstrings or line numbers by a route the token scan does not see, and (note 115) a reader
of a .json file that is affected by its layout rather than its value.
"""
import ast, json, os, pathlib, re, shutil, subprocess, sys, sysconfig, tempfile, threading, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
RULE = "note 115"
HELPER = "procedure/resume.py"


def _V():
    """procedure/verify.py: the one implementation of git's answers and of what affects results (note 115
    R2). Imported only by the process that runs and keeps units, never inside a unit's process."""
    here = str(pathlib.Path(__file__).resolve().parent)
    if here not in sys.path:
        sys.path.insert(0, here)
    import verify
    return verify


# ---------------------------------------------------------------- shared with the pipeline (note 93 R1)

def stat(path):
    return _V().stat(path)


def inputs_unchanged():
    """True when every declared input still has the stat it had when the run started (or outside a run)."""
    f = os.environ.get("PIPELINE_INPUTS_STATS")
    if not f:
        return True
    try:
        start = json.loads(pathlib.Path(f).read_text())
    except (OSError, ValueError):
        return False
    return all(stat(p) == v for p, v in start.items())


def base():
    """The commit the pipeline run was made on, or None outside a pipeline run (then nothing is kept or
    traced; note 115 R1)."""
    return os.environ.get("PIPELINE_BASE") or None


# ---------------------------------------------------------------- what a unit used

def rel(p):
    p = os.path.abspath(p)
    r = str(ROOT)
    return p[len(r) + 1:] if p.startswith(r + os.sep) else p


def absolute(p):
    return p if os.path.isabs(p) else str(ROOT / p)


_STD = tuple(sorted({os.path.realpath(sysconfig.get_paths()[k]) + os.sep for k in ("stdlib", "platstdlib")}))


def stdlib(p):
    """A path of the interpreter's own library. Used only to find which standard-library readers of
    docstrings and positions ran; its files are read like any other (note 114 round 5)."""
    return os.path.realpath(p).startswith(_STD) and "site-packages" not in p and "dist-packages" not in p


DOC_TOKENS = ("__doc__", "getdoc", "pydoc", "help(")
POS_TOKENS = ("lineno", "co_positions", "co_lines", "__code__", "co_code", "co_consts", "_getframe", "currentframe",
              "__traceback__", "tb_frame", "f_back", "exc_info", "traceback", "getsourcelines", "findsource", "dis.",
              "inspect.stack", "inspect.trace", "getframeinfo", "getouterframes", "getinnerframes")
DOC_STDLIB = (("functools.py", {"update_wrapper"}), ("inspect.py", {"getdoc", "_finddoc", "cleandoc"}),
              ("dataclasses.py", {"_process_class"}), ("pydoc.py", {"getdoc", "_getdoc", "render_doc", "help"}))
POS_STDLIB = ("traceback.py", "linecache.py", "warnings.py", "logging", "pdb.py", "bdb.py", "dis.py", "cProfile.py",
              "profile.py", "trace.py")


def _strip_docs(tree):
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            b = node.body
            if b and isinstance(b[0], ast.Expr) and isinstance(b[0].value, ast.Constant) \
                    and isinstance(b[0].value.value, str):
                node.body = b[1:] or [ast.Pass()]


CODE_TOKENS = ("__code__", "co_", "gi_code", "cr_code", "ag_code", "__wrapped__", "dis.", "getsource")


def _kind(fn):
    """What calling fn does before its body starts: a generator, coroutine or async generator returns an
    object at once. Read from the def's own body, not from functions nested in it."""
    found = set()

    def visit(n):
        for c in ast.iter_child_nodes(n):
            if isinstance(c, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
                continue
            if isinstance(c, (ast.Yield, ast.YieldFrom)):
                found.add("yield")
            visit(c)

    visit(fn)
    if isinstance(fn, ast.AsyncFunctionDef):
        return "async generator" if found else "coroutine"
    return "generator" if found else "function"


def code_units(source, docs, pos, full=False):
    """The module's syntax tree with every function body at module or class level replaced by `pass` (what runs
    at import), and each such function's own tree by dotted name, with its span of lines. A function nested
    in a function is part of the enclosing one."""
    tree = ast.parse(source)
    if not docs:
        _strip_docs(tree)
    defs, spans, seen = {}, [], {}

    def dump(n):
        return ast.dump(n, include_attributes=pos)

    found = []

    def walk(node, prefix):
        # every def not inside another function: at module or class level, also under if, try, with or a
        # loop (pipeline review 28 F2); a def inside a function is part of that function
        for n in ast.iter_child_nodes(node):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                name = prefix + n.name
                seen[name] = seen.get(name, 0) + 1
                if seen[name] > 1:
                    name = f"{name}#{seen[name]}"
                defs[name] = dump(n)
                first = min([n.lineno] + [d.lineno for d in n.decorator_list])
                spans.append((first, n.end_lineno, name))
                found.append(n)
            elif isinstance(n, ast.ClassDef):
                walk(n, prefix + n.name + ".")
            elif isinstance(n, ast.stmt) or isinstance(n, (ast.excepthandler, ast.match_case)):
                walk(n, prefix)

    walk(tree, "")
    # the skeleton: exactly the bodies traced on their own are removed, keeping what the function shows
    # without starting: its kind and, when docstrings are read, its docstring (note 114 review 1 B1).
    # When a module that ran reads code objects (full), no body is removed.
    for n in ([] if full else found):
        doc = n.body[:1] if docs and n.body and isinstance(n.body[0], ast.Expr) \
            and isinstance(n.body[0].value, ast.Constant) and isinstance(n.body[0].value.value, str) else []
        n.body = doc + [ast.Expr(ast.Constant("kind: " + _kind(n)))]
    # a unit's modules are never __main__ (it imports even the tool by name), so a script block's body
    # never runs in it, unless the module rebinds __name__
    src = source.decode(errors="replace") if isinstance(source, bytes) else source
    if not re.search(r"__name__\s*(=(?!=)|:=)|globals\(\)|setattr\(", src):
        for n in tree.body:
            if isinstance(n, ast.If) and isinstance(n.test, ast.Compare) and isinstance(n.test.left, ast.Name) \
                    and n.test.left.id == "__name__" and len(n.test.ops) == 1 and isinstance(n.test.ops[0], ast.Eq) \
                    and isinstance(n.test.comparators[0], ast.Constant) and n.test.comparators[0].value == "__main__":
                n.body = [ast.Pass()]
    return dump(tree), defs, spans


_PARSED = {}


def parsed(path, docs, pos, full=False):
    """code_units of a file as it is now, cached by its stat."""
    st = stat(path)
    k = (path, docs, pos, full, tuple(st or ()))
    if k in _PARSED:
        return _PARSED[k]
    try:
        src = pathlib.Path(path).read_bytes()
    except OSError:
        got = None
    else:
        try:
            got = code_units(src, docs, pos, full)
        except SyntaxError:
            got = ("syntax-error", {}, [])
    if st is not None and time.time_ns() - max(st[0], st[1]) > SETTLED_NS:   # a write in the same tick is not cached
        _PARSED[k] = got
    return got


SETTLED_NS = 2_000_000_000    # a file whose change time is older than this is cached by its stat


_OWNERS = {}


def _owner(r):
    """The installed distribution that owns the real path r, by the installer's own record: the
    *.dist-info folders of the site folder r is in, named '<name>-<version>.dist-info', and the first
    component of each path their RECORD lists. None for a file in no site folder or owned by none."""
    parts = r.split(os.sep)
    i = next((k for k in range(len(parts) - 1, -1, -1) if parts[k] in ("site-packages", "dist-packages")), None)
    if i is None or i + 1 >= len(parts):
        return None
    site = os.sep.join(parts[:i + 1])
    if site not in _OWNERS:
        top = {}
        try:
            infos = [e for e in os.listdir(site) if e.endswith(".dist-info")]
        except OSError:
            infos = []
        for e in infos:
            name, _, version = e[:-len(".dist-info")].partition("-")
            try:
                with open(os.path.join(site, e, "RECORD"), encoding="utf-8") as f:
                    for line in f:
                        first = line.split(",", 1)[0].split("/", 1)[0]
                        if first and not first.startswith(".."):
                            top.setdefault(first, (name, version))
            except OSError:
                continue
        _OWNERS[site] = top
    return _OWNERS[site].get(parts[i + 1])


def outside(p):
    """What a file outside the repository is held by, or None if it is missing (note 115 R2; theory review
    2 of note 115, F1). Installed files carry clamped times (a wheel's 1980, a build's fixed date), so no
    stat survives an upgrade that keeps a file's size. Instead:
      - a file an installed distribution owns: that distribution's name and version, which the installer
        changes on any upgrade or reinstall of another version;
      - a file of the interpreter's own installation (the standard library, the executable, libpython):
        the interpreter's build (sys.version), which a rebuilt or upgraded Python changes;
      - any other file: its full stat (size, mtime, ctime, inode), which holds only in this container;
        a fresh container recomputes, which costs time, never a wrong result.
    An edit in place of an installed file that keeps its version is H5 (note 115 §5)."""
    try:
        s = os.stat(p)
    except OSError:
        return None
    r = os.path.realpath(p)
    own = _owner(r)
    if own is not None:
        return ["dist", own[0], own[1]]
    lib = {os.path.realpath(sysconfig.get_paths()[k]) for k in ("stdlib", "platstdlib")}
    if (r in {os.path.realpath(x) for x in interpreter()} or any(r.startswith(d + os.sep) for d in lib)) \
            and "-packages" + os.sep not in r:
        return ["python", sys.version]
    return ["stat", s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_ino]


def own_kind(e):
    """A directory entry's own kind, as the listing gave it (no stat of a link's target)."""
    return "link" if e.is_symlink() else "dir" if e.is_dir(follow_symlinks=False) else \
        "file" if e.is_file(follow_symlinks=False) else "other"


def entry(e):
    """A listed entry as the listing itself gives it (getdents' name and type): its name and its own kind.
    Both are fixed by the folder: any change to them moves the folder's ctime, which brackets the run."""
    return (e.name, own_kind(e))


def tunable(p):
    """The value a kernel tunable under /proc/sys or /sys answers, as text, or None; it has no size or
    time of its own, so its answer is what the unit read (note 114 H4)."""
    try:
        return pathlib.Path(p).read_text(errors="surrogateescape")
    except OSError:
        return None


def listing(p):
    """A directory's listing as the listing gives it: each entry's name and own kind, sorted."""
    try:
        return sorted([*entry(e)] for e in os.scandir(p))
    except OSError:
        return None


def kind(p):
    try:
        s = os.stat(p)
    except OSError:
        return "missing"
    import stat as S
    return "dir" if S.S_ISDIR(s.st_mode) else "file" if S.S_ISREG(s.st_mode) else "other"


def lkind(p):
    """The kind of p itself, a symbolic link not followed (what os.lstat sees)."""
    try:
        s = os.lstat(p)
    except OSError:
        return "missing"
    import stat as S
    return "link" if S.S_ISLNK(s.st_mode) else "dir" if S.S_ISDIR(s.st_mode) else \
        "file" if S.S_ISREG(s.st_mode) else "other"


def link_target(p):
    """What os.readlink returns for p, or None when it raises."""
    try:
        return os.fsdecode(os.readlink(p))
    except OSError:
        return None


STARTUP_SKIP = ("PYTHONPYCACHEPREFIX",)   # set fresh for every unit by compute; it changes no result


def startup():
    """The environment the interpreter reads before any step runs (note 114 review 4 F1): every PYTHON*
    variable (-O, UTF-8 mode, hash seed, warnings, ...), LANG, LANGUAGE and LC_* (the default text
    encoding), with the interpreter itself. A variable added, removed or changed differs here."""
    keys = sorted(k for k in os.environ if (k.startswith(("PYTHON", "LC_")) or k in ("LANG", "LANGUAGE"))
                  and k not in STARTUP_SKIP)
    return {"executable": sys.executable, "binary": {p: outside(p) for p in interpreter()},
            "env": {k: os.environ[k] for k in keys}}


def interpreter():
    """The files that hold the interpreter's own code: the executable and the shared libpython it may load
    (its frozen and built-in modules live there). The system libraries they link are H4."""
    out = [os.path.realpath(sys.executable)]
    lib = sysconfig.get_config_var("LDLIBRARY")
    if sysconfig.get_config_var("Py_ENABLE_SHARED") and lib:
        p = os.path.join(sysconfig.get_config_var("LIBDIR") or "", lib)
        if os.path.isfile(p):
            out.append(os.path.realpath(p))
    return sorted(set(out))


# a variable whose name marks a secret: its value is never written into a trace, so a unit that reads one
# is not kept (note 115 R3)
SECRET = re.compile(r"TOKEN|SECRET|PASSW|KEY|CREDENTIAL|AUTH|COOKIE|SESSION", re.I)


# ---------------------------------------------------------------- the parent side

_LOADED = pathlib.Path(__file__).read_bytes()     # the helper as this process loaded it (note 114 review 17 B1)


class UnitFailed(Exception):
    """The unit's function raised: kind is the exception's class name, message its text."""
    def __init__(self, kind, message, tb=""):
        super().__init__(f"{kind}: {message}\n{tb}")
        self.kind, self.message, self.traceback = kind, message, tb


def _spec(fn, args):
    mod = fn.__code__.co_filename
    # the working directory names what a relative path reads (note 114 review 2 B4)
    return {"module": rel(mod), "fn": fn.__qualname__, "args": json.loads(json.dumps(list(args), default=str)),
            "cwd": rel(os.getcwd())}


def trace_path(out):
    """Where a unit's trace is kept: beside its record, never in it, so a recomputed unit whose record is
    unchanged leaves the record's bytes, and every reader downstream, as they were (note 114 review 1 B2).
    <dir>/<name> has its trace at <dir>/../traces/<dir name>/<name>."""
    out = pathlib.Path(out)
    return out.parent.parent / "traces" / out.parent.name / out.name


def kept(out, fn, *args):
    """True when out is there and its trace still holds (note 115 R3). Outside the pipeline, never. A kept
    trace that holds a file by its stat (not committed when read) is anchored at this run's commit once
    every repository file it names is as that commit holds it, so it then holds in any clone of it."""
    if base() is None or not pathlib.Path(out).is_file():
        return False
    tp = trace_path(out)
    try:
        tr = json.loads(tp.read_text())
    except (OSError, ValueError):
        return False
    if not (isinstance(tr, dict) and holds(tr, _spec(fn, args))):
        return False
    code, repo = tr.get("code", {}), tr.get("repo", {})
    loose = any(v.get("stat") is not None for v in code.values()) or any(v is not None for v in repo.values())
    if loose and tr["base"] != base() and not _V().differs(base(), {*code, *repo}, ROOT):
        _write(tp, {**tr, "base": base(), "code": {p: {"defs": v["defs"]} for p, v in code.items()},
                    "repo": {p: None for p in repo}})
    return True


def access(p, mode):
    """os.access as the unit asked it: mode with a trailing "e" for the effective ids (AT_EACCESS)."""
    try:
        return os.access(p, int(mode.rstrip("e")), effective_ids=mode.endswith("e"))
    except (OSError, NotImplementedError):
        return False


def writable(p, how):
    """Whether a write the unit made would succeed again as it did (note 114 round 11): "new", a name made
    (mkdir, link, symlink, an exclusive create), needs the name free and its folder writable; "create", an
    open for writing that creates, needs a writable file there or the name free in a writable folder;
    "open", one that does not create, needs a writable file. Only a regular file is written to."""
    up = os.path.dirname(p) or "."
    free = lkind(p) == "missing" and kind(up) == "dir" and access(up, "3e")
    there = kind(p) == "file" and access(p, "2e")
    return {"new": free, "create": there or free, "open": there}[how]


def same_code(b, p, defs, docs, pos, full):
    """Whether module p, which git reports changed since commit b, runs the same: its skeleton and each
    definition in defs are the same syntax tree in b and now (note 115 R2; note 114 §3)."""
    old = _V().blob(b, p, ROOT)
    if old is None:
        return False
    try:
        was = code_units(old, docs, pos, full)
    except SyntaxError:
        return False
    now = parsed(absolute(p), docs, pos, full)
    if now is None or now[0] == "syntax-error" or now[0] != was[0]:
        return False
    return all(d in was[1] and now[1].get(d) == was[1][d] for d in defs)


def holds(tr, unit):
    """Every item of the trace is unchanged (note 115 R3): git's answer for the repository's files, then
    their form where git reports a change; the stat of files that were not committed; the size and time of
    files outside the repository; every other answer asked again."""
    V = _V()
    if tr.get("rule") != RULE or tr.get("unit") != unit or tr.get("python") != sys.version \
            or tr.get("startup") != startup():
        return False
    b = tr.get("base")
    if not V.has_commit(b, ROOT):
        return False
    docs, pos, full = tr.get("docs", True), tr.get("pos", True), tr.get("full", True)
    code, repo = tr.get("code", {}), tr.get("repo", {})
    at_b = {p for p, v in code.items() if v.get("stat") is None} | {p for p, v in repo.items() if v is None}
    for p in V.differs(b, at_b, ROOT):
        if p in code and code[p].get("stat") is None and not same_code(b, p, code[p]["defs"], docs, pos, full):
            return False
        if p in repo and repo[p] is None and not ((p.endswith(".json") or p == HELPER) and V.same_form(b, p, ROOT)):
            return False
    if any(v.get("stat") is not None and V.stat(absolute(p)) != v["stat"] for p, v in code.items()):
        return False
    if any(v is not None and V.stat(absolute(p)) != v for p, v in repo.items()):
        return False
    checks = (("outside", outside), ("kernel", tunable), ("dirs", listing), ("stats", kind), ("lstats", lkind), ("links", link_target))
    for field, f in checks:
        if any(f(absolute(p)) != v for p, v in tr.get(field, {}).items()):
            return False
    if any(access(absolute(p), m) != v for p, ms in tr.get("access", {}).items() for m, v in ms.items()):
        return False
    if not all(writable(absolute(p), how) for p, how in tr.get("writes", {}).items()):
        return False
    return all(os.environ.get(k) == v for k, v in tr.get("env", {}).items())


TRACER = ["strace", "-ff", "-qq", "--seccomp-bpf", "-y", "-xx", "-s", "4096",
          "-e", "trace=%file,%desc,%network,%ipc,fchdir,io_uring_setup,pidfd_open,pidfd_getfd,"
                "process_vm_readv,process_vm_writev,ptrace,open_by_handle_at"]


def _run(cmd, env):
    """Run the unit's process with /dev/null as its input and two pipes of this process's own as its output
    and error, copied here as they come (note 114 round 13): it inherits no descriptor it can read, so
    what it reads is what it opened. Returns the result and the names of the two pipes."""
    import threading
    pipes = [os.pipe(), os.pipe()]
    outs = frozenset(f"pipe:[{os.fstat(w).st_ino}]" for _, w in pipes)
    proc = subprocess.Popen(cmd, env=env, stdin=subprocess.DEVNULL, stdout=pipes[0][1], stderr=pipes[1][1])
    for _, w in pipes:
        os.close(w)

    def copy(fd, to):
        with os.fdopen(fd, "rb", buffering=0) as f:
            for chunk in iter(lambda: f.read(65536), b""):
                to.buffer.write(chunk) if hasattr(to, "buffer") else to.write(chunk.decode(errors="replace"))
                to.flush()
    threads = [threading.Thread(target=copy, args=(rd, to)) for (rd, _), to in zip(pipes, (sys.stdout, sys.stderr))]
    for t in threads:
        t.start()
    proc.wait()
    for t in threads:
        t.join()
    return proc, outs


def compute(out, fn, *args, unstamped_if=None):
    """Run fn(*args) in its own process under a system-call tracer and write its record to out, traced when
    it may be kept (note 114 R2); the record is returned. A raise in fn is raised here as UnitFailed."""
    out = pathlib.Path(out).resolve()
    unit = _spec(fn, args)
    tp = trace_path(out)
    if tp.exists():
        tp.unlink()                      # first: a record written without a trace is never kept
    started = time.time_ns() - 50_000_000     # before the process exists; a margin for the coarser fs clock
    start = startup()
    with tempfile.TemporaryDirectory(prefix="unit-") as work:
        spec_file, res, log = (os.path.join(work, n) for n in ("spec.json", "result.json", "events.log"))
        cache, calls = os.path.join(work, "pycache"), os.path.join(work, "calls")
        os.mkdir(calls)
        pathlib.Path(spec_file).write_text(json.dumps({**unit, "result": res, "log": log}))
        # compiled from the source it traces: a stale .pyc (same mtime second and size) is never read.
        # -S: site's start-up runs inside the unit, under the watch (note 114 review 5 B1, review 6 G1)
        cmd = [sys.executable, "-S", __file__, "--unit", spec_file]
        env = dict(os.environ, PYTHONPYCACHEPREFIX=cache)
        tracer = shutil.which("strace")
        full = [tracer, *TRACER[1:], "-o", os.path.join(calls, "c"), *cmd] if tracer else cmd
        r, outs = _run(full, env)
        try:
            result = json.loads(pathlib.Path(res).read_text())
        except (OSError, ValueError):
            raise SystemExit(f"{rel(fn.__code__.co_filename)} {fn.__qualname__}{tuple(args)}: the unit's process "
                             f"exited {r.returncode} without a result")
        if "error" in result:
            raise UnitFailed(result["error"], result["message"], result.get("traceback", ""))
        text = result["record"]
        rec = json.loads(text)
        why = None
        b = base()
        if b is None:
            why = "outside the pipeline"
        elif not tracer:
            why = "no system-call tracer (strace) is installed"
        elif unstamped_if and rec.get(unstamped_if):
            why = f"its record is a refusal ({unstamped_if})"
        elif not inputs_unchanged():
            why = "a declared input changed during the run"
        elif _V().form(HELPER, _LOADED) != _V().form(HELPER, pathlib.Path(__file__).read_bytes()):
            why = f"{HELPER} changed after this run loaded it"
        tr = None
        if why is None:
            events = [json.loads(x) for x in pathlib.Path(log).read_text().splitlines() if x]
            tr, why = trace(events, syscalls(calls, unit["cwd"], work, outs), unit, started, start, work, b)
    # a record whose value is the stored one leaves the file as it is (note 115 R6: a write policy)
    try:
        same = json.dumps(json.loads(out.read_text())) == json.dumps(rec)
    except (OSError, ValueError):
        same = False
    if not same:
        _write_text(out, text)
    if tr:
        _write(tp, tr)
    if why and b is not None:
        print(f"{unit['fn']}{tuple(unit['args'])}: written without a trace, so the next run recomputes it: {why}",
              flush=True)
    return rec


# ---------------------------------------------------------------- what the unit's process asked the kernel

_STR = re.compile(r'"((?:\\x[0-9a-f]{2})*)"')
_FD = re.compile(r'(?:AT_FDCWD|-?\d+)<((?:\\x[0-9a-f]{2})*)>')
STAT_CALLS = {"stat", "lstat", "newfstatat", "fstatat64", "statx", "stat64", "lstat64", "oldstat", "oldlstat"}
OPEN_CALLS = {"open", "openat", "openat2", "creat"}
ACCESS_CALLS = {"access", "faccessat", "faccessat2"}
LINK_CALLS = {"readlink", "readlinkat"}
LIST_CALLS = {"getdents", "getdents64"}
AT_CALLS_2 = {"renameat", "renameat2", "linkat"}            # two descriptor-relative paths
AT_CALLS = {"renameat", "renameat2", "linkat", "unlinkat", "mkdirat", "symlinkat", "mknodat", "fchmodat",
            "fchmodat2", "fchownat", "utimensat", "futimesat", "openat", "openat2", "newfstatat", "fstatat64", "statx", "faccessat", "faccessat2", "readlinkat"}
# calls that write. Each one's answer is a read too (note 114 round 11): a call that makes a name answers
# that the name was free and its folder writable, recorded under *writes* as "new"; one that changes or
# removes a name is modelled only on a name the unit itself made in this run; a failed one makes the unit
# untraced, since its error tells of a state no item names
MAKE_CALLS = {"mkdir": (0,), "mkdirat": (0,), "link": (1,), "linkat": (1,), "symlink": (1,), "symlinkat": (1,),
              "mknod": (0,), "mknodat": (0,)}
CHANGE_CALLS = {"unlink": (0,), "unlinkat": (0,), "rmdir": (0,), "rename": (0, 1), "renameat": (0, 1),
                "renameat2": (0, 1), "link": (0,), "linkat": (0,), "chmod": (0,), "fchmodat": (0,),
                "fchmodat2": (0,), "chown": (0,), "lchown": (0,), "fchownat": (0,), "chown32": (0,),
                "lchown32": (0,), "utime": (0,), "utimes": (0,), "utimensat": (0,), "futimesat": (0,),
                "truncate": (0,), "truncate64": (0,), "setxattr": (0,), "lsetxattr": (0,), "removexattr": (0,),
                "lremovexattr": (0,)}
WRITE_FLAGS = ("O_WRONLY", "O_RDWR", "O_CREAT", "O_TRUNC")
# the unit process's own run-time state the runtime reads (its memory map, its status line): not a read of
# anything outside the process (H1). Every other path under /proc makes the unit untraced
OWN_PROC = re.compile(r"/proc/(\d+)/(?:task/\d+/)?(maps|stat)$")
ACCESS_MODES = {"F_OK": 0, "R_OK": 4, "W_OK": 2, "X_OK": 1}


# calls on a descriptor (note 114 round 13, review 24 P1). A descriptor's answer is allowed only where the
# trace holds it or the unit's own processes made it: by the kernel's name for the descriptor (-y), its
# class is "file" (a file the unit opened, traced or its own, and bracketed; a constant device; the
# process's own /proc state), "own" (the helper's scratch), "pipe" or "epoll" or "eventfd" (made by the
# unit's own processes), or "out" (the output pipes compute gives the unit, which it can only write). Each
# call is allowed on the classes named here, and any other call on a descriptor, or one on any other
# descriptor (one inherited, a socket, a lock, a file system's counts, an ioctl that is not TCGETS), makes
# the unit untraced. TCGETS asks whether the descriptor is a terminal, and none of these classes is one.
READ_LIKE = {"file", "own", "pipe", "eventfd"}
ANY_MADE = {"file", "own", "pipe", "out", "epoll", "eventfd"}
DESC_CALLS = {
    "read": READ_LIKE, "readv": READ_LIKE,
    "pread64": {"file", "own"}, "preadv": {"file", "own"}, "preadv2": {"file", "own"},
    "write": {"file", "own", "pipe", "out", "eventfd"}, "writev": {"file", "own", "pipe", "out", "eventfd"},
    "pwrite64": {"file", "own"}, "pwritev": {"file", "own"}, "pwritev2": {"file", "own"},
    "lseek": {"file", "own", "pipe", "out"}, "fstat": ANY_MADE, "mmap": {"file", "own"},
    "dup": ANY_MADE, "dup2": ANY_MADE, "dup3": ANY_MADE,
    "fsync": {"file", "own"}, "fdatasync": {"file", "own"}, "ftruncate": {"file", "own"},
    "fadvise64": {"file", "own"},
    "poll": READ_LIKE | {"out"}, "ppoll": READ_LIKE | {"out"},
    "epoll_ctl": ANY_MADE, "epoll_wait": {"epoll"}, "epoll_pwait": {"epoll"}, "epoll_pwait2": {"epoll"},
    "sendfile": {"file", "own", "pipe", "out"}, "copy_file_range": {"file", "own"},
    "splice": {"file", "own", "pipe", "out"},
    "fcntl": ANY_MADE, "ioctl": ANY_MADE,
}
FCNTL_OK = {"F_GETFD", "F_SETFD", "F_GETFL", "F_SETFL", "F_DUPFD", "F_DUPFD_CLOEXEC"}
IOCTL_OK = {"TCGETS", "FIOCLEX", "FIONCLEX"}
MAKES_DESC = {"pipe", "pipe2", "epoll_create", "epoll_create1", "eventfd", "eventfd2"}


def _unhex(s):
    return os.fsdecode(bytes.fromhex(s.replace("\\x", "")))


def _mode_kind(text, follow):
    m = re.search(r"(?:st_mode|stx_mode)=(S_IF\w+)", text)
    if not m:
        return None
    k = {"S_IFREG": "file", "S_IFDIR": "dir", "S_IFLNK": "link"}.get(m.group(1), "other")
    return k if follow or k != "link" else "link"


def syscalls(calls, cwd, work, outs=frozenset()):
    """What every process of the unit asked the kernel, from the tracer's per-process logs, as each call
    returned it (note 114 round 10): files opened for reading (with how many opens), the kind each stat
    and lstat found, each link's target, each access answer, each directory listed (with how many
    listings), and every call the model cannot account for, which makes the unit untraced."""
    cwd = absolute(cwd)
    work = os.path.abspath(work) + os.sep    # the helper's own scratch for this unit: request, bytecode, log
    got = {"opens": {}, "created": set(), "stats": {}, "lstats": {}, "links": {}, "access": {}, "listings": {},
           "writes": {}, "resolved": {}, "untraced": []}
    ours, uses = set(), []                   # descriptors the unit's processes made; calls on descriptors
    execs = 0
    ids = {f.rsplit(".", 1)[-1] for f in os.listdir(calls)}      # the unit's own processes and threads

    def note(field, p, v):
        if got[field].setdefault(p, v) != v:
            got["untraced"].append(f"{p} changed while the unit ran")

    for f in sorted(os.listdir(calls)):
        lines = pathlib.Path(calls, f).read_text().splitlines()
        if any(x.startswith("execve(") for x in lines):          # the unit's own process: from its exec on
            i = next(i for i, x in enumerate(lines) if x.startswith("execve(") and x.rstrip().endswith("= 0"))
            lines = lines[i:]
        fresh = {}
        for line in lines:
            m = re.match(r"(\w+)\((.*)$", line)
            if not m:
                continue                                  # signals, exits
            name, body = m.group(1), m.group(2)
            ends = list(re.finditer(r"\)\s+= ", body))      # strace pads short calls before " = "
            if not ends:
                got["untraced"].append(f"an unfinished {name} call")
                continue
            args, ret = body[:ends[-1].start()], body[ends[-1].end():]
            ok = not ret.startswith("-1")
            if name not in ("read", "readv", "pread64", "preadv", "preadv2", "write", "writev", "pwrite64",
                            "pwritev", "pwritev2") and re.search(r'"\.\.\.', args):
                got["untraced"].append(f"a {name} whose path was cut short")
                continue
            r = re.match(r"\d+<((?:\\x[0-9a-f]{2})*)>", ret)
            if ok and r and (name in OPEN_CALLS or name in MAKES_DESC or name.startswith("dup")
                             or name == "fcntl"):
                ours.add(_unhex(r.group(1)))          # a descriptor the unit's own process made
            if ok and name in ("pipe", "pipe2"):
                ours.update(_unhex(x) for x in _FD.findall(args))
            strs = [_unhex(x) for x in _STR.findall(args)]
            fds = [_unhex(x) for x in _FD.findall(args)]

            def path(i=0, fd=0):
                q = strs[i] if len(strs) > i else None
                if q is None:
                    return None
                if q == "":
                    return ""
                if os.path.isabs(q):
                    q = os.path.abspath(q)
                    return None if (q + os.sep).startswith(work) else q
                base = fds[fd] if name in AT_CALLS and len(fds) > fd else cwd
                q = os.path.abspath(os.path.join(base, q))
                return None if (q + os.sep).startswith(work) else q

            def make(p):                                  # a name the unit made: it was free before
                if p not in got["created"]:
                    got["writes"].setdefault(p, "new")
                    got["created"].add(p)

            if name in ("execve", "execveat"):
                if ok:
                    execs += 1
            elif name in OPEN_CALLS:
                p = path()
                if not p:
                    continue                              # the helper's own scratch
                flags = "O_WRONLY|O_CREAT|O_TRUNC" if name == "creat" else args
                if "O_PATH" in flags or "O_TMPFILE" in flags:
                    got["untraced"].append(f"an O_PATH or O_TMPFILE open of {p}")
                    continue
                writes = any(w in flags for w in WRITE_FLAGS)
                if writes and not ok:
                    got["untraced"].append(f"a failed open of {p} for writing")
                    continue
                t = re.match(r"(\d+)<((?:\\x[0-9a-f]{2})*)>", ret) if ok else None
                if ok and t is None:
                    got["untraced"].append(f"an open of {p} whose file was not shown")
                    continue
                if ok and "O_DIRECTORY" in flags:
                    note("stats", p, "dir")               # the open answered that p is a directory
                if ok:
                    mine = OWN_PROC.match(_unhex(t.group(2)))
                    if mine and mine.group(1) in ids and not writes:
                        continue                          # the process's own memory map or status line (H1)
                    got["resolved"].setdefault(p, set()).add(_unhex(t.group(2)))
                if writes and "O_CREAT" in flags and "O_EXCL" in flags:
                    make(p)                               # a file the unit made: it reads only its own writes
                elif writes and p not in got["created"] and p not in DEVICES:
                    got["writes"].setdefault(p, "create" if "O_CREAT" in flags else "open")
                if ok:
                    fresh[t.group(1)] = True              # its first listing starts one
                    # a descriptor answers what its file holds (its size through lseek or fstat, its bytes
                    # through read or mmap): every open of a file is a read of it, traced and bracketed,
                    # unless the file is the unit's own (an exclusive create, bracketed too). A unit's own
                    # write then moves the ctime and leaves it untraced (note 114 reviews 21 B1, 22 N1, 24 P2)
                    if "O_DIRECTORY" not in flags:
                        got["opens"][p] = got["opens"].get(p, 0) + 1
                elif not ok:
                    note("stats", p, "missing")       # a failed open: the path is not a readable file
            elif name in STAT_CALLS:
                p = path()
                if p == "":                               # a stat of an open descriptor: an fstat
                    uses.append(("fstat", fds[:1], args, ok))
                    continue
                if p is None:
                    continue
                nofollow = name in ("lstat", "lstat64", "oldlstat") or "AT_SYMLINK_NOFOLLOW" in args
                k = _mode_kind(args, not nofollow) if ok else "missing"
                if k is None:
                    got["untraced"].append(f"a {name} of {p} whose answer was not shown")
                    continue
                note("lstats" if nofollow else "stats", p, k)
            elif name in LINK_CALLS:
                p = path()
                if not p:
                    continue
                note("links", p, strs[1] if ok and len(strs) > 1 else None)
            elif name in ACCESS_CALLS:
                p = path()
                if not p:
                    continue
                tokens = [t.strip() for t in args.split(",")]     # hex strings and paths hold no comma
                flags = tokens[-1] if name == "faccessat2" else "0"
                if flags not in ("0", "AT_EACCESS"):
                    got["untraced"].append(f"a {name} with flags {flags} on {p}")
                    continue
                mode = tokens[-2] if name == "faccessat2" else tokens[-1]
                mode = str(sum(v for k, v in ACCESS_MODES.items() if k in mode)) + ("e" if flags == "AT_EACCESS" else "")
                got["access"].setdefault(p, {}).setdefault(mode, ok)
            elif name in LIST_CALLS:
                fd = re.match(r"(\d+)", args).group(1)
                d = fds[0] if fds else None
                if d is not None and (os.path.abspath(d) + os.sep).startswith(work):
                    continue
                if d is None:
                    got["untraced"].append("a listing of an unnamed descriptor")
                elif fresh.get(fd, True):             # the first call of a listing (an fd not seen opened too)
                    fresh[fd] = False
                    got["listings"][d] = got["listings"].get(d, 0) + 1
            elif name == "getcwd":
                continue                                  # the unit's working directory, part of the unit
            elif name in ("close", "close_range") or name in MAKES_DESC:
                continue                                  # no answer about anything outside the unit
            elif name in DESC_CALLS:
                uses.append((name, [_unhex(x) for x in _FD.findall(args)], args, ok))
            elif name in MAKE_CALLS or name in CHANGE_CALLS:
                at = name in AT_CALLS_2
                need = 2 if name in AT_CALLS_2 or name in ("rename", "link", "symlink", "symlinkat") else 1
                if len(strs) < need:
                    got["untraced"].append(f"a {name} of a descriptor")
                    continue
                made = [path(i, i if at else 0) for i in MAKE_CALLS.get(name, ())]
                changed = [path(i, i if at else 0) for i in CHANGE_CALLS.get(name, ())]
                if name in ("symlink", "symlinkat"):
                    made = [path(1, 0)]                   # its first string is the link's text, not a path
                if not ok:
                    got["untraced"].append(f"a failed {name} call")
                elif any(p == "" or (p is not None and p not in got["created"]) for p in changed):
                    got["untraced"].append(f"a {name} of a name the unit did not make")
                else:
                    for p in made:
                        if p == "":
                            got["untraced"].append(f"a {name} with an empty path")
                        elif p is not None:
                            make(p)
                    if name.startswith("rename"):
                        q = path(1, 1 if at else 0)
                        if q is not None:
                            got["created"].add(q)         # the unit's own file under a name it now holds
            else:
                got["untraced"].append(f"a {name} call")
    if execs > 1:
        got["untraced"].append("a process started by exec")
    files = set(got["resolved"]) | {t for ts in got["resolved"].values() for t in ts} | set(DEVICES)

    def cls(d):
        if (os.path.abspath(d) + os.sep).startswith(work) if d.startswith("/") else False:
            return "own"
        m = OWN_PROC.match(d)
        if d in DEVICES:
            return "file"                        # constant, or randomness (H1); compute's input is /dev/null
        if d in files and d in ours or (m and m.group(1) in ids and d in ours):
            return "file"
        if d.startswith("pipe:["):
            return "pipe" if d in ours else "out" if d in outs else None
        if d in ours and d in ("anon_inode:[eventpoll]", "anon_inode:[eventfd]"):
            return d[12:-1].replace("eventpoll", "epoll")
        return None
    for name, ds, args, ok in uses:
        if name == "fcntl" and args.split(",")[1].strip().split(")")[0] not in FCNTL_OK \
                or name == "ioctl" and args.split(",")[1].strip().split(")")[0] not in IOCTL_OK:
            got["untraced"].append(f"a {name} {args.split(',')[1].strip()}")
        elif name == "lseek" and ("SEEK_HOLE" in args or "SEEK_DATA" in args):
            # its answer is the file's allocation, which git's record and the file's form do not hold (note 114
            # review 25 B1, reachable on a committed file under note 115 R2): such a unit is not traced
            got["untraced"].append(f"an lseek by allocation ({'SEEK_HOLE' if 'SEEK_HOLE' in args else 'SEEK_DATA'})")
        elif not ok and name not in ("lseek", "ioctl", "fcntl") and any(cls(d) in ("file", "out") for d in ds):
            got["untraced"].append(f"a failed {name} call")    # a write's ENOSPC, a read's EIO: outside state
        elif any(cls(d) not in DESC_CALLS[name] for d in ds) or name == "fstat" and not ds:
            got["untraced"].append(f"a {name} of {[d for d in ds if cls(d) not in DESC_CALLS[name]][:1]}")
    # nothing under /proc is a file of the file system, so a read there (but the process's own state
    # above) makes the unit untraced, and so does a path that reaches it through a link (/dev/stdin,
    # /dev/fd). An opened file must be the one the tool's process finds by the same path now: the kernel's
    # name for it (-y) is the path resolved, so a magic link (/proc/self/root, /proc/self/cwd) or a
    # descriptor's name (pipe:[…]) shows here too
    def proc(q):
        return q == "/proc" or q.startswith("/proc/")
    for p, ts in got.pop("resolved").items():
        if proc(p) and not p.startswith("/proc/sys/") or ts != {os.path.realpath(p)}:
            got["untraced"].append(f"an open of {p}, which is not a file the tool can read back")
    for field in ("stats", "access", "writes"):
        for p in got[field]:
            if proc(p) or proc(os.path.realpath(p)):
                got["untraced"].append(f"a {field} of {p} under /proc")
    for field in ("lstats", "links"):
        for p in got[field]:
            if proc(os.path.realpath(os.path.dirname(p))) and not (field == "links" and own_exe(p, ids)):
                got["untraced"].append(f"a {field} of {p} under /proc")
    for d in got["listings"]:
        if proc(d) or proc(os.path.realpath(d)):
            got["untraced"].append(f"a listing of {d} under /proc")
    got["links"] = {p: v for p, v in got["links"].items() if not own_exe(p, ids)}
    return got


def own_exe(p, ids):
    """The process's own interpreter link, whose binary `startup` keeps by its size and time."""
    return p == "/proc/self/exe" or re.fullmatch(r"/proc/(\d+)/exe", p) is not None \
        and re.fullmatch(r"/proc/(\d+)/exe", p).group(1) in ids


# ---------------------------------------------------------------- the unit's process

class Watch:
    """What only the Python level shows, recorded as lines appended to one log (one write per line,
    O_APPEND) by this process and every process forked from it: each code object's first start, which
    opens are the import machinery loading a module, which listings are a finder filling its cache and
    what the finder answered from it, and each environment variable read. Everything the unit asks the
    kernel is recorded by the tracer (syscalls)."""

    def __init__(self, log):
        self.log = log
        self.fd = os.open(log, os.O_WRONLY | os.O_APPEND | os.O_CREAT | os.O_EXCL, 0o600)
        self.on, self.tls = False, threading.local()

    def put(self, *fields):
        if self.on:
            os.write(self.fd, (json.dumps(fields) + "\n").encode())

    def module_read(self, path):
        """True only when this open is the import machinery loading `path` as a module: a source loader's
        exec_module calls its get_code, which reads the module's source (or that source's bytecode, compiled
        by this unit under its fresh cache) through get_data and executes what it compiled, so the code
        that ran from it is traced by *code*. That holds whoever called exec_module (an import statement,
        or a tool loading a file by spec). Every other read, through a loader or not (pkgutil.get_data,
        get_source, linecache), is a data read (note 114 round 5)."""
        try:
            f2 = sys._getframe(2)        # 0 this, 1 audit, 2 the Python frame that called the open
        except ValueError:
            return False
        frames = []
        f = f2
        while f is not None and len(frames) < 3:
            frames.append(f)
            f = f.f_back
        if len(frames) < 3 or any(not x.f_code.co_filename.startswith("<frozen importlib") for x in frames):
            return False
        if [x.f_code.co_name for x in frames] != ["get_data", "get_code", "exec_module"]:
            return False
        loc = frames[1].f_locals
        src = loc.get("source_path")
        return isinstance(src, str) and path in (os.path.abspath(src),
                                                 os.path.abspath(loc.get("bytecode_path") or src))

    def finder_fill(self):
        """True only when this listing is a FileFinder filling its cache for the find_spec the watch wraps,
        which records, for the name it searches, the kind of every candidate path it could load (§4)."""
        f = sys._getframe(2)
        return (f.f_code.co_name == "_fill_cache" and f.f_back is not None
                and f.f_back.f_code.co_name == "find_spec" and f.f_back.f_back is not None
                and f.f_back.f_back.f_code is self.ff_code)

    def audit(self, event, args):
        if not self.on or getattr(self.tls, "busy", False):
            return
        self.tls.busy = True
        try:
            if event == "open":
                p = args[0] if args else None
                if isinstance(p, (str, bytes, os.PathLike)):
                    p = os.path.abspath(os.fsdecode(p))
                    if self.module_read(p):
                        self.put("m", p)
            elif event in ("os.listdir", "os.scandir"):
                p = args[0] if args else None
                if not isinstance(p, int) and self.finder_fill():
                    self.put("f", os.path.abspath(os.fsdecode(p) if p is not None else "."))
        finally:
            self.tls.busy = False

    def code(self, code, offset):
        if self.on:
            self.put("c", code.co_filename, code.co_firstlineno, code.co_qualname, bool(code.co_flags & 0x2))
        return sys.monitoring.DISABLE

    def start(self):
        sys.addaudithook(self.audit)
        M = sys.monitoring
        self.tool = next(i for i in range(6) if M.get_tool(i) is None)
        M.use_tool_id(self.tool, "resume")
        M.register_callback(self.tool, M.events.PY_START, self.code)
        M.set_events(self.tool, M.events.PY_START)
        watch = self
        import stat as S
        import _frozen_importlib_external as BE
        # a folder's search: FileFinder.find_spec answers from its cache of the folder's names (no system
        # call), so its result is a function of which of the name's candidates (the name as a package
        # folder, the name with each loader suffix) are in the folder, and of the paths it then stats (the
        # tracer sees those). Each candidate is recorded with its kind as the search saw it (missing when not
        # in the cache); the cache's listing is then not a read of its own. A finder reached without this
        # wrapper lists its folder as a plain listing, which is recorded whole.
        real_ff = BE.FileFinder.find_spec

        def ff_find_spec(self_, fullname, target=None):
            spec = real_ff(self_, fullname, target)
            if watch.on and not getattr(watch.tls, "busy", False):
                tail = fullname.rpartition(".")[2]
                base = os.path.abspath(self_.path or os.getcwd())
                names = getattr(self_, "_path_cache", set())
                for n in [tail] + [tail + suffix for suffix, _ in self_._loaders]:
                    k = "missing"
                    if n in names:
                        try:
                            m = os.stat(os.path.join(base, n)).st_mode
                            k = "dir" if S.S_ISDIR(m) else "file" if S.S_ISREG(m) else "other"
                        except OSError:
                            pass
                    watch.put("s", os.path.join(base, n), k)
            return spec

        self.ff_code = ff_find_spec.__code__
        BE.FileFinder.find_spec = ff_find_spec
        # the environment is in the process's memory, so no system call reads it: every read of os.environ
        # or os.environb (and so os.getenv) goes through their class's __getitem__, which no earlier binding
        # can skip; reading it whole cannot be watched
        E = type(os.environ)
        get, it = E.__getitem__, E.__iter__

        def getitem(self_, key):
            try:
                v = get(self_, key)
            except KeyError:
                watch.put("e", os.fsdecode(key), None)
                raise
            watch.put("e", os.fsdecode(key), v if isinstance(v, str) else os.fsdecode(bytes(v)))
            return v

        def iter_(self_):
            watch.put("x", "the whole environment read")
            return it(self_)

        E.__getitem__, E.__iter__ = getitem, iter_
        # a finder's cache filled before the watch would hide its search: every finder lists again at its
        # next search, under the watch (invalidating reads nothing itself, so it runs before the watch)
        import importlib
        importlib.invalidate_caches()
        self.on = True

    def stop(self):
        self.on = False
        sys.monitoring.set_events(self.tool, 0)
        os.close(self.fd)


DEVICES = {"/dev/null", "/dev/zero", "/dev/full", "/dev/urandom", "/dev/random"}   # constant, or randomness (H1)


def trace(events, calls, unit, started, start, work, b):
    """The unit's trace from its Python-level events and its system calls, or (None, why) when it may not be
    kept. Every item is taken at the read, or after the run and bracketed back to `started` by ctime."""
    import stat as S
    work = os.path.abspath(work) + os.sep

    def own(p):                          # the helper's own scratch for this unit: its request, bytecode, log
        return (p + os.sep).startswith(work)

    def ancestor(p, k):                  # an ancestor of the checkout is a directory wherever it lives
        return k == "dir" and (str(ROOT) + os.sep).startswith(p.rstrip(os.sep) + os.sep)

    code, env, untraced = {}, {}, list(calls["untraced"])
    ran_std, module_reads, fills = set(), {}, {}
    stats = {p: k for p, k in calls["stats"].items() if not own(p) and not ancestor(p, k)}
    lstats = {p: k for p, k in calls["lstats"].items() if not own(p) and not ancestor(p, k)}
    for e in events:
        t = e[0]
        if t == "c":
            f = e[1]
            if f.startswith("<") or os.path.abspath(f) == os.path.abspath(__file__):
                continue
            f = os.path.abspath(f)
            if f.startswith(str(ROOT) + os.sep):
                lines = code.setdefault(f, set())
                if e[3] != "<module>":           # a module's own code is its skeleton (note 114 review 1 E2)
                    lines.add(e[2])
            elif stdlib(f) and e[4]:
                ran_std.add((f, e[3]))
        elif t == "m":
            module_reads[e[1]] = module_reads.get(e[1], 0) + 1
        elif t == "f":
            fills[e[1]] = fills.get(e[1], 0) + 1
        elif t == "s":
            if not own(e[1]) and stats.setdefault(e[1], e[2]) != e[2]:
                untraced.append(f"{e[1]} changed while the unit ran")
        elif t == "e":                   # the value the unit read, when it read it; PIPELINE_ variables too
            env.setdefault(e[1], e[2])   # (note 114 review 2 B4); a later read follows from the unit's own writes
            if e[2] is not None and SECRET.search(e[1]):
                untraced.append(f"a read of {e[1]}, whose value no trace holds")
        elif t == "x":
            untraced.append(e[1])
    # every file opened for reading is a read, except a repository module's source the import machinery
    # loaded as a module (its code is traced by AST) for as many opens as it loaded; outside the repository
    # every file, module sources included, is a read kept by its size and time
    files, opened_dirs = {}, []
    for p, n in calls["opens"].items():
        if own(p) or p in calls["created"] or p in DEVICES:
            continue
        if p.startswith(str(ROOT) + os.sep) and n <= module_reads.get(p, 0):
            continue
        try:
            m = os.stat(p).st_mode
        except OSError:
            m = None
        if m is not None and not S.S_ISREG(m) and not S.S_ISDIR(m):
            untraced.append(f"a read of {p}, which is not a regular file")
            continue
        if m is not None and S.S_ISDIR(m):
            if stats.setdefault(p, "dir") != "dir":
                untraced.append(f"{p} changed while the unit ran")
            opened_dirs.append(p)            # a directory opened is one whose kind the open answered
            continue
        files[p] = None
    dirs = {d for d, n in calls["listings"].items() if not own(d) and n > fills.get(d, 0)}
    links = {p: v for p, v in calls["links"].items() if not own(p)}
    acc = {p: v for p, v in calls["access"].items() if not own(p)}
    writes = {p: v for p, v in calls["writes"].items() if not own(p)}
    if untraced:
        return None, f"it cannot be watched: {sorted(set(untraced))[:3]}"
    srcs = {f: pathlib.Path(f).read_text(errors="replace") for f in code}
    docs = any(tok in s for s in srcs.values() for tok in DOC_TOKENS)
    docs = docs or any(os.path.basename(f) == m and q.split(".")[-1] in qs for f, q in ran_std for m, qs in DOC_STDLIB)
    pos = any(tok in s for s in srcs.values() for tok in POS_TOKENS) \
        or any(any(m in f for m in POS_STDLIB) for f, _ in ran_std)
    full = any(tok in s for s in srcs.values() for tok in CODE_TOKENS)
    V = _V()
    inside = str(ROOT) + os.sep
    loose = V.differs(b, [rel(f) for f in [*code, *files] if f.startswith(inside)], ROOT)

    def at(f):                           # None: as commit b holds it; else its stat (note 115 R3)
        return V.stat(f) if rel(f) in loose else None
    out = {"rule": RULE, "unit": unit, "python": sys.version, "startup": start, "base": b,
           "docs": docs, "pos": pos, "full": full,
           "code": {}, "repo": {}, "outside": {}, "kernel": {}, "dirs": {}, "stats": {}, "lstats": {}, "links": {},
           "access": {}, "writes": {}, "env": {}}
    for f, lines in sorted(code.items()):
        got = parsed(f, docs, pos, full)
        if got is None or got[0] == "syntax-error":
            return None, f"{rel(f)} cannot be read back"
        mod, defs, spans = got
        used = set()
        for ln in lines:
            inner = [s for s in spans if s[0] <= ln <= s[1]]
            if inner:
                used.add(min(inner, key=lambda s: s[1] - s[0])[2])
        out["code"][rel(f)] = {"defs": sorted(used), **({"stat": at(f)} if at(f) is not None else {})}
    for f in sorted(files):
        if f.startswith(inside):
            out["repo"][rel(f)] = at(f)
        elif f.startswith(("/proc/", "/sys/")):
            out["kernel"][f] = tunable(f)        # a kernel tunable: the value it answers (H4)
        else:
            out["outside"][f] = outside(f)
    for d in sorted(dirs):
        out["dirs"][rel(d)] = listing(d)
    for field, vals in (("stats", stats), ("lstats", lstats), ("links", links)):
        for p in sorted(vals):
            out[field][rel(p)] = vals[p]         # as the call returned it, when the unit made it
    for p in sorted(acc):
        out["access"][rel(p)] = acc[p]
    for p in sorted(writes):
        out["writes"][rel(p)] = writes[p]
    for k in sorted(env):
        out["env"][k] = env[k]
    # every file and listing the trace names must be as it was when the unit started (ctime cannot be set
    # back, and `started` was taken before the process existed); a link on the way to a path is replaced,
    # never changed in place, so its own ctime shows a link retargeted during the run
    # a file the unit made is bracketed too: once made, another process could write it (review 24 P2); one
    # still there has the unit's own ctime, so the unit is untraced, and one it removed has none left (H5)
    made = [p for p in calls["created"] if not own(p)]
    for p in [*code, *files, *dirs, *opened_dirs, *made]:
        if p.startswith(("/proc/", "/sys/")):
            continue                     # kernel state: no ctime; its answer is asked again (H4)
        try:
            if os.stat(p).st_ctime_ns >= started:
                return None, f"{rel(p)} changed while the unit ran"
        except OSError:
            pass
        q = os.path.abspath(p)
        while True:
            try:
                st = os.lstat(q)
                if S.S_ISLNK(st.st_mode) and st.st_ctime_ns >= started:
                    return None, f"{rel(q)}, a link on the way to {rel(p)}, changed while the unit ran"
            except OSError:
                pass
            up = os.path.dirname(q)
            if up == q:
                break
            q = up
    return out, None


def _dump(rec):
    return json.dumps(rec, indent=1, default=str) + "\n"


def _write_text(path, text):
    """Write text to path atomically: a run killed mid-write leaves the old file or the new one."""
    p = pathlib.Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=p.parent, prefix=f".{p.name}.")
    with os.fdopen(fd, "w") as f:
        f.write(text)
    os.replace(tmp, p)


def _write(path, rec):
    _write_text(path, _dump(rec))


def _unit_main(spec_file):
    spec = json.loads(pathlib.Path(spec_file).read_text())
    mod_path = absolute(spec["module"])
    import importlib.util, traceback
    # a pool that takes the default start method is forked, so its workers are watched (Python 3.14
    # makes forkserver the default on Linux; note 114 review 2 B3)
    import multiprocessing
    multiprocessing.set_start_method("fork", force=True)
    w = Watch(spec["log"])
    w.start()
    import site
    site.main()                          # what -S held back, now watched: its files, code and variables
    try:
        sys.argv = [mod_path]
        sys.path[0] = os.path.dirname(mod_path)       # as when the module is run as a script
        name = pathlib.Path(mod_path).stem
        s = importlib.util.spec_from_file_location(name, mod_path)
        m = importlib.util.module_from_spec(s)
        sys.modules[name] = m
        s.loader.exec_module(m)
        fn = m
        for part in spec["fn"].split("."):
            fn = getattr(fn, part)
        rec = fn(*spec["args"])
        if not isinstance(rec, dict):
            raise TypeError(f"a unit returns its record as a dict, not {type(rec).__name__}")
        text = _dump(rec)
    except BaseException as e:
        w.stop()
        pathlib.Path(spec["result"]).write_text(json.dumps({"error": type(e).__name__, "message": str(e),
                                                            "traceback": traceback.format_exc()}))
        sys.exit(3)
    w.stop()
    pathlib.Path(spec["result"]).write_text(json.dumps({"record": text}))


if __name__ == "__main__" and sys.argv[1:2] == ["--unit"]:
    _unit_main(sys.argv[2])
