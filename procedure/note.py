#!/usr/bin/env python3
"""Theory notes: the one allocator of note numbers and index rows (sweep item T5; CLAUDE.md "How to
settle an open question" step 3; docs/workflow.md L1, Q1; docs/theory/README.md).

    python3 procedure/note.py new <slug> --title '<title>' --kind research|review|reference \\
        --section '<index heading>' --governs '<what it governs>'
    python3 procedure/note.py new <slug> --title '<title>' --resolves <NN> --section '<heading>' --governs '<…>'
    python3 procedure/note.py next                       # the next free number

`new` takes the number from the index's "Next free number", writes the note's skeleton at
docs/theory/NN-<slug>.md (a resolution of open problem NN gets NN-<slug>-resolution.md and keeps NN),
adds its row to the index section named, and moves the counter. It refuses a number already in use,
except the one legitimate pair: an open problem and its resolution. Research asks are numbered by the
same allocator through `procedure/ask.py send`. The edit guard refuses creating docs/theory/NN-*.md any
other way, and procedure/verify.py (theory_findings, its own re-derivation) reports an index row with
no file, a file with no row, a duplicate number, or a counter at or below a number in use.
"""
import argparse, datetime, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
THEORY = ROOT / "docs" / "theory"
INDEX = THEORY / "README.md"
COUNTER = re.compile(r"Next free number: \*\*(\d+)\*\*")


class NoteError(Exception):
    pass


def numbered():
    """{number: [file names]} of the numbered notes."""
    out = {}
    for p in THEORY.glob("[0-9]*.md"):
        out.setdefault(int(p.name.split("-")[0]), []).append(p.name)
    return out


def counter(text=None):
    m = COUNTER.search(text if text is not None else INDEX.read_text())
    if not m:
        raise NoteError("docs/theory/README.md has no 'Next free number: **N**'")
    return int(m.group(1))


def allocate(filename, row, section, resolves=None):
    """Reserve a number: returns (number, path). Writes the index row and moves the counter; the caller
    writes the file. `filename` and `row` are functions of the number."""
    idx = INDEX.read_text()
    secs = re.findall(r"^## (.+)$", idx, re.M)
    if section not in secs:
        raise NoteError(f"--section must be one of the index's headings: {secs}")
    used = numbered()
    if resolves is not None:
        n = int(resolves)
        names = used.get(n, [])
        if not any("-open-problem-" in x for x in names):
            raise NoteError(f"note {n} is not an open problem; a resolution of your own takes a new number")
        if any(x.endswith("-resolution.md") for x in names):
            raise NoteError(f"open problem {n} already has a resolution: {names}")
    else:
        n = counter(idx)
        if n in used:
            raise NoteError(f"note {n} exists although the index says it is free: {used[n]}")
    path = THEORY / filename(n)
    if path.exists():
        raise NoteError(f"{path.name} exists")
    lines = idx.split("\n")
    start = lines.index(f"## {section}")
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    last = max((i for i in range(start, end) if lines[i].startswith("| [")), default=None)
    if last is None:
        raise NoteError(f"section '{section}' has no table of notes")
    lines.insert(last + 1, row(n))
    new = "\n".join(lines)
    if resolves is None:
        new = COUNTER.sub(f"Next free number: **{n + 1}**", new, count=1)
    INDEX.write_text(new)
    return n, path


KINDS = {"research": "Claude's research", "review": "Review", "reference": "Reference"}


def cell(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def new(slug, title, kind, section, governs, resolves=None):
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        raise NoteError("a slug is lower-case letters, digits and hyphens")
    today = datetime.date.today().isoformat()
    if resolves is not None:
        fname = lambda n: f"{n}-{slug}-resolution.md"
        row = lambda n: f"| [{n} resolution]({fname(n)}) | Answer | In progress | {cell(governs)} |"
        status = f"resolution of [problem {resolves}]({{ask}}) (Claude, {today}); in progress"
    else:
        suffix = "-resolution" if kind == "research" else ""
        fname = lambda n: f"{n}-{slug}{suffix}.md"
        row = lambda n: f"| [{n}]({fname(n)}) | {KINDS[kind]} | In progress | {cell(governs)} |"
        status = f"{kind} (Claude, {today}); in progress"
    n, path = allocate(fname, row, section, resolves)
    if resolves is not None:
        ask = next(x for x in numbered()[n] if "-open-problem-" in x)
        status = status.format(ask=ask)
    path.write_text(f"# {n}. {title}\n\n**Status:** {status}. Feeds: {governs}. Mathematics only "
                    f"(docs/workflow.md L1): a rule that uses this note's results lives in code or data with a test, "
                    f"or in docs/workflow.md, and points here.\n\n"
                    f"**The question.**\n\n## 1.\n")
    print(f"wrote {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path} and its index row")
    return n, path


def main(argv):
    sys.path.insert(0, str(ROOT / "procedure"))
    import verify
    verify.install_hooks()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("new"); a.add_argument("slug"); a.add_argument("--title", required=True)
    a.add_argument("--kind", choices=sorted(KINDS), default="research"); a.add_argument("--resolves", type=int)
    a.add_argument("--section", required=True); a.add_argument("--governs", required=True)
    sub.add_parser("next")
    o = ap.parse_args(argv)
    try:
        if o.cmd == "next":
            print(counter())
        else:
            new(o.slug, o.title, o.kind, o.section, o.governs, o.resolves)
    except NoteError as e:
        sys.exit(f"note: {e}")


if __name__ == "__main__":
    main(sys.argv[1:])
