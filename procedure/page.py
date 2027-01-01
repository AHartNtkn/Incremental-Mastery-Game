"""Programs as procedure/formal-definition.md defines them, in a short notation, and how to solve problems with them.

What stands on the page are statements, such as 478 + 967 = 1445 or "gcd 12 , 18 = 6", with _ at both ends. A statement can stand
anywhere. One without its answer, such as "478 + 967 =", asks for it, and whoever needs the answer looks for the statement, wherever
it is. So a skill can be called from anywhere, as often as it is needed, and one answer serves everyone who asks for it.

    to lcm X Y
      gcd X Y = G
      X / G = Q , 0
      Q * Y = L
      => L

stands for these rules, one for each choice of numbers:
    where "lcm X , Y =" stands: write "gcd X , Y =" anywhere
    where that and "gcd X , Y = G" stand: write "X / G =" anywhere
    where these and "X / G = Q , 0" stand: write "Q * Y =" anywhere
    where all of them and "Q * Y = L" stand: write L behind "lcm X , Y ="

A small letter is one symbol, #n is a number of one or two digits, and a capital is a number of any length. %S is a row of digits that may be empty, $S any row of symbols that may
be empty, and | puts parts one behind the other, so X|x is a number with x as its last digit. "if" and "x = ..." may calculate only
with single symbols and with numbers of one or two digits, as each choice of them is a rule of its own. Of longer rows they may only see what is seen at a glance: how
long they are, whether they are the same, and their first and last symbol. "try" and "pick" let the person choose. A letter in quotes is that letter.

    know a + b = C: a b in 0..9; C = a + b

is a rule for each fact that a person knows by heart.

    columns + X Y = Z

writes X over Y, lined up on the right, with the sign in front of Y and a line in front of the row below, and works from the right, one column at a time. In each, "column + x y k" asks for the digit
below the line and the carry, which is written small above the next column.

No rule depends on where a statement stands, and each rule only draws a right conclusion from what it reads. check() tests the
second for every statement that comes up, against an answer found without the program."""
import ast
import re
from collections import defaultdict, namedtuple

ROWS, COLUMNS = 60, 42            # A4 paper with squares of 5 mm
PLAIN = re.compile(r"[\d.+*/():,^a-cox_-]*|X")      # a row of symbols; any other word is one symbol
SIGNS = {"+", "-", "*", "/", "<>"}
Clause = namedtuple("Clause", "name head lines steps")
# one way to an answer: the steps of the program, the statements it needed and the answer
Way = namedtuple("Way", "answer steps needs")
Block = namedtuple("Block", "sign rows result needs")

GLANCE = {"len": len, "zeros": lambda s: "0" * len(s), "rev": lambda s: s[::-1], "count": lambda s, x: s.count(str(x)),
          "first": lambda s: s[:1], "last": lambda s: s[-1:], "place": lambda s, r: s[r - 1], "pad": lambda s, t: "0" * (len(t) - len(s)), "str": str, "int": int, "max": max, "min": min}


def plain(s):
    """A number without zeros in front"""
    return re.sub(r"^0+(?=\d)", "", s) if re.fullmatch(r"[\d.]+", s) else s


def compiled(text, where):
    """An expression that looks at longer rows only at a glance"""
    tree = ast.parse(text.strip(), mode="eval")
    seen = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            seen |= {id(a) for a in node.args}
        if isinstance(node, ast.Compare) and all(isinstance(o, (ast.Eq, ast.NotEq)) for o in node.ops):
            seen |= {id(a) for a in (node.left, *node.comparators)}
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id[0].isupper() and id(node) not in seen:
            raise SyntaxError(f"{where}: {text} calculates with {node.id}")
    return compile(tree, where, "eval")


def pattern(text):
    """A word or number with variables, as its parts: (kind, name)"""
    out = []
    for p in (text.split("|") if text != "|" else [text]):
        if p[0] in "%$#" and len(p) > 1:
            out.append((p[0], p[1:]))
        elif re.fullmatch(r"[A-Z]", p):
            out.append(("N", p))
        elif re.fullmatch(r"[a-z]", p):
            out.append(("x", p))
        else:
            out.append(("=", p.strip("'")))
    return tuple(out)


FITS = {"%": re.compile(r"\d*"), "$": re.compile(r".*"), "N": re.compile(r"\d*"), "#": re.compile(r"\d{0,2}")}


def match(parts, text, env):
    """Every way to read the text as the pattern"""
    if len(parts) == 1 and parts[0][0] == "x" and parts[0][1] not in env and not PLAIN.fullmatch(text):
        yield {**env, parts[0][1]: text}        # a word is one symbol
        return
    if not parts:
        if not text:
            yield env
        return
    (kind, name), rest = parts[0], parts[1:]
    if kind == "=":
        if text.startswith(name):
            yield from match(rest, text[len(name):], env)
        return
    if name in env:
        s = str(env[name])
        if text.startswith(s):
            yield from match(rest, text[len(s):], env)
        return
    if kind == "x":
        if text:
            yield from match(rest, text[1:], {**env, name: text[0]})
        return
    most = len(FITS[kind].match(text)[0])
    if kind in "N#" and not most:
        return
    for n in ([len(text)] if not rest and most == len(text) else range(kind in "N#", most + 1) if rest else []):
        yield from match(rest, text[n:], {**env, name: text[:n]})


def fill(parts, env):
    out = "".join(name if kind == "=" else str(env[name]) for kind, name in parts)
    return out if any(kind == "$" for kind, _ in parts) else plain(out)


def statement(text):
    """(its word or sign, what stands before and behind it)"""
    w = text.split()
    return (w[1], [w[0], w[2]]) if len(w) == 3 and w[1] in SIGNS else (w[0], w[1:])


class Program:
    def __init__(self, text):
        self.clauses, self.facts, self.names = defaultdict(list), {}, []
        text = re.sub(r"^#.*$", "", text, flags=re.M)
        for block in re.split(r"\n(?=\S)", text):
            if block.startswith("know "):
                self.know(block[5:])
            elif block.startswith("to "):
                self.clause(block[3:])
            elif block.strip():
                raise SyntaxError(block)
        self.memo, self.active = {}, set()

    def know(self, text):
        m = re.match(r"(.*?) = (.*?)(?:: (.*))?$", text.strip())
        word, args = statement(m[1])
        name, parts = f"know {word}", [p.strip() for p in (m[3] or "").split(";") if p.strip()]
        rows = [{}]
        for p in parts:
            if re.match(r"[\w ]+ in ", p):
                names, _, of = p.partition(" in ")
                values = [v for w in of.split() for v in (range(int(w[0]), int(w[3:]) + 1) if ".." in w else [w])]
                for n in names.split():
                    rows = [{**r, n: v} for r in rows for v in values]
            elif p.startswith("if "):
                rows = [r for r in rows if eval(p[3:], GLANCE, r)]
            else:
                n, _, v = p.partition(" = ")
                rows = [{**r, n: eval(v, GLANCE, r)} for r in rows]
        for r in rows:
            key = (word, *(r.get(a, a) if len(a) == 1 else a for a in map(str, args)))
            key = tuple(map(str, key))
            self.facts[key] = (name, tuple(str(r.get(a, a)) for a in m[2].split(" , ")))
        if name not in self.names:
            self.names.append(name)

    def clause(self, text):
        head, *lines = [t.strip() for t in text.strip().split("\n")]
        head, _, name = head.partition(" : ")
        word, args = statement(head)
        out, steps, so_far = [], [], head
        for line in lines:
            if line.startswith("if "):
                out.append(("if", compiled(line[3:], text), None))
            elif line.startswith("try "):
                n, _, of = line[4:].partition(" in ")
                out.append(("try", n, [str(v) for w in of.split() for v in (range(int(w[0]), int(w[3]) + 1) if ".." in w else [w])]))
            elif line.startswith("pick "):
                n, _, of = line[5:].partition(" from ")
                out.append(("pick", n, of.split()))
            elif line.startswith("=> "):
                out.append(("so", tuple(pattern(a) for a in line[3:].split(" , ")), None))
            elif re.match(r"[a-zA-Z] = ", line) and not line.startswith("? "):
                out.append(("is", line[0], compiled(line[4:], text)))
            else:
                ask, _, get = line.partition(" = ")
                w, a = statement(ask)
                out.append(("columns" if w == "columns" else "need", (a[0], *map(pattern, a[1:])) if w == "columns" else (w, *map(pattern, a)),
                            tuple(pattern(g) for g in get.split(" , "))))
            so_far += "\n" + line
            # the same beginning in two clauses is the same rules
            if out[-1][0] in ("need", "columns", "so"):
                steps.append(so_far if out[-1][0] != "so" or "\n" in so_far else so_far)
        if out[-1][0] != "so":
            raise SyntaxError(text)
        name = name or word
        n = sum(c.rpartition(".")[0] == name for c in self.names) + 1
        self.clauses[word].append(Clause(f"{name}.{n}", tuple(map(pattern, args)), out, steps))
        self.names.append(f"{name}.{n}")

    # solving ---------------------------------------------------------------------

    def ways(self, ask, facts=True):
        """Every way to answer the statement, each need in turn answered in every way, but counted once"""
        if ask in self.memo:
            return self.memo[ask]
        if ask in self.active:
            return []                   # it would need itself
        self.active.add(ask)
        found = {}
        if ask in self.facts:
            name, answer = self.facts[ask]
            found[name] = Way(answer, (name,), ())
        for c in self.clauses.get(ask[0], ()):
            if len(c.head) != len(ask) - 1:
                continue
            envs = [({}, ())]
            for p, a in zip(c.head, ask[1:]):
                envs = [(e, ()) for env, _ in envs for e in match(p, a, env)]
            for env, needs in envs:
                for answer, needs in self.follow(c.lines, env, needs):
                    found.setdefault((c.name, needs), Way(answer, tuple(c.steps), needs))
        self.active.discard(ask)
        out = list(found.values())
        if out or not self.active:
            self.memo[ask] = out
        return out

    def answer(self, ask):
        """The answer of a statement, or None"""
        ways = self.ways(ask)
        if len({w.answer for w in ways}) > 1:
            raise ValueError(f"{ask} has more than one answer: {[(w.steps[-1], w.answer) for w in ways]}")
        return ways[0].answer if ways else None

    def follow(self, lines, env, needs):
        if not lines:
            return
        (kind, what, how), rest = lines[0], lines[1:]
        seen = {n: int(v) if n.islower() and isinstance(v, str) and v.isdigit() else v for n, v in env.items()}
        if kind == "if":
            if eval(what, GLANCE, seen):
                yield from self.follow(rest, env, needs)
        elif kind == "is":
            yield from self.follow(rest, {**env, what: str(eval(how, GLANCE, seen))}, needs)
        elif kind == "try":
            for v in how:
                yield from self.follow(rest, {**env, what: v}, needs)
        elif kind == "pick":
            for v in dict.fromkeys(how):
                yield from self.follow(rest, {**env, what: env[v]}, needs)
        elif kind == "so":
            yield tuple(fill(p, env) for p in what), needs
        else:
            if kind == "columns":
                ask = self.columns(what[0], *(fill(p, env) for p in what[1:]))
                got = ask and (ask.result,)
            else:
                ask = (what[0], *(fill(p, env) for p in what[1:]))
                got = self.answer(ask)
            if got and len(got) == len(how):
                envs = [env]
                for p, a in zip(how, got):
                    envs = [e for env in envs for e in match(p, a, env)]
                for e in envs:
                    yield from self.follow(rest, e, (*needs, ask))

    def columns(self, sign, x, y):
        n = max(len(x), len(y)) + (sign != "-")
        carry, below, asks = "0", "", []
        for i in range(1, n + 1):
            a = x[-i] if i <= len(x) else "_"
            b = y[-1] if sign == "*" else y[-i] if i <= len(y) else "_"
            ask = (f"column{sign}", a, b, carry)
            got = self.answer(ask)
            if not got:
                return None
            asks.append(ask)
            below, carry = got[0] + below, got[1]
        return Block(sign, (x, y), plain(below.lstrip("_")), tuple(asks)) if carry == "0" else None


# the page --------------------------------------------------------------------------

def size(item, answer=()):
    """How many rows and columns a statement or a block takes, with its _ on both sides"""
    if isinstance(item, Block):
        return 4, max(len(item.rows[0]), len(item.rows[1]), len(item.result)) + 2 + (item.sign != "-")
    if item[0].startswith("column"):
        return 0, 0
    long = lambda args: sum(len(a) if PLAIN.fullmatch(a) else 1 for a in args) + max(0, len(args) - 1)
    return 1, (long(item[1:]) if item[0] in SIGNS else 1 + long(item[1:])) + 1 + long(answer) + 2


def cells(item, answer=None):
    """The cells of a statement or a block, counted from its first row and column. Without an answer: as it is written first."""
    if isinstance(item, Block):
        h, w = size(item)
        x, y = ("_" * (w - 2 - len(n)) + n for n in item.rows)
        rows = {1: ["_", *x, "_"], 2: [item.sign, *y, "_"], 3: ["line", *("_" * (w - 2 - len(item.result)) + item.result if answer else ""), *([] if answer else [None] * (w - 2)), "_"]}
    else:
        def symbols(args):
            return [c for i, a in enumerate(args) for c in ([","] if i else []) + (list(a) if PLAIN.fullmatch(a) else [a])]
        ask = [*symbols(item[1:2]), item[0], *symbols(item[2:])] if item[0] in SIGNS else [item[0], *symbols(item[1:])]
        rows = {0: ["_", *ask, "=", *([*symbols(answer), "_"] if answer else [])]}
    return {(r, c): s for r, row in rows.items() for c, s in enumerate(row) if s is not None}


def statements(page):
    """What can be read on a page: the text of each statement with an answer, and (sign, X, Y, Z) for each block"""
    def along(r, c):
        while (r, c) in page:
            yield page[r, c]
            c += 1
    for (r, c), s in page.items():
        if s == "_":
            row = list(along(r, c + 1))
            if "_" in row and "=" in row[:row.index("_")]:
                text = row[:row.index("_")]
                answer = text[text.index("=") + 1:]
                if answer and answer[0] not in SIGNS | {"line"}:      # no answer begins like that, so no rule reads it
                    yield " ".join(text)
        if s == "line":
            rows = [list(along(r - i, c)) for i in (2, 1, 0)]
            for end in range(2, min(map(len, rows))):
                inner = ["".join(x[1:end]) for x in rows]
                if all(re.fullmatch(r"_*[\d.]+", x) for x in inner) and rows[0][0] == "_" and rows[1][0] in SIGNS and all(x[end] == "_" for x in rows):
                    yield (rows[1][0], *(x.lstrip("_") for x in inner[:2]), plain(inner[2].lstrip("_")))


def work(program, ask, memo):
    """What stands on the page when the statement is answered in the way that takes the least room: {item: its answer}"""
    def go(ask):
        if ask in memo:
            return memo[ask]
        memo[ask] = None                # it can't need itself
        best = None
        for w in program.ways(ask):
            if (got := all_of(w.needs)) is not None:
                got = {**got, ask: w.answer}
                if best is None or room(got) < room(best):
                    best = got
        memo[ask] = best
        if best is None:
            del memo[ask]
        return best

    def all_of(needs):
        out = {}
        for n in needs:
            part = all_of(n.needs) if isinstance(n, Block) else go(n)
            if part is None:
                return None
            out |= part
            if isinstance(n, Block):
                out[n] = (n.result,)
        return out
    return go(ask)


def room(items):
    return sum(r * c for r, c in (size(i, a) for i, a in items.items()))


def place(items, rows=ROWS, columns=COLUMNS):
    """Put each item in the first place where nothing else stands: {item: (row, column)}, or None if there is no room. The _ at
    the end of one may be the _ at the beginning of the next."""
    page, out = {}, {}
    for item, answer in sorted(items.items(), key=lambda x: -size(*x)[0]):
        h, w = size(item, answer)
        if not h:
            continue
        new = cells(item, answer)
        if isinstance(item, Block):
            new |= {(0, c): "carry" for c in range(w)}        # kept free for the carries
        spot = next(((r, c) for r in range(rows - h + 1) for c in range(columns - w + 1)
                     if all(page.get((r + i, c + j), s) == s != "carry" or (r + i, c + j) not in page for (i, j), s in new.items())), None)
        if spot is None:
            return None
        out[item] = spot
        page |= {(spot[0] + i, spot[1] + j): s for (i, j), s in new.items()}
    return out
