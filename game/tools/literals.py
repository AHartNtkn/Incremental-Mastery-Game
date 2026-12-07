#!/usr/bin/env python3
"""Refuse numeric literals typed into the game's core modules (CLAUDE.md "Values come only from agreed constraints"; decision "Research
certificates and game constants are written by stages").

    python3 procedure/pipeline.py run game literals     # the gate; also run by tools/constants.py

Every number a rule or a choice determines lives in src/core/constants.generated.ts, written by the
constants stage from constants.inputs.json. Any other numeric literal in a core module (and in
src/content/schema.ts, which holds the stub's durations) must be listed in literals.allow.json with
the file, the literal, how many times it may occur, and why it is not a constant (an identity, a
unit conversion, a float tolerance, a coefficient of a proved bound in the function that implements
it). A literal that is not listed, or that occurs more often than listed, is refused: put the value
in constants.inputs.json (sourced or provisional) or derive it in tools/constants.py. An allowlist
entry that no longer matches anything is refused too, so the list cannot grow stale.

Literals in comments and strings are ignored; tests and the generated file are not scanned.

Why this check exists ("Adding a step to the work", CLAUDE.md):
  1. Failure: numbers were typed into the game's core modules instead of computed (2026-11-26).
  2. Why it isn't prevented instead: the constants stage computes every constant, but nothing
     stops a thread typing a number directly into a core module.
  3. Cost: under a second per run, against constants that silently stop following their rules.
  4. Removal test: removed if its next 20 refusals include no real hand-typed constant.
"""
import collections, json, pathlib, re, sys

GAME = pathlib.Path(__file__).resolve().parents[1]
ALLOW = GAME / "literals.allow.json"
SCANNED = ["src/core/*.ts", "src/content/schema.ts"]
SKIP = re.compile(r"(\.test\.ts|constants\.generated\.ts)$")
NUM = re.compile(r"(?<![\w.$])(\d[\d_]*(?:\.\d+)?(?:[eE][-+]?\d+)?|\.\d+(?:[eE][-+]?\d+)?)(?![\w])")


def code_only(src):
    """The source with comments and string contents blanked (template literal text included)."""
    out, i, n = [], 0, len(src)
    while i < n:
        if src.startswith("//", i):
            j = src.find("\n", i); i = n if j < 0 else j; continue
        if src.startswith("/*", i):
            j = src.find("*/", i + 2); i = n if j < 0 else j + 2; continue
        c = src[i]
        if c in "'\"`":
            j = i + 1
            while j < n and src[j] != c:
                if c == "`" and src.startswith("${", j):  # scan the interpolation as code
                    depth, k = 1, j + 2
                    while k < n and depth:
                        depth += {"{": 1, "}": -1}.get(src[k], 0); k += 1
                    out.append(" " + src[j + 2:k - 1] + " "); j = k; continue
                j += 2 if src[j] == "\\" else 1
            out.append(" "); i = j + 1; continue
        out.append(c); i += 1
    return "".join(out)


def found():
    files = sorted({p for pat in SCANNED for p in GAME.glob(pat) if not SKIP.search(p.name)})
    return {p.relative_to(GAME).as_posix(): collections.Counter(NUM.findall(code_only(p.read_text()))) for p in files}


def problems(seen, allow):
    out, used = [], set()
    for e in allow:
        if not e.get("reason"):
            out.append(f"literals.allow.json: {e.get('file')} {e.get('literal')}: an entry needs a reason")
    for f, counts in seen.items():
        for lit, n in sorted(counts.items()):
            ok = [e for e in allow if e["literal"] == lit and e["file"] in (f, "*")]
            used.update(id(e) for e in ok)
            if any(e["file"] == "*" for e in ok):
                continue
            cap = sum(e["count"] for e in ok)
            if n > cap:
                out.append(f"{f}: literal {lit} occurs {n} time(s), {cap} allowed. Put the value in "
                           f"game/constants.inputs.json (sourced, or provisional with its README choice) or "
                           f"derive it in game/tools/constants.py, and import it from constants.generated.ts")
    for e in allow:
        if e["file"] != "*" and seen.get(e["file"], {}).get(e["literal"], 0) < e["count"]:
            out.append(f"literals.allow.json: {e['file']} {e['literal']} allows {e['count']} but "
                       f"{seen.get(e['file'], {}).get(e['literal'], 0)} occur: lower or remove the entry")
    return out


def main():
    bad = problems(found(), json.loads(ALLOW.read_text())["allow"])
    if bad:
        sys.exit("game/literals: refused\n  " + "\n  ".join(bad))
    print("game/literals: every numeric literal in the core modules is a generated constant or allowed with a reason")


if __name__ == "__main__":
    main()
