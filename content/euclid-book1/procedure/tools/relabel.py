"""Relabelling a stored problem's points (note 139 §2), shared by tools/instances.py, which renames
every stored problem but the sampled ones, and tools/translate.py, which reads a renamed problem with its
family renamed the same way.

A pool varies the figure, not the letters, so every stored problem of a family named its points alike, and
a copy of the worked example's gestures, its cards dropped on the same letters, passed them (note 139
Rule 1; G4). Exam problems letter the same configuration
differently, so the renaming is in the domain. The renaming keeps the letters' order: every name the
productions write in a canonical order (a side's ends, a triangle's corners, a figure's starting corner)
stays canonical, so the renamed worked solutions are the solver's, renamed; tools/instances.py replays
each by the bank's checks.
"""
import json
import re

TARGETS = [c for c in "ABCDEFGHJKLMNOPQSTUVWXYZ"]   # not I (read as the numeral, "I.47") nor R (a right angle)
_RUN = re.compile(r"(?<![A-Z0-9.'_])[A-Z]+(?![a-z0-9A-Z:]|\.\d)")   # not a kind ("S:AB", the square on AB)
KEEP_KEYS = {"rule", "method", "case", "pick", "id", "kind"}


def points_of(x, out):
    """Every letter that names a point in a problem's givens or worked solutions: in a point's record, and
    in every run of capitals `rename` would rename (a point the figure only names, a fact's corners)."""
    def text(t):
        for r in _RUN.finditer(t):
            out.update(r.group(0))

    def walk(v, plan=False):
        if isinstance(v, dict):
            p = v.get("rule") == "plan"
            for k, w in v.items():
                if k in KEEP_KEYS or (p and k in ("result", "options")):
                    continue
                if k[:1].isupper() or any(c.isupper() for c in k):
                    text(k)
                walk(w)
        elif isinstance(v, list):
            for w in v:
                walk(w)
        elif isinstance(v, str):
            text(v)

    walk(x)
    return out


FIXED = ("I", "R")   # a point named I or R keeps its name (the numeral, a right angle), and nothing is renamed to it


def renaming(names, rng, taken):
    """An order-keeping renaming of `names` into TARGETS, a point named I or R keeping its name, not the
    identity and not one in `taken`; None where there is none."""
    ns = sorted(names)
    if any(len(n) != 1 or not n.isupper() for n in ns):
        return None
    fixed = [n for n in ns if n in FIXED]
    # the names between consecutive fixed letters go to targets between them, in order
    bounds = ["@"] + fixed + ["["]          # "@" < "A", "Z" < "["
    for _ in range(200):
        to = {}
        for lo, hi in zip(bounds, bounds[1:]):
            part = [n for n in ns if lo < n < hi and n not in FIXED]
            room = [c for c in TARGETS if lo < c < hi]
            if len(part) > len(room):
                return None
            to.update(zip(part, sorted(rng.sample(room, len(part)))))
        to.update({n: n for n in fixed})
        m = {n: to[n] for n in ns}
        key = json.dumps(m, sort_keys=True)
        if any(a != b for a, b in m.items()) and key not in taken:
            taken.add(key)
            return m
    return None


def rename_text(s, m):
    """A string with each run of capitals that names points renamed letter by letter (a rule's name, a
    numeral and an option's id are not point names: "I.47", "c.I3" are left)."""
    return _RUN.sub(lambda r: "".join(m[c] for c in r.group(0)) if all(c in m for c in r.group(0)) else r.group(0), s)


def rename(x, m, key=None, decision=False):
    if isinstance(x, dict):
        # a method choice's options are ids the record's option_faces name (a recognition's are its words)
        plan = x.get("rule") == "plan"
        return {rename_text(k, m) if k[:1].isupper() or (k[:1].islower() and any(c.isupper() for c in k) and k not in KEEP_KEYS) else k:
                (v if k in KEEP_KEYS or (plan and k in ("result", "options")) else rename(v, m, k)) for k, v in x.items()}
    if isinstance(x, list):
        return [rename(v, m, key) for v in x]
    if isinstance(x, str):
        return rename_text(x, m)
    return x


FAMILY_KEEP = {"id", "kind", "palette", "checker", "params", "method"}


def rename_family(fam, m):
    """A family's record as a problem renamed by m reads it: its statement, hypotheses, goal and figure."""
    return {k: (v if k in FAMILY_KEEP else rename(v, m, k)) for k, v in fam.items()}
