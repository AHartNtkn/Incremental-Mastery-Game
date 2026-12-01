#!/usr/bin/env python3
"""Theory notes: the one allocator of note numbers and index rows (sweep item T5; CLAUDE.md "How to
settle an open question" steps 3-4; docs/theory/README.md).

    python3 procedure/note.py new <slug> --title '<title>' --kind research|ask|review|reference \\
        --section '<index heading>' --governs '<what it governs>'
    python3 procedure/note.py new <slug> --title '<title>' --resolves <NN> --section '<heading>' --governs '<…>'
    python3 procedure/note.py next                       # the next free number

A file name says what a note is:

- docs/theory/NN-<slug>.md            Claude's own research (also reviews and references);
- docs/theory/NN-<slug>-ask.md        an open question sent to the outside researchers;
- docs/theory/archive/NN-<slug>-ask.md and NN-<slug>-answer.md
                                      an answered ask and the researchers' answer: references only.

`new` takes the number from the index's "Next free number", writes the note's skeleton, adds its
row to the index section named, and moves the counter. `--resolves NN` records a researchers' answer
to ask NN: it keeps NN, writes archive/NN-<slug>-answer.md and moves the ask into archive/ with every
link to it rewritten. A number is taken once, except an ask and its answer. The allocator exists
because threads work at the same time and two of them picking the same number by hand has happened.
"""
import argparse, datetime, os, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
THEORY = ROOT / "docs" / "theory"
INDEX = THEORY / "README.md"
COUNTER = re.compile(r"Next free number: \*\*(\d+)\*\*")


class NoteError(Exception):
    pass


def numbered():
    """{number: [paths relative to docs/theory]} of the numbered notes, archive included."""
    out = {}
    for p in list(THEORY.glob("[0-9]*.md")) + list((THEORY / "archive").glob("[0-9]*.md")):
        out.setdefault(int(p.name.split("-")[0]), []).append(str(p.relative_to(THEORY)))
    return out


TEXT = (".md", ".py", ".ts", ".tsx", ".json", ".sh", ".txt", ".csv", ".jl")


def move(old, new):
    """Move a file and rewrite every relative or repo-rooted reference to it in the repo's text files:
    each mention of its file name whose path resolves to the old file is replaced by the path to the new
    one, relative in the same way."""
    old, new = old.resolve(), new.resolve()
    new.parent.mkdir(parents=True, exist_ok=True)
    pat = re.compile(r"(?<![\w/.-])((?:[\w.-]+/)*)" + re.escape(old.name) + r"(?![\w.-])")
    old.rename(new)
    for f in ROOT.rglob("*"):
        if not f.is_file() or f.suffix not in TEXT or {"node_modules", ".git"} & set(f.parts):
            continue
        try:
            text = f.read_text()
        except (UnicodeDecodeError, OSError):
            continue
        if old.name not in text:
            continue
        here = f.parent.resolve()
        def sub(m):
            pre = m.group(1)
            for base in (here, ROOT.resolve()):
                if (base / pre / old.name).resolve() == old:
                    rel = os.path.relpath(new, base)
                    return rel if pre or base == ROOT.resolve() else os.path.relpath(new, here)
            return m.group(0)
        out = pat.sub(sub, text)
        if out != text:
            f.write_text(out)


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
        if not any(x.endswith("-ask.md") for x in names):
            raise NoteError(f"note {n} is not an ask; research of your own takes a new number")
        if any(x.endswith("-answer.md") for x in names):
            raise NoteError(f"ask {n} already has an answer: {names}")
    else:
        n = counter(idx)
        if n in used:
            raise NoteError(f"note {n} exists although the index says it is free: {used[n]}")
    path = THEORY / filename(n)
    path.parent.mkdir(parents=True, exist_ok=True)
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


KINDS = {"research": "Claude's research", "ask": "Open ask", "review": "Review", "reference": "Reference"}


def cell(x):
    return str(x).replace("|", "\\|").replace("\n", " ")


def new(slug, title, kind, section, governs, resolves=None):
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        raise NoteError("a slug is lower-case letters, digits and hyphens")
    today = datetime.date.today().isoformat()
    if resolves is not None:
        fname = lambda n: f"archive/{n}-{slug}-answer.md"
        row = lambda n: f"| [{n} answer]({fname(n)}) | Answer | In progress | {cell(governs)} |"
        status = f"the researchers' answer to [ask {resolves}]({{ask}}) (posted {today})"
    else:
        suffix = "-ask" if kind == "ask" else ""
        fname = lambda n: f"{n}-{slug}{suffix}.md"
        row = lambda n: f"| [{n}]({fname(n)}) | {KINDS[kind]} | {'Open' if kind == 'ask' else 'In progress'} | {cell(governs)} |"
        status = f"{kind} (Claude, {today}); {'open' if kind == 'ask' else 'in progress'}"
    n, path = allocate(fname, row, section, resolves)
    if resolves is not None:
        ask = next(x for x in numbered()[n] if x.endswith("-ask.md"))
        if not ask.startswith("archive/"):
            move(THEORY / ask, THEORY / "archive" / ask)
            ask = "archive/" + ask
        status = status.format(ask=pathlib.Path(ask).name)
    path.write_text(f"# {n}. {title}\n\n**Status:** {status}. Governs: {governs}. Update this line and the index row "
                    f"when it becomes a rule (CLAUDE.md, \"How to settle an open question\" step 4).\n\n"
                    f"**The question.**\n\n## 1.\n")
    print(f"wrote {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path} and its index row")
    return n, path


def main(argv):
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
