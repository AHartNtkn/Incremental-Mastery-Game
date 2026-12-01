#!/usr/bin/env python3
"""Decisions: the one writer of docs/decisions.md entries and of the banners they put on what they
supersede (sweep item T6; CLAUDE.md "Repo conventions"; rule 13's licences cite these headings; W7).

    python3 procedure/decide.py add --title '<what was decided>' --who '<who decided, and on what>' \\
        --what '<Markdown>' | --what-file <file.md>   --why '<Markdown>' | --why-file <file.md> \\
        [--governs '<what it governs>'] [--licenses '<path or glob>' ...] [--supersedes '<path>[#<heading>]' ...]

`add` writes one entry at the end of docs/decisions.md in one heading format,
"## YYYY-MM-DD. <title>", with **Who:**, **What.**, **Why.**, and optionally **Governs:** and
**Supersedes:**, and **Licenses:** (the kernel files the entry licenses: a commit that changes a kernel
file adds such an entry, or cites one with 'Licensed-by: <heading>' in its message; note 115 R7). For each superseded target it puts a banner under the named heading (or under the
file's title when no heading is named) that points back to the entry, in the same run, so the old
text and the new one are never both live. It refuses a title already used, a target that does not
exist, and a heading the target does not have.

The author writes the judgments (what, why); the tool writes the form. The edit guard refuses adding,
changing or removing a decisions.md heading any other way; procedure/verify.py reports a Supersedes
target without its banner. Existing headings stay as they are: licences cite them.
"""
import argparse, datetime, os, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DECISIONS = ROOT / "docs" / "decisions.md"
sys.path.insert(0, str(ROOT / "procedure"))


class DecideError(Exception):
    pass


def banner(heading):
    import verify as V
    return V.banner(heading)          # one definition of the banner, shared with the verifier


def slug(heading):
    """GitHub's anchor for a heading."""
    s = re.sub(r"[^\w\- ]", "", heading.lower())
    return s.replace(" ", "-")


def place_banner(target, heading, date, decisions=None):
    """Insert the banner under target's heading (path#heading) or under its title."""
    decisions = decisions or DECISIONS
    path, _, anchor = target.partition("#")
    f = (ROOT / path) if not pathlib.Path(path).is_absolute() else pathlib.Path(path)
    if not f.is_file():
        raise DecideError(f"--supersedes {target}: no such file")
    lines = f.read_text().split("\n")
    if anchor:
        at = next((i for i, l in enumerate(lines) if re.fullmatch(r"#+\s+" + re.escape(anchor.strip()) + r"\s*", l)), None)
        if at is None:
            raise DecideError(f"--supersedes {target}: {path} has no heading '{anchor}'")
    else:
        at = next((i for i, l in enumerate(lines) if l.startswith("# ")), None)
        if at is None:
            raise DecideError(f"--supersedes {target}: {path} has no '# ' title; name a heading with #")
    link = os.path.relpath(decisions, f.parent).replace(os.sep, "/")
    line = f"> {banner(heading)}({link}#{slug(heading)}) ({date}). The text below no longer applies; follow the pointer."
    lines[at + 1:at + 1] = ["", line]
    f.write_text("\n".join(lines))


def add(title, who, what, why, governs=None, supersedes=(), date=None, decisions=None, licenses=()):
    decisions = decisions or DECISIONS
    date = date or datetime.date.today().isoformat()
    for name, v in (("title", title), ("who", who), ("what", what), ("why", why)):
        if not (v or "").strip():
            raise DecideError(f"--{name} is empty")
    if "\n" in title:
        raise DecideError("--title is one line")
    import verify
    vague = [g for g in licenses if not verify.names_files(g)]
    if vague:
        raise DecideError(f"--licenses {vague}: a licence names files (a path, or a glob in a fixed folder with an extension, "
                          f"such as procedure/*.py), not a whole tree")
    heading = f"{date}. {title.strip()}"
    text = decisions.read_text()
    if heading in {m.strip() for m in re.findall(r"^##\s+(.+)$", text, re.M)}:
        raise DecideError(f"an entry '{heading}' exists; a later decision gets its own title")
    for t in supersedes:                       # refuse before writing anything
        p, _, a = t.partition("#")
        if not (ROOT / p).is_file():
            raise DecideError(f"--supersedes {t}: no such file")
        if a and not re.search(r"^#+\s+" + re.escape(a.strip()) + r"\s*$", (ROOT / p).read_text(), re.M):
            raise DecideError(f"--supersedes {t}: {p} has no heading '{a}'")
    body = [f"## {heading}", "", f"**Who:** {who.strip()}", "", f"**What.** {what.strip()}", "", f"**Why.** {why.strip()}"]
    if governs:
        body += ["", f"**Governs:** {governs.strip()}"]
    if supersedes:
        body += ["", "**Supersedes:** " + ", ".join(f"`{t}`" for t in supersedes)]
    if licenses:
        body += ["", "**Licenses:** " + ", ".join(f"`{t}`" for t in licenses)]
    decisions.write_text(text.rstrip("\n") + "\n\n" + "\n".join(body) + "\n")
    for t in supersedes:
        place_banner(t, heading, date, decisions)
    print(f"docs/decisions.md: added '## {heading}'" + (f"; banners in {list(supersedes)}" if supersedes else ""))
    print(f"cite it in a later commit message as: Licensed-by: {heading}")
    return heading


def main(argv):
    import verify
    verify.install_hooks()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("--title", required=True); a.add_argument("--who", required=True)
    for f in ("what", "why"):
        g = a.add_mutually_exclusive_group(required=True)
        g.add_argument(f"--{f}"); g.add_argument(f"--{f}-file")
    a.add_argument("--governs"); a.add_argument("--supersedes", action="append", default=[])
    a.add_argument("--licenses", action="append", default=[], help="a kernel file (or glob) this entry licenses changing")
    o = ap.parse_args(argv)
    what = o.what if o.what is not None else pathlib.Path(o.what_file).read_text()
    why = o.why if o.why is not None else pathlib.Path(o.why_file).read_text()
    try:
        add(o.title, o.who, what, why, o.governs, o.supersedes, licenses=o.licenses)
    except DecideError as e:
        sys.exit(f"decide: {e}")


if __name__ == "__main__":
    main(sys.argv[1:])
