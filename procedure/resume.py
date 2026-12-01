"""Unit-by-unit stages that keep a unit's result exactly as long as nothing it used has changed (note 93 R1,
and note 114, which replaces note 93 R2).

A stage tool that works unit by unit (a family, a rank record) runs each unit through this helper:

    import resume
    for fid in families:
        out = OUT / f"{fid}.json"
        if resume.kept(out, certify, fid, limit):          # its recorded trace still holds: nothing to do
            print(f"{fid}: kept"); continue
        rec = resume.compute(out, certify, fid, limit)     # runs certify(fid, limit) in its own process

`compute` runs the unit's function in a fresh Python process that watches the computation from its first
instruction (note 114 §3): every function body that starts executing (sys.monitoring), every file opened,
directory listed and path stat'ed, every environment variable read and every module imported (audit hooks
and wrappers), in that process and in every process it forks. It writes the function's returned record,
and beside it (trace_path, so an unchanged record keeps its bytes) a trace of what was used: each module's top-level code and each executed function's AST (comments
and formatting dropped; docstrings and line positions dropped only where nothing that ran can read them),
the content hash of each file read, the listing of each directory scanned, the kind of each path stat'ed,
each variable read, where each import resolved, every file of code outside the repository (the standard
library included) and the interpreter by content, the Python version, the unit's function and arguments.
`kept` recomputes each of those from the files as they are now and reuses the unit only when every one is
equal. Note 114 Theorem 1: a deterministic computation whose recorded trace still holds would execute
exactly as recorded, so its record would be the same; a change that can affect the record changes a
traced item, and a change that touches nothing the unit used (a comment, a docstring, a print in the
tool's main loop, another family's generator) recomputes nothing.

A unit is written without a trace, so the next run recomputes it, when it runs outside the pipeline (no
PIPELINE_INPUTS_DIGEST), when a declared input's stat moved since the run started (note 93 R1, pipeline
reviews 18-19), when a file it used was changed after the unit started, when it started a process by exec
or spawn, opened a socket or read the whole environment (it cannot be watched there), or when its record
is a refusal (`unstamped_if`). Residuals (note 114 §5): nondeterminism (the clock, unseeded randomness,
hash-seed order), state outside files and the environment, file metadata other than kind used
as data, and code that reads its own docstrings or line numbers by a route the token scan does not see.
`verify.py --full`, a clean rebuild, shows any of these.
"""
import ast, hashlib, json, os, pathlib, re, subprocess, sys, sysconfig, tempfile, threading, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
RULE = "note 114"


# ---------------------------------------------------------------- shared with the pipeline (note 93 R1)

def stat(path):
    """An input's stat as [mtime_ns, ctime_ns, size, inode], or None if it is missing. A write changes it
    even when the content is put back; ctime cannot be set back by the writer."""
    try:
        s = os.stat(path)
    except OSError:
        return None
    return [s.st_mtime_ns, s.st_ctime_ns, s.st_size, s.st_ino]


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


def digest():
    """The stage's input digest, or None outside a pipeline run (then nothing is kept or traced)."""
    return os.environ.get("PIPELINE_INPUTS_DIGEST") or None


# ---------------------------------------------------------------- hashing what a unit used

def sha(b):
    return hashlib.sha256(b).hexdigest()


def rel(p):
    p = os.path.abspath(p)
    r = str(ROOT)
    return p[len(r) + 1:] if p.startswith(r + os.sep) else p


def absolute(p):
    return p if os.path.isabs(p) else str(ROOT / p)


_STD = tuple(sorted({os.path.realpath(sysconfig.get_paths()[k]) + os.sep for k in ("stdlib", "platstdlib")}))


def stdlib(p):
    """A path of the interpreter's own library. Used only to find which standard-library readers of
    docstrings and positions ran; its files are traced by content like any other (note 114 round 5)."""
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
    """The module's hash with every function body at module or class level replaced by `pass` (what runs
    at import), and each such function's own hash by dotted name, with its span of lines. A function nested
    in a function is part of the enclosing one."""
    tree = ast.parse(source)
    if not docs:
        _strip_docs(tree)
    defs, spans, seen = {}, [], {}

    def dump(n):
        return sha(ast.dump(n, include_attributes=pos).encode())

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
    # the skeleton: exactly the bodies hashed on their own are removed, keeping what the function shows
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
    if st is not None and time.time_ns() - max(st[0], st[1]) > SETTLED_NS:   # as file_hash
        _PARSED[k] = got
    return got


_HASHED = {}
SETTLED_NS = 2_000_000_000    # a file whose change time is older than this is cached by its stat


def file_hash(p):
    """A file's content hash. Within one process it is reused while the file's device, inode, size,
    mtime and ctime are those it had when hashed, and only when its ctime was at least SETTLED_NS old then:
    a write moves the ctime, which cannot be set back, and a write in the same clock tick as the hash is
    excluded because the hash is not cached then."""
    try:
        st = os.stat(p)
    except OSError:
        st = None
    import stat as S
    key = None
    if st is not None and S.S_ISREG(st.st_mode):
        key = (p, st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)
        if key in _HASHED:
            return _HASHED[key]
    try:
        h = sha(pathlib.Path(p).read_bytes())
    except IsADirectoryError:
        return "dir"
    except OSError:
        return None
    if key is not None and time.time_ns() - max(st.st_ctime_ns, st.st_mtime_ns) > SETTLED_NS:
        _HASHED[key] = h
    return h


def own_kind(e):
    """A directory entry's own kind, as the listing gave it (no stat of a link's target)."""
    return "link" if e.is_symlink() else "dir" if e.is_dir(follow_symlinks=False) else \
        "file" if e.is_file(follow_symlinks=False) else "other"


def followed_kind(e):
    """A directory entry's kind with a link followed (missing for a broken link)."""
    import stat as S
    try:
        m = e.stat().st_mode
    except OSError:
        return "missing"
    return "dir" if S.S_ISDIR(m) else "file" if S.S_ISREG(m) else "other"


def entry(e):
    """A listed entry as the listing itself gives it: its name and its own kind. Both are fixed by the
    folder: any change to them moves the folder's ctime, which brackets the run (trace). What an entry
    answers about a link's target is recorded when the unit asks it (Watch's scandir; note 114 round 9)."""
    return (e.name, own_kind(e))


def listing(p):
    try:
        return sha(json.dumps(sorted(entry(e) for e in os.scandir(p))).encode())
    except OSError:
        return None


def whole_dir(d):
    """The names of the regular files in d, or None if it cannot be listed."""
    try:
        return sorted(e.name for e in os.scandir(d) if e.is_file())
    except OSError:
        return None


def dir_digest(d):
    """One hash of every regular file in d, by name and content."""
    names = whole_dir(d)
    if names is None:
        return None
    return sha(json.dumps([[n, file_hash(os.path.join(d, n))] for n in names]).encode())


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


def resolve(name, path):
    """Where `import name` would load from along path, as a repository path, or None."""
    import importlib.machinery as M
    try:
        spec = M.PathFinder.find_spec(name, path)
    except (ImportError, ValueError):
        return None
    if spec is None:
        return None
    o = spec.origin if spec.origin not in (None, "namespace") else (list(spec.submodule_search_locations or []) or [None])[0]
    return rel(o) if o else None


STARTUP_SKIP = ("PYTHONPYCACHEPREFIX",)   # set fresh for every unit by compute; it changes no result


def startup():
    """The environment the interpreter reads before any step runs (note 114 review 4 F1): every PYTHON*
    variable (-O, UTF-8 mode, hash seed, warnings, ...), LANG, LANGUAGE and LC_* (the default text
    encoding), with the interpreter itself. A variable added, removed or changed differs here."""
    keys = sorted(k for k in os.environ if (k.startswith(("PYTHON", "LC_")) or k in ("LANG", "LANGUAGE"))
                  and k not in STARTUP_SKIP)
    return {"executable": sys.executable, "binary": {p: file_hash(p) for p in interpreter()},
            "env": {k: sha(os.environ[k].encode()) for k in keys}}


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


def env_value(k):
    v = os.environ.get(k)
    return None if v is None else sha(v.encode())


def _format():
    """The hash of this helper's code, by AST: how it watches, sorts, records and stores. A trace written by
    another version of it is never held, since that version may have recorded less (note 114 round 4)."""
    return sha(ast.dump(ast.parse(pathlib.Path(__file__).read_text())).encode())


# ---------------------------------------------------------------- the parent side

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
    """True when out holds the record its trace names and the trace still holds (note 114 R2). Outside the
    pipeline, never."""
    if digest() is None:
        return False
    try:
        tr = json.loads(trace_path(out).read_text())
    except (OSError, ValueError):
        return False
    return isinstance(tr, dict) and tr.get("record") == file_hash(out) and holds(tr, _spec(fn, args))


def holds(tr, unit):
    """Every item of the trace recomputed from the files as they are now equals the recorded one."""
    if tr.get("unit") != unit or tr.get("python") != sys.version or tr.get("format") != _format() \
            or tr.get("startup") != startup():
        return False
    docs, pos, full = tr.get("docs", True), tr.get("pos", True), tr.get("full", True)
    for p, rec in tr.get("code", {}).items():
        got = parsed(absolute(p), docs, pos, full)
        if got is None or got[0] != rec["module"]:
            return False
        if any(got[1].get(d) != h for d, h in rec["defs"].items()):
            return False
    import importlib
    importlib.invalidate_caches()
    checks = (("files", file_hash), ("read_dirs", dir_digest), ("dirs", listing), ("stats", kind),
              ("lstats", lkind), ("links", link_target))
    for field, f in checks:
        if any(f(absolute(p)) != v for p, v in tr.get(field, {}).items()):
            return False
    if any(env_value(k) != v for k, v in tr.get("env", {}).items()):
        return False
    paths = [[absolute(d) for d in path] for path in tr.get("paths", [])]
    return all(resolve(n, paths[i]) == o for n, (o, i) in tr.get("imports", {}).items())


def compute(out, fn, *args, unstamped_if=None):
    """Run fn(*args) in its own watched process; it writes its record to out (traced when it may be kept)
    and the record, without its trace, is returned. A raise in fn is raised here as UnitFailed."""
    out = pathlib.Path(out).resolve()
    fd, spec_file = tempfile.mkstemp(prefix="unit-", suffix=".json")
    res = spec_file + ".result"
    with os.fdopen(fd, "w") as f:
        json.dump({**_spec(fn, args), "out": str(out), "result": res, "unstamped_if": unstamped_if}, f)
    try:
        with tempfile.TemporaryDirectory(prefix="unit-pycache-") as cache:
            # compiled from the source it traces: a stale .pyc (same mtime second and size) is never read
            # -S: site's start-up (.pth files, sitecustomize, usercustomize, the user site) runs inside the
            # unit, under the watch, not before it (note 114 review 5 B1, review 6 G1, pipeline review 30 G1)
            r = subprocess.run([sys.executable, "-S", __file__, "--unit", spec_file],
                               env=dict(os.environ, PYTHONPYCACHEPREFIX=cache))
        try:
            result = json.loads(pathlib.Path(res).read_text())
        except (OSError, ValueError):
            raise SystemExit(f"{rel(fn.__code__.co_filename)} {fn.__qualname__}{tuple(args)}: the unit's process "
                             f"exited {r.returncode} without a result")
    finally:
        for p in (spec_file, res):
            if os.path.exists(p):
                os.unlink(p)
    if "error" in result:
        raise UnitFailed(result["error"], result["message"], result.get("traceback", ""))
    return json.loads(out.read_text())


# ---------------------------------------------------------------- the unit's process

class Watch:
    """Records what the computation uses, in this process and in every process forked from it, as lines
    appended to one log (one write per line, O_APPEND)."""

    def __init__(self):
        fd, self.log = tempfile.mkstemp(prefix="unit-trace-", suffix=".log")
        os.close(fd)
        self.fd = os.open(self.log, os.O_WRONLY | os.O_APPEND)   # forked workers append to the same log
        self.on, self.tls = False, threading.local()

    def put(self, *fields):
        if self.on:
            os.write(self.fd, (json.dumps(fields) + "\n").encode())

    def see(self, path, k, what, how="s"):
        """A stat of path ("s", the link followed) or an lstat ("L", not followed) with the kind it found, or
        a readlink ("R") with the target it returned: kept as seen, so a later change shows on the next
        run, and compared at the next run by the same call (note 114 review 11 B1)."""
        self.tls.busy = True
        try:
            self.put(how, os.path.abspath(os.fsdecode(path)) if not k.get("dir_fd") else "", what)
        finally:
            self.tls.busy = False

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
                p, mode, flags = (list(args) + [None, None])[:3]
                write_only = (mode is not None and "r" not in mode and "+" not in mode) or \
                    (mode is None and isinstance(flags, int) and flags & os.O_ACCMODE == os.O_WRONLY)
                if isinstance(p, (str, bytes, os.PathLike)) and not write_only:
                    p = os.path.abspath(os.fsdecode(p))
                    self.put("m" if self.module_read(p) else "o", p)
            elif event in ("os.listdir", "os.scandir"):
                p = args[0] if args else None
                if isinstance(p, int):
                    self.put("x", event + " by descriptor")
                elif not self.finder_fill():
                    self.put("l", os.path.abspath(os.fsdecode(p) if p is not None else "."))
            elif event in ("subprocess.Popen", "os.posix_spawn", "os.exec", "os.spawn", "os.system",
                           "os.startfile", "socket.connect", "socket.bind", "socket.getaddrinfo", "ctypes.dlopen"):
                self.put("x", event)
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
        # multiprocessing's spawn and forkserver start their processes here with no audit event; such a
        # process is not watched, so the unit is not kept (pipeline review 28 F3)
        import _posixsubprocess
        import stat as S
        real_stat, real_lstat = os.stat, os.lstat
        real_fork_exec = _posixsubprocess.fork_exec

        def fork_exec(*a, **k):
            watch.put("x", "a process started by fork_exec (multiprocessing spawn or forkserver)")
            return real_fork_exec(*a, **k)

        _posixsubprocess.fork_exec = fork_exec
        # the import system's own reads of the file system, which no audit event reports: every stat a
        # finder or loader makes passes through _bootstrap_external._path_stat (looked up by name at each
        # call), and every listing a FileFinder makes is an os.listdir audit event (note 114 round 6). A
        # name resolved by any route (import, import_module, util.find_spec, a finder called directly)
        # leaves in the trace the listing of each folder it searched and the kind of each path it tried.
        import _frozen_importlib_external as BE
        real_path_stat = BE._path_stat
        prefix = os.path.abspath(sys.pycache_prefix) if sys.pycache_prefix else None

        def path_stat(path):
            if not watch.on or getattr(watch.tls, "busy", False):
                return real_path_stat(path)
            p = os.path.abspath(os.fsdecode(path) if path else os.getcwd())
            own = prefix is not None and (p == prefix or p.startswith(prefix + os.sep))   # this unit's own,
            # fresh bytecode cache (compute makes a new one for each unit): what it holds is compiled from code
            try:
                r = real_path_stat(path)
            except OSError:
                if not own:
                    watch.see(p, {}, "missing")
                raise
            if not own:
                watch.see(p, {}, "dir" if S.S_ISDIR(r.st_mode) else "file" if S.S_ISREG(r.st_mode) else "other")
            return r

        BE._path_stat = path_stat
        # and the resolution itself, which holds re-resolves: every path-based lookup reaches
        # PathFinder.find_spec through sys.meta_path, looked up on the class at each call
        real_pf = BE.PathFinder.find_spec

        def pf_find_spec(cls, fullname, path=None, target=None):
            if watch.on and not getattr(watch.tls, "busy", False):
                watch.put("i", fullname, [os.path.abspath(x) for x in (sys.path if path is None else path)
                                          if isinstance(x, str)])
            return real_pf(fullname, path, target)

        BE.PathFinder.find_spec = classmethod(pf_find_spec)
        # a folder's search: FileFinder.find_spec answers from its cache of the folder's names, so its
        # result is a function of which of the name's candidates (the name as a package folder, the name
        # with each loader suffix) are in the folder, and of the paths it then stats (_path_stat above).
        # Each candidate is recorded with its kind as the search saw it (missing when not in the cache),
        # whoever called the finder; the cache's listing itself is then not a read of its own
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
                            m = real_stat(os.path.join(base, n)).st_mode
                            k = "dir" if S.S_ISDIR(m) else "file" if S.S_ISREG(m) else "other"
                        except OSError:
                            pass
                    watch.see(os.path.join(base, n), {}, k)
            return spec

        self.ff_code = ff_find_spec.__code__
        BE.FileFinder.find_spec = ff_find_spec

        def follow(r):
            return "dir" if S.S_ISDIR(r.st_mode) else "file" if S.S_ISREG(r.st_mode) else "other"

        def own(r):
            return "link" if S.S_ISLNK(r.st_mode) else follow(r)

        def stat_(path, *a, **k):
            if not watch.on or getattr(watch.tls, "busy", False) or not isinstance(path, (str, bytes, os.PathLike)):
                return real_stat(path, *a, **k)
            how = "L" if k.get("follow_symlinks") is False else "s"
            try:
                r = real_stat(path, *a, **k)
            except OSError:
                watch.see(path, k, "missing", how)
                raise
            watch.see(path, k, own(r) if how == "L" else follow(r), how)
            return r

        def lstat_(path, *a, **k):
            if not watch.on or getattr(watch.tls, "busy", False) or not isinstance(path, (str, bytes, os.PathLike)):
                return real_lstat(path, *a, **k)
            try:
                r = real_lstat(path, *a, **k)
            except OSError:
                watch.see(path, k, "missing", "L")
                raise
            watch.see(path, k, own(r), "L")
            return r

        real_readlink = os.readlink

        def readlink_(path, *a, **k):
            if not watch.on or getattr(watch.tls, "busy", False) or not isinstance(path, (str, bytes, os.PathLike)):
                return real_readlink(path, *a, **k)
            try:
                r = real_readlink(path, *a, **k)
            except OSError:
                watch.see(path, k, None, "R")
                raise
            watch.see(path, k, os.fsdecode(r), "R")
            return r

        os.readlink = readlink_
        real_scandir = os.scandir

        class Entry:
            """A DirEntry that records each answer about its kinds when the unit asks it: an own-kind
            question as an lstat of its path, a followed one (or stat) as a stat (pipeline review 36 K1)."""
            __slots__ = ("_e",)

            def __init__(self, e):
                self._e = e

            name = property(lambda self: self._e.name)
            path = property(lambda self: self._e.path)

            def __fspath__(self):
                return self._e.__fspath__()

            def __repr__(self):
                return repr(self._e)

            def __getattr__(self, a):
                return getattr(self._e, a)

            def _own(self):
                watch.see(self._e.path, {}, own_kind(self._e), "L")

            def _followed(self):
                watch.see(self._e.path, {}, followed_kind(self._e), "s")

            def inode(self):
                return self._e.inode()

            def is_symlink(self):
                r = self._e.is_symlink()
                self._own()
                return r

            def is_dir(self, *, follow_symlinks=True):
                r = self._e.is_dir(follow_symlinks=follow_symlinks)
                self._followed() if follow_symlinks else self._own()
                return r

            def is_file(self, *, follow_symlinks=True):
                r = self._e.is_file(follow_symlinks=follow_symlinks)
                self._followed() if follow_symlinks else self._own()
                return r

            def is_junction(self):
                r = self._e.is_junction()
                self._own()
                return r

            def stat(self, *, follow_symlinks=True):
                try:
                    r = self._e.stat(follow_symlinks=follow_symlinks)
                finally:
                    self._followed() if follow_symlinks else self._own()
                return r

        class Scan:
            def __init__(self, it):
                self._it = it

            def __iter__(self):
                return self

            def __next__(self):
                e = next(self._it)
                return Entry(e) if watch.on and not getattr(watch.tls, "busy", False) else e

            def __enter__(self):
                return self

            def __exit__(self, *a):
                self._it.close()

            def close(self):
                self._it.close()

            def __del__(self):
                try:
                    self._it.close()
                except Exception:
                    pass

        def scandir_(path=None):
            it = real_scandir(path) if path is not None else real_scandir()
            if not watch.on or getattr(watch.tls, "busy", False):
                return it
            return Scan(it)

        os.scandir = scandir_
        os.stat, os.lstat = stat_, lstat_
        E = type(os.environ)
        get, it = E.__getitem__, E.__iter__

        def getitem(self_, key):
            try:
                v = get(self_, key)
            except KeyError:
                watch.put("e", key, None)
                raise
            watch.put("e", key, sha(v.encode()) if isinstance(v, str) else sha(bytes(v)))
            return v

        def iter_(self_):
            watch.put("x", "the whole environment read")
            return it(self_)

        E.__getitem__, E.__iter__ = getitem, iter_
        # a finder's cache filled before the watch would hide its listing: every finder lists again at its
        # next search, under the watch (invalidating reads nothing itself, so it runs before the watch)
        import importlib
        importlib.invalidate_caches()
        self.on = True

    def stop(self):
        self.on = False
        sys.monitoring.set_events(self.tool, 0)
        lines = pathlib.Path(self.log).read_text().splitlines()
        os.close(self.fd)
        os.unlink(self.log)
        return [json.loads(x) for x in lines if x]


def trace(events, unit, started, log=None, start=None):
    """The unit's trace from its watch log, or (None, why) when it may not be kept."""
    import stat as S
    code, files, dirs, stats, env, imports, untraced = {}, {}, {}, {}, {}, {}, []
    lstats, links = {}, {}
    ran_std, loaded = set(), set()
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
            else:
                files[f] = None                  # code outside the repository, the standard library included,
                if stdlib(f) and e[4]:           # is kept by its file's content (note 114 round 5)
                    ran_std.add((f, e[3]))
        elif t == "m":
            loaded.add(e[1])
        elif t in ("o", "l", "s", "L", "R"):
            p = e[1]
            if not p:
                untraced.append("a path given relative to a directory descriptor")
            elif p == log or p == "/dev/null" or (t in ("s", "L") and e[2] == "dir" and
                                                                 (str(ROOT) + os.sep).startswith(p.rstrip(os.sep) + os.sep)):
                pass                             # an ancestor of the checkout is a directory wherever it lives
            elif t in ("s", "L", "R"):
                seen = {"s": stats, "L": lstats, "R": links}[t]
                if seen.setdefault(p, e[2]) != e[2]:
                    untraced.append(f"{p} changed while the unit ran")
            else:
                {"o": files, "l": dirs}[t][p] = None
        elif t == "e":                   # the value the unit read, when it read it; PIPELINE_ variables too
            env.setdefault(e[1], e[2])   # (note 114 review 2 B4); a later read follows from the unit's own writes
        elif t == "i":
            imports.setdefault(e[1], e[2])
        elif t == "x":
            untraced.append(e[1])
    # a read the import machinery made to load a module is that module's source or its bytecode compiled
    # from it: a repository module is traced by *code*, any other by its source's content
    for p in loaded:
        if p.endswith(".pyc") or p.startswith(str(ROOT) + os.sep):
            continue
        files[p] = None
    # every module this process holds that is loaded from a file outside the repository, the standard
    # library and modules imported before the watch started included, is kept by its file's content
    for m in list(sys.modules.values()):
        o = getattr(getattr(m, "__spec__", None), "origin", None)
        if isinstance(o, str) and os.path.isabs(o) and os.path.isfile(o) and not o.startswith(str(ROOT) + os.sep):
            files[os.path.abspath(o)] = None
    if untraced:
        return None, f"it cannot be watched: {sorted(set(untraced))[:3]}"
    srcs = {f: pathlib.Path(f).read_text(errors="replace") for f in code}
    docs = any(tok in s for s in srcs.values() for tok in DOC_TOKENS)
    docs = docs or any(os.path.basename(f) == m and q.split(".")[-1] in qs for f, q in ran_std for m, qs in DOC_STDLIB)
    pos = any(tok in s for s in srcs.values() for tok in POS_TOKENS) \
        or any(any(m in f for m in POS_STDLIB) for f, _ in ran_std)
    full = any(tok in s for s in srcs.values() for tok in CODE_TOKENS)
    out = {"rule": RULE, "unit": unit, "python": sys.version, "format": _format(), "startup": start,
           "docs": docs, "pos": pos,
           "full": full,
           "code": {}, "files": {}, "read_dirs": {}, "dirs": {}, "stats": {}, "lstats": {}, "links": {},
           "env": {}, "imports": {}}
    for f, lines in sorted(code.items()):
        got = parsed(f, docs, pos, full)
        if got is None or got[0] == "syntax-error":
            return None, f"{rel(f)} cannot be read back"
        mod, defs, spans = got
        used = {}
        for ln in lines:
            inner = [s for s in spans if s[0] <= ln <= s[1]]
            if inner:
                name = min(inner, key=lambda s: s[1] - s[0])[2]
                used[name] = defs[name]
        out["code"][rel(f)] = {"module": mod, "defs": dict(sorted(used.items()))}
    # a directory whose every file was read is recorded as one digest of their contents, by name
    every_file = list(files)             # each one bracketed below, those folded into a directory too
    by_dir = {}
    for f in files:
        by_dir.setdefault(os.path.dirname(f), set()).add(os.path.basename(f))
    for d, names in sorted(by_dir.items()):
        whole = whole_dir(d)
        if whole is not None and len(names) > 1 and set(whole) == names:
            out["read_dirs"][rel(d)] = dir_digest(d)
            files = {f: v for f, v in files.items() if os.path.dirname(f) != d}
    for f in sorted(files):
        out["files"][rel(f)] = file_hash(f)
    for d in sorted(dirs):
        out["dirs"][rel(d)] = listing(d)
    for p in sorted(stats):
        out["stats"][rel(p)] = stats[p]          # the kind the unit saw, the link followed
    for p in sorted(lstats):
        out["lstats"][rel(p)] = lstats[p]        # the kind of the path itself
    for p in sorted(links):
        out["links"][rel(p)] = links[p]          # the target readlink returned
    for k in sorted(env):
        out["env"][k] = env[k]
    paths = []
    for n, path in sorted(imports.items()):
        if "." in n:                     # a submodule is found along its package's __path__
            parent = sys.modules.get(n.rsplit(".", 1)[0])
            path = list(getattr(parent, "__path__", None) or [])
            if not path:
                continue
        path = [rel(p) for p in path]
        if path not in paths:
            paths.append(path)
        out["imports"][n] = [resolve(n, [absolute(p) for p in path]), paths.index(path)]
    out["paths"] = paths
    # an import resolved outside the repository (an extension module runs no Python code, so no code event
    # names it) is kept by its file's content (note 114 review 2 B6), the standard library's too
    for n, (o, _) in out["imports"].items():
        if o and os.path.isabs(o) and os.path.isfile(o):
            files.setdefault(o, None)
            out["files"][o] = file_hash(o)
    # every file the trace names must be as it was when the unit started (ctime cannot be set back)
    # a file's removal changes an entry of its directory, which moves that directory's ctime; a stat'ed
    # path's kind is kept as the unit saw it
    parents = {os.path.dirname(absolute(p)) for p, v in out["files"].items() if v is None}
    # a link on the way to a path is replaced, never changed in place, so a new ctime of the link itself
    # shows a link retargeted during the run (the stat above follows it to its target)
    for p in [*code, *every_file, *files, *(absolute(d) for d in out["read_dirs"]), *dirs, *parents]:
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


def _write(path, rec):
    """Write rec to path atomically: a run killed mid-write leaves the old file or the new one."""
    p = pathlib.Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=p.parent, prefix=f".{p.name}.")
    with os.fdopen(fd, "w") as f:
        f.write(_dump(rec))
    os.replace(tmp, p)


def _unit_main(spec_file):
    started = time.time_ns() - 50_000_000     # a margin for the file system's coarser clock
    spec = json.loads(pathlib.Path(spec_file).read_text())
    unit = {k: spec[k] for k in ("module", "fn", "args", "cwd")}
    mod_path = absolute(spec["module"])
    import importlib.util, traceback
    # a pool that takes the default start method is forked, so its workers are watched (Python 3.14
    # makes forkserver the default on Linux; note 114 review 2 B3)
    import multiprocessing
    multiprocessing.set_start_method("fork", force=True)
    start = startup()                    # as the interpreter started, before the unit can change the environment
    w = Watch()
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
    except BaseException as e:
        w.stop()
        pathlib.Path(spec["result"]).write_text(json.dumps({"error": type(e).__name__, "message": str(e),
                                                            "traceback": traceback.format_exc()}))
        sys.exit(3)
    log = w.log
    events = w.stop()
    why = None
    if digest() is None:
        why = "outside the pipeline"
    elif spec.get("unstamped_if") and rec.get(spec["unstamped_if"]):
        why = f"its record is a refusal ({spec['unstamped_if']})"
    elif not inputs_unchanged():
        why = "a declared input changed during the run"
    tr = None
    if why is None:
        tr, why = trace(events, unit, started, log, start)
    tp = trace_path(spec["out"])
    if tp.exists():
        tp.unlink()                      # first: a record written without a trace is never kept
    _write(spec["out"], rec)
    if tr:
        _write(tp, {**tr, "record": file_hash(spec["out"])})
    if why and digest() is not None:
        print(f"{unit['fn']}{tuple(unit['args'])}: written without a trace, so the next run recomputes it: {why}",
              flush=True)
    pathlib.Path(spec["result"]).write_text(json.dumps({"ok": True}))


if __name__ == "__main__" and sys.argv[1:2] == ["--unit"]:
    _unit_main(sys.argv[2])
