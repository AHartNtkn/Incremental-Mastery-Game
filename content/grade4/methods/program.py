"""The program for all tasks of math up to 4th grade, as families of rules. procedure/rules.py says how to read them."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "procedure"))
from rules import DIGITS as D, HALF, PLACES, Book  # noqa: E402

N, B, S = D[1:], D + "_", "<=>"                # digits that aren't 0, digits and the blank, signs that compare
P = Book()
op, rule, call, part = P.op, P.rule, P.call, P.part
v = lambda x: x if type(x) is int else 0       # a blank counts as 0


def blank_on(row, where="", **names):
    """Everything to the left of a blank is blank"""
    rule("blank on", f"{row}.c:'_' {where} => {row}.c+1:'_'", **names)


def tidy(raw, out, where="", **names):
    """Zeros in front are left away"""
    rule("zeros in front", f"{raw}.top-1:x {where} => {out}.top:'_'", x=B, **names)
    rule("zeros in front", f"{out}.c+1:'_' {raw}.c:x {where} => {out}.c:'_'", x="0_", places="c > 0", **names)
    rule("zeros in front", f"{out}.1:'_' {raw}.0:0 {where} => {out}.0:0", **names)
    rule("zeros in front", f"{out}.c+1:'_' {raw}.c:x {where} => {out}.c:x", x=N, **names)
    rule("zeros in front", f"{out}.c+1:y {raw}.c:x {where} => {out}.c:x", x=D, y=D, **names)


# ==== Facts about digits, worked out: how much is a + b, what is missing from a to c, how much is a times b

op("sumof", "⊕", "A B", "T O U", "Z")                     # T and O: the numbers counted through, U: how many are left
rule("start from the larger", "A.0:a B.0:b => T.top:'_' O.top:a U.top:b", a=D, b=D, when=lambda a, b: a >= b)
rule("put the larger first", "A.0:a B.0:b => T.top:'_' O.top:b U.top:a", a=D, b=D, when=lambda a, b: a < b)
rule("count on", "T.c:t O.c:o U.c:u => T.c-1:s O.c-1:p U.c-1:w", t="_1", o=D, u=N,
     s=lambda t, o, u: 1 if o == 9 else t, p=lambda t, o, u: (o + 1) % 10, w=lambda t, o, u: u - 1)
rule("none are left", "T.c:t O.c:o U.c:0 => Z.1:t Z.0:o", t="_1", o=D)
op("gap", "↦", "A C", "T O U", "Z")
rule("start to count up", "A.0:a => T.top:'_' O.top:a U.top:0", a=D)
rule("count up", "T.c:t O.c:o U.c:u C.1:y C.0:z => T.c-1:s O.c-1:p U.c-1:w", t="_1", o=D, u=D, y="_1", z=D,
     when=lambda t, o, u, y, z: (t, o) != (y, z) and u < 9,
     s=lambda t, o, u, y, z: 1 if o == 9 else t, p=lambda t, o, u, y, z: (o + 1) % 10, w=lambda t, o, u, y, z: u + 1)
rule("that is the number", "T.c:t O.c:o U.c:u C.1:t C.0:o => Z.0:u", t="_1", o=D, u=D)
op("timesof", "⊗", "A B", "C H", "Z")
rule("times 0", "A.0:a B.0:0 => Z.0:0 Z.1:'_'", a=D)
rule("times 1", "A.0:a B.0:1 => Z.0:a Z.1:'_'", a=D)
blank_on("Z")
rule("half as many", "B.0:b => C.0:c C.1:'_'", b="2468", c=lambda b: b // 2)
rule("from one fewer", "B.0:b => C.0:c C.1:'_'", b="3579", c=lambda b: b - 1)
blank_on("C")
call("times fewer", "C.0:c => ", "timesof", "A= C=", "H=", c=N)
call("double it", "B.0:b => ", "add", "H= H=", "Z=", b="2468")
call("one more of them", "B.0:b => ", "add", "H= A=", "Z=", b="3579")

# ==== Adding, column by column. K: what is carried

def adding(X, Y, K, Z):
    rule("add digit by digit", f"{X}.c:x {Y}.c:y {K}.c:0 => {Z}.c:z {K}.c+1:k", x=D, y=D, fact="+", z=lambda x, y: (x + y) % 10, k=lambda x, y: (x + y) // 10)
    rule("carry", f"{X}.c:x {Y}.c:y {K}.c:1 => {Z}.c:z {K}.c+1:k", x=D, y=D, fact="+", z=lambda x, y: (x + y + 1) % 10, k=lambda x, y: (x + y + 1) // 10)
    for a, b in ((X, Y), (Y, X)):
        rule("bring down", f"{a}.c:x {b}.c:'_' {K}.c:0 => {Z}.c:x {K}.c+1:0", x=D)
        rule("bring down with a carry", f"{a}.c:x {b}.c:'_' {K}.c:1 => {Z}.c:z {K}.c+1:k", x=D, z=lambda x: (x + 1) % 10, k=lambda x: (x + 1) // 10)
    rule("end", f"{X}.c:'_' {Y}.c:'_' {K}.c:0 => {Z}.c:'_' {K}.c+1:0")
    rule("end", f"{X}.c:'_' {Y}.c:'_' {K}.c:1 => {Z}.c:1 {K}.c+1:0")


op("add", "+", "X Y", "K", "Z")
rule("start", "X.0:x => K.0:0 Z.top:'_'", x=D)
adding("X", "Y", "K", "Z")
rule("pass the point", "X.c:. Y.c:. K.c:k => Z.c:. K.c+1:k", k="01")

op("addpoint", "⊞", "X Y", "", "Z")
call("point under point", "X.c:. Y.c:. => ", "add", "X= Y=", "Z=")
call("write a 0 behind", "X.c:. Y.e:. => ", "addpoint", "X<0 Y=", "Z=", places="c < e")
call("write a 0 behind", "X.c:. Y.e:. => ", "addpoint", "X= Y<0", "Z=", places="c > e")

# ==== Subtracting, column by column: what goes from the lower digit up to the upper one?

def subtracting(X, Y, K, W, where="", **names):
    """X and Y: rows, each with the place where its number ends. W: the same for the result, where zeros can stand in front"""
    X, Y, W = (f"{row}.c+{k}" for row, k in (X, Y, W))
    rule("subtract digit by digit", f"{X}:x {Y}:y {K}.c:0 {where} => {W}:w {K}.c+1:0", x=D, y=D, fact="gap", when=lambda x, y: y <= x, w=lambda x, y: x - y, **names)
    rule("go up to ten more", f"{X}:x {Y}:y {K}.c:0 {where} => {W}:w {K}.c+1:1", x=D, y=D, fact="gap", when=lambda x, y: y > x, w=lambda x, y: x + 10 - y, **names)
    rule("with one more below", f"{X}:x {Y}:y {K}.c:1 {where} => {W}:w {K}.c+1:k", x=D, y=B, fact="gap",
         w=lambda x, y: (x - v(y) - 1) % 10, k=lambda x, y: int(v(y) + 1 > x), **names)
    rule("bring down", f"{X}:x {Y}:'_' {K}.c:0 {where} => {W}:x {K}.c+1:0", x=D, **names)
    rule("end", f"{X}:'_' {Y}:'_' {K}.c:0 {where} => {W}:'_' {K}.c+1:0", **names)


op("sub", "−", "X Y", "K W", "Z")
rule("start", "X.0:x => K.0:0", x=D)
subtracting(("X", 0), ("Y", 0), "K", ("W", 0))
tidy("W", "Z")

# ==== Comparing, from the left. The sign so far is written below each place

def comparing(X, Y, Z, off=0, places=None):
    """off: how much further left the signs stand"""
    rule("the same so far", f"{Z}.c+{off + 1}:= {X}.c:x {Y}.c:x => {Z}.c+{off}:=", x=B + ".", places=places)
    rule("the first digits that differ", f"{Z}.c+{off + 1}:= {X}.c:x {Y}.c:y => {Z}.c+{off}:s", x=D, y=D, when=lambda x, y: x != y, s=lambda x, y: "<" if x < y else ">", places=places)
    rule("the longer number is larger", f"{Z}.c+{off + 1}:= {X}.c:x {Y}.c:y => {Z}.c+{off}:s", x=B, y=B, when=lambda x, y: (x == "_") != (y == "_"), s=lambda x, y: "<" if x == "_" else ">", places=places)
    rule("that settles it", f"{Z}.c+{off + 1}:s {X}.c:x => {Z}.c+{off}:s", s="<>", x=B + ".", places=places)


op("compare", "≶", "X Y", "", "Z")
rule("start", "X.0:x => Z.top:=", x=D)
comparing("X", "Y", "Z")
op("comparepoint", "≷", "X Y", "", "Z")
call("point under point", "X.c:. Y.c:. => ", "compare", "X= Y=", "Z.0")
call("write a 0 behind", "X.c:. Y.e:. => ", "comparepoint", "X<0 Y=", "Z.0", places="c < e")
call("write a 0 behind", "X.c:. Y.e:. => ", "comparepoint", "X= Y<0", "Z.0", places="c > e")

# ==== Multiplying by one digit. T and O: the two digits of each product, K: what is carried

op("times", "×", "X Y", "T O K", "Z")
rule("nothing", "Y.0:0 X.c:x => Z.c:z", x=B, places="c > 0", z=lambda x: "_")
rule("nothing", "Y.0:0 X.0:x => Z.0:0", x=D)
rule("start", "X.0:x Y.0:y => K.0:0 Z.top:'_'", x=D, y=N)


def multiplying(X, Y, T, O, K, Z, places=None):
    """T can be a row and how much further left it is written there"""
    rule("multiply each digit", f"{X}.c:x {Y}.0:y => {T}:t {O}.c:o", x=D, y=N, fact="*", t=lambda x, y: x * y // 10, o=lambda x, y: x * y % 10, places=places)
    rule("write the product", f"{T}:t {O}.c:o {K}.c:0 => {Z}.c:o {K}.c+1:t", t=D, o=D, places=places)
    rule("carry while multiplying", f"{T}:t {O}.c:o {K}.c:k => {Z}.c:z {K}.c+1:m", t=D[:9], o=D, k=N[:8], fact="+", z=lambda t, o, k: (o + k) % 10, m=lambda t, o, k: t + (o + k) // 10, places=places)
    rule("end", f"{X}.c:'_' {K}.c:0 => {Z}.c:'_' {K}.c+1:0", places=places)
    rule("bring down what is carried", f"{X}.c:'_' {K}.c:k => {Z}.c:k {K}.c+1:0", k=N, places=places)


multiplying("X", "Y", "T.c", "O", "K", "Z")

op("mult", "✕", "X Y", "A B K", "Z")                     # h0: m if both have more than one digit
call("multiply by one digit", "Y.1:'_' => ", "times", "X= Y=", "Z=")
call("the longer number on top", "X.1:'_' Y.1:y => ", "times", "Y= X=", "Z=", y=D)
rule("one line for each digit", "X.1:x Y.1:y => h0:m", x=D, y=D)
call("by the other digits", "h0:m Y.2:y => B.0:0", "mult", "X= Y>", "B<", y=D)
call("by the other digits", "h0:m Y.2:'_' => B.0:0", "times", "X= Y.1", "B<")
rule("multiply by tens", "h0:m Y.0:0 B.c:b => Z.c:b", b=B)
call("by the last digit", "h0:m Y.0:z => ", "times", "X= Y.0", "A=", z=N)
rule("add the lines", "h0:m Y.0:z => K.0:0 Z.top:'_'", z=N)
with part("adding", "add the lines"):
    adding("B", "A", "K", "Z")


def product(name, here, X, Y, out, short=("", ""), **names):
    """Multiply, with a number of one digit below. short: what shows that X or Y has one digit, as the square where a second would stand"""
    x, y = short
    call(name, f"{here} {y}:'_' => ", "times", f"{X} {Y}", out, **names)
    call(name, f"{here} {x}:'_' {y}:b => ", "times", f"{Y} {X}", out, b=D, **names)
    call(name, f"{here} {x}:a {y}:b => ", "mult", f"{X} {Y}", out, a=D, b=D, **names)

# ==== Dividing. How: by one digit 1, by 10, 100 or 1000 z, by another longer number l

op("div", "÷", "X Y", "P T O W", "Q R")
rule("divide by one digit", "Y.1:'_' Y.0:y X.top-1:x => h1:1 P.top:0 Q.top:'_'", y=N, x=B)
# Y is 1 with zeros behind it, or not: z stands below every 0 that has only zeros behind it
rule("zeros at the end", "Y.0:0 Y.1:y => O.0:z", y=D)
rule("zeros at the end", "Y.c+1:0 O.c:z => O.c+1:z")
rule("by 10, 100 or 1000", "O.c:z Y.c+1:1 Y.c+2:'_' => h1:z")
rule("by a longer number", "Y.1:y Y.0:x => h1:l", y=D, x=N)
rule("by a longer number", "O.c:z Y.c+1:y => h1:l", y=N[1:])
rule("by a longer number", "O.c:z Y.c+1:1 Y.c+2:y => h1:l", y=D)



def short_division(here, divisor, X, end, ys, all_places=None, inside="c > 0"):
    """From the left: P is what is left so far, T and O the product, Q the answer. The number ends at the place `end`."""
    rule("nothing yet", f"{here} {X}.c:'_' P.c+1:0 => P.c:0 Q.c:'_'", places=all_places, **(dict(y=ys) if ":y" in here else {}))
    rule("how many times it goes", f"{here} P.c+1:r {X}.c:x {divisor} => Q.c:q T.c:t O.c:o", r=D[:9], x=D, y=ys, fact="*", when=lambda r, x, y: r < y <= 10 * r + x,
         q=lambda r, x, y: (10 * r + x) // y, t=lambda r, x, y: (10 * r + x) // y * y // 10, o=lambda r, x, y: (10 * r + x) // y * y % 10, places=all_places)
    rule("what is left", f"{here} P.c+1:r {X}.c:x T.c:t O.c:o => P.c:m", r=D[:9], x=D, t=D[:9], o=D, fact="gap", places=all_places,
         when=lambda r, x, t, o, **_: 0 <= 10 * (r - t) + x - o < 9, m=lambda r, x, t, o, **_: 10 * (r - t) + x - o, **(dict(y=ys) if ":y" in here else {}))
    rule("it doesn't go", f"{here} P.c+1:0 {X}.c:x {divisor} => P.c:x", x=D[:9], y=ys, when=lambda x, y: x < y, places=all_places)
    rule("no digit yet", f"{here} P.c+1:0 {X}.c:x {divisor} Q.c+1:'_' => Q.c:'_'", x=D[:9], y=ys, when=lambda x, y: x < y, places=inside)
    rule("a 0 keeps the place", f"{here} P.c+1:0 {X}.c:x {divisor} Q.c+1:q => Q.c:0", x=D[:9], y=ys, q=D, when=lambda x, y, q: x < y, places=all_places)
    rule("it goes 0 times", f"{here} P.{end + 1}:0 {X}.{end}:x {divisor} Q.{end + 1}:'_' => Q.{end}:0", x=D[:9], y=ys, when=lambda x, y: x < y)


short_division("h1:1", "Y.0:y", "X", 0, N)
rule("the last rest", "h1:1 P.0:p => R.0:p", p=D[:9])
rule("the last rest", "h1:1 P.c:p => R.c:'_'", p=D[:9], places="c > 0")

ten = "h1:z Y.k:1"
rule("cut off as many digits as zeros", f"{ten} X.c+k:x => Q.c:x", x=D)
rule("cut off as many digits as zeros", f"{ten} X.c+k:'_' => Q.c:'_'", places="c > 0")
rule("nothing in front of the cut", f"{ten} X.k:'_' => Q.0:0")
rule("what is behind the cut is left", f"{ten} X.c:x => P.c:x", x=B, places="c < k")
rule("what is behind the cut is left", f"{ten} X.c:x => P.c:'_'", x=B, places="c >= k")
blank_on("Q", "h1:z")
tidy("P", "R", "h1:z")

rule("fewer digits", "h1:l X.c:x X.c+1:'_' Y.e:y Y.e+1:'_' => h0:<", x=D, y=N, places="c < e")
rule("as many digits", "h1:l X.c:x X.c+1:'_' Y.c:y Y.c+1:'_' => h0:=", x=N, y=N)
rule("more digits", "h1:l X.c:x X.c+1:'_' Y.e:y Y.e+1:'_' => h0:>", x=N, y=N, places="c > e")
rule("divide by a longer number", "h1:l h0:< X.0:x => Q.0:0 Q.1:'_'", x=D)
blank_on("Q", "h1:l h0:<")
blank_on("Q", "h1:l h0:= h2:0")
rule("all of it is left", "h1:l h0:< X.c:x => R.c:x", x=B)
call("guess from the first digits", "h1:l h0:= => ", "guess", "X= Y=", "h2")
call("try that many", "h1:l h0:= h2:g => ", "try", "X= Y= 'g", "Q= R=", g=N)
rule("it goes 0 times", "h1:l h0:= h2:0 => Q.0:0 Q.1:'_'")
rule("all of it is left", "h1:l h0:= h2:0 X.c:x => R.c:x", x=B)
call("first without the last digit", "h1:l h0:> X.0:x => W.0:x", "div", "X> Y=", "T< W<", x=D)
tidy("W", "P", "h1:l h0:>")
call("guess from the first digits", "h1:l h0:> P.0:x => ", "guess", "P= Y=", "h2", x=D)
rule("it goes 0 times", "h1:l h0:> h2:0 => T.0:0")
rule("all of it is left", "h1:l h0:> h2:0 P.c:x => R.c:x", x=B)
call("try that many", "h1:l h0:> h2:g => ", "try", "P= Y= 'g", "T.0 R=", g=N)
tidy("T", "Q", "h1:l h0:>")

# How many times does the first digit of Y go into what stands above it (x, with w in front)? G: one guess after another, from the left. R: what it
# leaves of x and w, + for 10 or more. T and O: in the first place the guess times the first digit, and then times the second one. C: y if that fits
op("guess", "≟", "N Y", "G R T O C", "Z")                # N is less than ten times Y, which has more than one digit
first = "Y.c+1:'_' Y.c:y N.c+1:w N.c:x"
goes = lambda y, x, w: min(9, (10 * v(w) + v(x)) // y)
guess = dict(y=N, w=B, x=B)
possible = lambda y, w, x, **_: (x == "_") <= (w == "_")
rule("how many times the first digit goes", f"{first} => G.top:g T.top:t O.top:o", when=lambda y, w, x: possible(y, w, x) and goes(y, x, w) > 0, fact="*", g=goes,
     t=lambda y, w, x: goes(y, x, w) * y // 10, o=lambda y, w, x: goes(y, x, w) * y % 10, **guess)
rule("it goes 0 times", f"{first} => Z.0:0", when=lambda y, w, x: possible(y, w, x) and goes(y, x, w) == 0, **guess)
rule("what the guess leaves", "Y.c+1:'_' Y.c:y N.c+1:w N.c:x G.top:g T.top:t O.top:o => G.top-1:g R.top-1:r", y=N, w=B, x=D, g=N, t=D[:9], o=D, fact="gap",
     when=lambda y, w, x, g, t, o: g == goes(y, x, w) and 10 * t + o == g * y, r=lambda y, w, x, g, t, o: min(10, 10 * (v(w) - t) + x - o) if 10 * (v(w) - t) + x - o < 10 else "+")
rule("the guess times the next digit", "Y.c+2:'_' Y.c+1:z Y.c:y G.e:g => T.e:t O.e:o", z=N, y=D, g=N, fact="*", places=f"e < {PLACES - 1}",
     t=lambda z, y, g: g * y // 10, o=lambda z, y, g: g * y % 10)
rule("is enough left for it?", "R.e:r T.e:t => C.e:f", r=D + "+", t=D[:9], when=lambda r, t: r != t, f=lambda r, t: "y" if r == "+" or r > t else "n")
rule("is enough left for it?", "R.e:r T.e:r O.e:o Y.c+2:'_' Y.c+1:z N.c:x => C.e:f", r=D[:9], o=D, z=N, x=D, f=lambda r, o, z, x: "y" if x >= o else "n")
rule("there is", "C.e:y G.e:g => Z.0:g", g=N)
rule("one fewer leaves more", "C.e:n G.e:g R.e:r Y.c+1:'_' Y.c:y => G.e-1:h R.e-1:s", g=N[1:], r=D, y=N, fact="+", h=lambda g, r, y: g - 1, s=lambda g, r, y: r + y if r + y < 10 else "+")
rule("it goes 0 times", "C.e:n G.e:1 => Z.0:0")
# T: the tens of each product in the left half, and the ones in the right one. C: how M compares with N in the left half, and what is carried in the right one
op("try", "?", "N Y G", "T C M", "Q R")                 # N is less than ten times Y
short = f"c < {HALF - 1}"
rule("multiply by the guess", f"G.0:g => C.0:0 M.{HALF - 1}:'_'", g=N)
blank_on("M")
with part("multiplying", "multiply by the guess"):
    multiplying("Y", "G", f"T.c+{HALF}", "T", "C", "M", places=short)
rule("is that too much?", "G.0:g => C.top:=", g=N)
with part("comparing", "is that too much?"):
    comparing("M", "N", "C", HALF, short)
rule("is that too much?", f"C.{HALF}:s => h0:s", s=S)
rule("the guess fits", "h0:s G.c:g => Q.c:g", s="<=", g=B)
call("take it away", "h0:s => ", "sub", "N= M=", "R=", s="<=")
call("try one fewer", "h0:> G.0:g => ", "try", "N= Y= 'e", "Q= R=", g=N[1:], e=lambda g: g - 1)
rule("it goes 0 times", "h0:> G.0:1 => Q.0:0 Q.1:'_'")
blank_on("Q", "h0:> G.0:1")
rule("all of it is left", "h0:> G.0:1 N.c:x => R.c:x", x=B)

# ==== Rounding, where ^ stands under the place to round to, and what a digit is worth

op("round", "≈", "X M", "W U", "Z")
rule("keep the digits", "M.c:'^' X.e:x => W.e:x", x=B, places="e >= c")
rule("write zeros", "M.c:'^' X.e:x => W.e:0", x=D, places="e < c")
rule("round down", "M.c:'^' X.c-1:x W.e:w => Z.e:w", x=D[:5], w=B)
rule("round up", "M.c:'^' X.c-1:x => U.c:1 U.c+1:'_'", x=D[5:])
rule("round up", "M.c:'^' U.c:1 X.e:x => U.e:0", x=D, places="e < c")
blank_on("U")
call("one more", "U.c:1 W.0:0 => ", "add", "W= U=", "Z=")
op("worth", "¤", "X M", "", "Z")
rule("what a digit is worth", "M.c:'^' X.c:x => Z.c:x Z.c+1:'_'", x=N)
rule("write zeros", "M.c:'^' X.c:x X.e:y => Z.e:0", x=N, y=D, places="e < c")
rule("a 0 is worth nothing", "M.c:'^' X.c:0 => Z.0:0 Z.1:'_'")
blank_on("Z")
op("expanded", "Σ", "X", "P0 P1 P2 P3 P4")
for k in range(5):
    rule("write a part for each digit", f"X.{k}:x => P{k}.{k}:x", x=N)
    rule("write zeros", f"P{k}.c+1:x => P{k}.c:0", x=D, places=f"c < {k}")

# ==== Is a number a multiple of a digit?

op("digits", "∑", "X", "T O", "S")
rule("start", "X.0:x => S.top:0", x=D)
rule("no digit there", "S.c+1:0 X.c:'_' => S.c:0")
rule("add up the digits", "S.c+1:s X.c:x => T.c:t O.c:o", s=D, x=D, fact="+", t=lambda s, x: (s + x) // 10, o=lambda s, x: (s + x) % 10)
rule("one digit stays", "T.c:0 O.c:o => S.c:o", o=D)
rule("add the two digits up too", "T.c:1 O.c:o => S.c:s", o=D[:9], s=lambda o: o + 1)
op("multiple", "∣", "X Y", "V R", "A")
yes = lambda true: "y" if true else "n"
rule("multiples of 2", "Y.0:2 X.0:x => A.0:a", x=D, a=lambda x: yes(x % 2 == 0))
rule("multiples of 5", "Y.0:5 X.0:x => A.0:a", x=D, a=lambda x: yes(x % 5 == 0))
call("digits for 3 and 9", "Y.0:y => ", "digits", "X=", "V.0", y="39")
rule("multiples of 3", "Y.0:3 V.0:s => A.0:a", s=D, a=lambda s: yes(s % 3 == 0))
rule("multiples of 9", "Y.0:9 V.0:s => A.0:a", s=D, a=lambda s: yes(s % 9 == 0))
rule("odd, so no multiple of 6", "Y.0:6 X.0:x => A.0:n", x="13579")
call("multiples of 6", "Y.0:6 X.0:x => ", "multiple", "X= '3", "A.0", x="02468")
call("multiples of 4", "Y.0:4 => ", "div", "X:2 Y=", "- R=")
call("multiples of 7 and 8", "Y.0:y => ", "div", "X= Y=", "- R=", y="78")
rule("is anything left?", "R.0:r => A.0:a", r=D, a=lambda r: yes(r == 0))

op("factors", "ƒ", "N", "K A B C M", "T O")              # k stands in place 9 - k. A and B: the digits of its square. T and O: those of its partner
rule("1 and the number itself", "N.1:n N.0:m => K.8:1 T.8:n O.8:m K.7:2", n=B, m=D)
rule("is its square past the number?", "K.c:k => A.c:a B.c:b", k=N[1:], fact="*", a=lambda k: k * k // 10 or "_", b=lambda k: k * k % 10)
with part("comparing", "is its square past the number?", "c"):
    rule("the first digits that differ", "K.c:k A.c:x N.1:y => C.c:s", k=N[1:], x=D, y=D, when=lambda k, x, y: x != y, s=lambda k, x, y: "<" if x < y else ">")
    rule("the longer number is larger", "K.c:k A.c:x N.1:y => C.c:s", k=N[1:], x=B, y=B, when=lambda k, x, y: (x == "_") != (y == "_"), s=lambda k, x, y: "<" if x == "_" else ">")
    rule("the first digits that differ", "K.c:k A.c:a N.1:a B.c:x N.0:y => C.c:s", k=N[1:], a=B, x=D, y=D, when=lambda k, a, x, y: x != y, s=lambda k, a, x, y: "<" if x < y else ">")
    rule("the same so far", "K.c:k A.c:a N.1:a B.c:x N.0:x => C.c:=", k=N[1:], a=B, x=D)
call("does it divide the number?", "K.c:k C.c:s => ", "multiple", "N= 'k", "M.c", k=N[1:], s="<=")
call("its partner", "K.c:k M.c:y => ", "div", "N= 'k", "O.c T+c", k=N[1:])
rule("the next number", "K.c:k C.c:s => K.c-1:m", k=N[1:8], s="<=", m=lambda k, s: k + 1)

op("prime", "π", "N", "C", "A")
rule("primes with one digit", "N.1:'_' N.0:n => A.0:a", n=D, a=lambda n: yes(n in (2, 3, 5, 7)))
for i, k in enumerate("2357"):
    call("is it a multiple of 2, 3, 5 or 7?", f"N.1:m C.{i - 1}:n => " if i else "N.1:m => ", "multiple", f"N= '{k}", f"C.{i}", m=N)
    rule("a number that is not prime", f"C.{i}:y => A.0:n")
rule("a number that is prime", "C.0:n C.1:n C.2:n C.3:n => A.0:y")

# ==== Rectangles, decimals

op("perimeter", "□", "X Y", "S", "Z")
call("two sides", "=> ", "add", "X= Y=", "S=")
call("twice that", "=> ", "add", "S= S=", "Z=")
op("area", "■", "X Y", "", "Z")
call("one side times the other", "=> ", "mult", "X= Y=", "Z=")
op("sidefromperimeter", "⊏", "X Y", "S", "Z")
call("half the way around", "=> ", "div", "X= '2", "S=")
call("take away the side", "=> ", "sub", "S= Y=", "Z=")
op("todecimal", "⊙", "A B", "", "Z")
rule("a digit for each zero", "B.c:0 A.c:x => Z.c:x", x=D)
rule("a 0 in the empty place", "B.c:0 A.c:'_' => Z.c:0")
rule("then the point", "B.c:1 => Z.c:.")
rule("then the wholes", "B.c:1 A.e:x => Z.e+1:x", x=D, places="e >= c")
rule("then the wholes", "B.c:1 A.e:'_' => Z.e+1:'_'", places="e > c")
rule("no wholes", "B.c:1 A.c:'_' => Z.c+1:0")
op("fromdecimal", "⊖", "X", "W", "N B")
rule("a zero for each digit behind the point", "X.c:. X.e:x => B.e:0 W.e:x", x=D, places="e < c")
rule("1 in front of them", "X.c:. => B.c:1 B.c+1:'_'")
blank_on("B")
rule("leave out the point", "X.c:. X.e+1:x => W.e:x", x=B, places="e >= c")
tidy("W", "N")

# ==== Fractions, each with its top and its bottom. L and R: the left and the right half of a row

op("toimproper", "⊳", "W A B", "S", "Z")
call("the parts in the wholes", "=> ", "mult", "W= B=", "S=")
call("and the other parts", "=> ", "add", "S= A=", "Z=")
op("tomixed", "⊲", "A B", "", "W R")
call("how many wholes", "=> ", "div", "A= B=", "W= R=")
op("timesfraction", "⋉", "K A B", "S", "W R")
call("so many parts", "=> ", "mult", "K= A=", "S=")
call("how many wholes", "=> ", "div", "S= B=", "W= R=")
op("smallerparts", "⋊", "A B C", "K", "Z")
call("how many parts each was cut into", "=> ", "div", "C= B=", "K=")
call("so many times the top", "=> ", "mult", "A= K=", "Z=")

op("comparefractions", "⋛", "A B C D", "E F", "Z")
call("compare the tops", "=> ", "compare", "A= C=", "h0")
call("compare the bottoms", "=> ", "compare", "B= D=", "h1")
rule("equal bottoms", "h0:s h1:= => Z.0:s", s=S)
rule("equal tops", "h0:= h1:s => Z.0:t", s="<>", t=lambda s: "<" if s == ">" else ">")
rule("more parts, and bigger ones", "h0:s h1:t => Z.0:s", s="<>", t="<>", when=lambda s, t: s != t)
call("the same number of parts", "h0:s h1:s => ", "mult", "A= D=", "E=", s="<>")
call("the same number of parts", "h0:s h1:s => ", "mult", "C= B=", "F=", s="<>")
call("compare the parts", "h0:s h1:s => ", "compare", "E= F=", "Z.0", s="<>")

# F, and N1 and N2 below it: two numbers, left and right. The larger one makes room for what is left of it, until one number divides the other.
# K: what is carried, S: how the two compare, l or r if the left or the right one is longer, and W beside it: the difference, with zeros in front.
# For a fraction that 2, 3 and 5 don't help any more, the search ends at any digit but 7.
U, LAST, STEPS = HALF, HALF - 1, 2
for name, sign, ends in (("gcd", "∧", "1"), ("common", "⋀", "12345689")):
    op(name, sign, "F", " ".join(f"K{i} W{i} N{i}" for i in range(1, STEPS + 1)), "Z")
    more = "".join(x for x in N if x not in ends)
    for i in range(STEPS + 1):
        n, k, w, to = f"N{i}" if i else "F", f"K{i + 1}", f"W{i + 1}", f"N{i + 1}"
        for a, b in ((U, 0), (0, U)):
            rule("nothing is left", f"{n}.{a}:0 {n}.{a + 1}:'_' {n}.c+{b}:x => Z.c:x", x=B, places=f"c < {HALF}")
            rule("nothing divides 1" if name == "gcd" else "with one digit it is done", f"{n}.{a}:x {n}.{a + 1}:'_' => Z.0:1 Z.1:'_'", x=ends)
        go = "h0:m" if i == STEPS else f"{w}.top:="
        rule("something is left", f"{n}.{U + 1}:x {n}.1:y => {go}", x=D, y=D)
        rule("something is left", f"{n}.{U + 1}:x {n}.1:'_' {n}.0:y => {go}", x=D, y=more)
        rule("something is left", f"{n}.{U + 1}:'_' {n}.{U}:x {n}.1:y => {go}", x=more, y=D)
        rule("something is left", f"{n}.{U + 1}:'_' {n}.{U}:x {n}.1:'_' {n}.0:y => {go}", x=more, y=more)
        if i == STEPS:
            call("the same with what is left" if name == "gcd" else "look further", "h0:m => ", name, f"{n}=", "Z=")
            break
        left, right, sofar, here = f"{n}.c+{U}", f"{n}.c", f"{w}.c+{U + 1}", f"{w}.c+{U}"
        place = dict(places=f"c < {LAST}")
        with part(f"comparing {i}", "something is left"):
            rule("the same so far", f"{sofar}:= {left}:x {right}:x => {here}:=", x=B, **place)
            rule("the first digits that differ", f"{sofar}:= {left}:x {right}:y => {here}:s", x=D, y=D, when=lambda x, y: x != y, s=lambda x, y: "<" if x < y else ">", **place)
            rule("that settles it", f"{sofar}:s {left}:x => {here}:s", s="<>lr", x=B, **place)
        rule("more digits", f"{sofar}:= {left}:x {right}:'_' => {here}:l", x=N, **place)
        rule("more digits", f"{sofar}:= {left}:'_' {right}:x => {here}:r", x=N, **place)
        rule("both are the same", f"{w}.{U}:= {right}:x => Z.c:x", x=B, places=f"c < {HALF}")
        for a, b, larger, longer, half in ((U, 0, ">", "l", "L"), (0, U, "<", "r", "R")):
            rule("the smaller number stays", f"{w}.{U}:s {n}.c+{b}:x => {to}.c+{b}:x", s=larger + longer, x=B, places=f"c < {HALF}")
            rule("take the smaller from the larger", f"{w}.{U}:{larger} => {k}.0:0")
            with part(f"subtracting {i}", "take the smaller from the larger"):
                subtracting((n, a), (n, b), k, (w, 0), f"{w}.{U}:{larger}", **place)
                out, raw = f"{to}.c+{a}", f"{w}.c"
                at = f"{w}.{U}:{larger}"
                rule("zeros in front", f"{at} {w}.{LAST - 1}:x => {to}.{a + LAST}:'_'", x=B)
                rule("zeros in front", f"{at} {out}+1:'_' {raw}:x => {out}:'_'", x="0_", places=f"0 < c < {LAST}")
                rule("zeros in front", f"{at} {to}.{a + 1}:'_' {w}.0:0 => {to}.{a}:0")
                rule("zeros in front", f"{at} {out}+1:'_' {raw}:x => {out}:x", x=N, **place)
                rule("zeros in front", f"{at} {out}+1:y {raw}:x => {out}:x", x=D, y=D, **place)
            call("what is left over", f"{w}.{U}:{longer} => ", "div", f"{n}:{half} {n}:{'LR'['RL'.index(half)]}", f"- {to}:{half}")
    blank_on("Z")
op("lcm", "∨", "F", "G Q", "Z")
call("the greatest common divisor", "=> ", "gcd", "F=", "G=")
call("divide one by it", "=> ", "div", "F:L G=", "Q=")
product("times the other", "", "Q=", "F:R", "Z=", ("Q.1", "F.1"))

# F: the top and the bottom. h0: what both are divided by, z for 10, n for nothing. V: does 2, 5, 3 divide the top, and the bottom (places 0 to 2 of each
# half), and the sums of their digits (place 3). V.9: 1 when nothing else divides both, l to look for it. h1 and h2: n when 2 and 5 don't divide both
op("lowest", "⌊", "F", "V P T O Q", "Z")
rule("nothing is 0 over 1", f"F.{U}:0 F.{U + 1}:'_' => h0:0 Z.{U}:0 Z.{U + 1}:'_' Z.0:1 Z.1:'_'")
blank_on("Z", "h0:0")
rule("nothing divides 1", f"F.{U}:1 F.{U + 1}:'_' => h0:n")
rule("cross out zeros", f"F.{U}:0 F.{U + 1}:a F.0:0 => h0:z", a=D)
for a in (U, 0):
    rule("cross out zeros", f"h0:z F.c+{a + 1}:x => Q.c+{a}:x", x=B, places=f"c < {LAST}")
    rule("cross out zeros", f"h0:z => Q.{a + LAST}:'_'")
    with part(f"2 {a}", "do both have it?"):
        rule("multiples of 2", f"F.{a}:x => V.{a}:y", x=D, y=lambda x: yes(x % 2 == 0))
    with part(f"5 {a}", "do both have it?"):
        rule("multiples of 5", f"F.{a}:x => V.{a + 1}:y", x=D, y=lambda x: yes(x % 5 == 0))
    rule("one of them is no multiple", f"V.{a}:n => h1:n")
    rule("one of them is no multiple", f"V.{a + 1}:n => h2:n")
    with part(f"3 {a}", "do both have it?"):
        call("digits for 3 and 9", "h1:n h2:n => " if a else f"h1:n h2:n V.{U + 2}:y => ", "digits", "F:L" if a else "F:R", f"V.{a + 3}")
        rule("multiples of 3", f"V.{a + 3}:s => V.{a + 2}:y", s=D, y=lambda s: yes(s % 3 == 0))
    rule("one of them is no multiple", f"h1:n h2:n V.{a + 2}:n => h0:n")
for i, k in enumerate("253"):
    rule("do both have it?", f"V.{U + i}:y V.{i}:y => h0:{k}")
for a in (U, 0):
    rule("divide both", f"h0:y F.{a + LAST}:'_' => P.{a + LAST}:0 Q.{a + LAST}:'_'", y="253")
    with part(f"dividing {a}", "divide both"):
        short_division("h0:y", "h0:y", "F", a, "253", f"{a} <= c < {a + LAST}", f"{a} < c < {a + LAST}")
call("and again", "h0:k => ", "lowest", "Q=", "Z=", k="z253")
for a, b in ((U, 0), (0, U)):
    rule("with one digit it is done", f"h0:n F.{a}:x F.{a + 1}:'_' => V.9:1", x="12345689")
    rule("a 7 and a longer number", f"h0:n F.{a}:7 F.{a + 1}:'_' F.{b + 1}:x => V.9:l", x=D)
rule("a 7 and a 7", f"h0:n F.{U}:7 F.{U + 1}:'_' F.0:7 F.1:'_' => V.9:l")
rule("two longer numbers", f"h0:n F.{U + 1}:a F.1:b => V.9:l", a=D, b=D)
call("look for a larger divisor", "V.9:l => ", "common", "F=", "O=")
rule("only 1 divides both", "V.9:l O.0:1 O.1:'_' => V.4:1")
for done in ("V.9:1", "V.4:1"):
    rule("it stays as it is", f"{done} F.c:x => Z.c:x", x=B)
for d in (dict(n="O.0:7 O.1:'_'"), dict(n="O.1:d", d=D)):
    here = d.pop("n")
    call("divide both by it", f"V.9:l {here} => ", "div", "F:L O=", "Z:L", **d)
    call("divide both by it", f"V.9:l {here} => ", "div", "F:R O=", "Z:R", **d)

for name, sign, work, word in (("addfractions", "⅀", "add", "add"), ("subtractfractions", "⅁", "sub", "subtract")):
    op(name, sign, "A B", "E N", "P")                     # A: both tops, B: both bottoms, E: both tops in smaller parts, N and P: a top and a bottom
    call("compare the bottoms", "=> ", "compare", "B:L B:R", "h0")
    call(f"{word} the tops", "h0:= => ", work, "A:L A:R", "N:L")
    rule("the bottom stays", "h0:= B.c:b => N.c:b", b=B, places=f"c < {HALF}")
    left, right = f"B.{U + 1}", "B.1"
    product("cut both into smaller parts", "h0:s", "A:L", "B:R", "E:L", (f"A.{U + 1}", right), s="<>")
    product("cut both into smaller parts", "h0:s", "A:R", "B:L", "E:R", ("A.1", left), s="<>")
    product("cut both into smaller parts", "h0:s", "B:L", "B:R", "N:R", (left, right), s="<>")
    call(f"{word} the tops", "h0:s => ", work, "E:L E:R", "N:L", s="<>")
    call("write it with the smallest numbers", "=> ", "lowest", "N=", "P=")

# Mixed numbers with equal bottoms. W: both wholes, A: both tops, B: the bottom, N: the tops together, and the wholes
op("addmixed", "⊎", "W A B", "N T", "P Q")
call("add the other parts", "=> ", "add", "A:L A:R", "N:L")
call("is that a whole?", "=> ", "compare", "N:L B=", "T.0")
call("add the wholes", "=> ", "add", "W:L W:R", "N:R")
rule("it isn't", "T.0:< N.c:n => P.c:n", n=B, places=f"c < {HALF}")
rule("it isn't", f"T.0:< N.c+{HALF}:n => Q.c:n", n=B)
call("one whole more", "T.0:s => ", "add", "N:R '1", "P=", s="=>")
call("take the whole from the tops", "T.0:s => ", "sub", "N:L B=", "Q=", s="=>")
rule("it isn't", "T.0:< N.c:n => P.c:'_' Q.c:'_'", n=B, places=f"c >= {HALF}")
op("subtractmixed", "⊍", "W A B", "N T", "P Q")
call("is there enough to take away?", "=> ", "compare", "A:L A:R", "T.0")
call("subtract the wholes", "T.0:s => ", "sub", "W:L W:R", "P=", s="=>")
call("subtract the other parts", "T.0:s => ", "sub", "A:L A:R", "Q=", s="=>")
call("open a whole", "T.0:< => ", "sub", "W:L '1", "N:R")
call("open a whole", "T.0:< => ", "add", "A:L B=", "N:L")
call("subtract the wholes", "T.0:< => ", "sub", "N:R W:R", "P=")
call("subtract the other parts", "T.0:< => ", "sub", "N:L A:R", "Q=")

# ==== Patterns, missing numbers

op("pattern", "…", "A B C", "K T", "Z M")
call("up or down?", "=> ", "compare", "A= B=", "h0")
call("how much down?", "h0:> => ", "sub", "A= B=", "K=")
call("take the same away", "h0:> => ", "sub", "C= K=", "Z=")
call("how much up?", "h0:< => ", "sub", "B= A=", "K=")
call("try adding", "h0:< => ", "add", "B= K=", "T=")
call("does adding fit?", "h0:< => ", "compare", "T= C=", "h1")
call("add the same", "h1:= => ", "add", "C= K=", "Z=")
call("how many times as much?", "h1:s => ", "div", "B= A=", "M=", s="<>")
call("multiply by the same", "h1:s => ", "mult", "C= M=", "Z=", s="<>")

op("repeating", "∞", "P K N", "I R", "Z")
SIGNS = "abcox"
call("take away the whole ones", "=> ", "div", "N= K=", "- R=")
rule("count from the front", "R.0:r P.c+1:'_' P.c:p => I.c:1", r=N, p=SIGNS)
rule("count on along the pattern", "I.c:i P.c-1:p R.0:r => I.c-1:j", i=N[:8], r=N, p=SIGNS, when=lambda i, r, p: i < r, j=lambda i, r, p: i + 1)
rule("there it is", "I.c:r P.c:p R.0:r => Z.0:p", r=N, p=SIGNS)
rule("the last one", "R.0:0 P.0:p => Z.0:p", p=SIGNS)

op("find", "¿", "A S B C", "", "Z")
for sign, first, second in (("+", "sub", "sub"), ("-", "add", "sub"), ("*", "div", "div"), ("/", "mult", "div")):
    call(f"the first number of {sign}", f"A.0:? S.0:{sign} => ", first, "C= B=", "Z=")
    call(f"the second number of {sign}", f"B.0:? S.0:{sign} => ", second, "A= C=" if sign in "-/" else "C= A=", "Z=")

# ==== Units. U: the larger one and the smaller one

UNITS = dict(km_m=1000, m_cm=100, m_mm=1000, cm_mm=10, kg_g=1000, L_mL=1000, ft_in=12, yd_ft=3, yd_in=36, lb_oz=16, T_lb=2000, gal_qt=4,
             qt_pt=2, pt_cup=2, h_min=60, min_s=60, day_h=24, wk_day=7, yr_mo=12)
for name, sign in (("tosmaller", "⇓"), ("tolarger", "⇑"), ("joinunits", "⇊")):
    op(name, sign, "W A U" if name == "joinunits" else "N U", "K S" if name == "joinunits" else "K", "Z R")
    for pair, k in UNITS.items():
        u, w = pair.split("_")
        rule("know unit", " ".join([f"U.{i + HALF}:'{x}'" for i, x in enumerate(reversed(u.rjust(4, "_")))] + [f"U.{i}:'{x}'" for i, x in enumerate(reversed(w.rjust(4, "_")))])
             + " => " + " ".join(f"K.{i}:'{x}'" for i, x in enumerate(reversed(f"_{k}"))))
    blank_on("K")
P.now = "tosmaller"
call("so many for each", "=> ", "mult", "N= K=", "Z=")
P.now = "tolarger"
call("how often does it fit?", "=> ", "div", "N= K=", "Z= R=")
P.now = "joinunits"
call("so many for each", "=> ", "mult", "W= K=", "S=")
call("put the others with them", "=> ", "add", "S= A=", "Z=")

# ==== Angles, in degrees. On a protractor each side points at a mark. Rows O: the number there, or the two numbers around a mark without
# one, on the outer row of numbers. Rows I: the same on the inner row, if there is one. Left half: one side, right half: the other.

op("protractor", "∠", "O1 O2 I1 I2", "X M", "Z")
rule("read along one row of numbers", "O1.0:x => h0:o", x=D)
rule("read along one row of numbers", "I1.0:x => h0:i", x=D)
for h, r in ("oO", "iI"):
    for k in (0, HALF):
        half = f"{k} <= c < {k + HALF}"
        rule("the number at the mark", f"h0:{h} M.{k}:'|' {r}1.c:x => X.c:x", x=B, places=half)
        low = f"{r}1" if r == "O" else f"{r}2"
        rule("halfway between two numbers", f"h0:{h} M.{k}:'.' {low}.c:x => X.c:x", x=B, places=f"{k} < c < {k + HALF}")
        rule("halfway between two numbers", f"h0:{h} M.{k}:'.' {low}.{k}:0 => X.{k}:5")
call("which is the larger number?", "=> ", "compare", "X:L X:R", "h1")
call("from one side to the other", "h1:s => ", "sub", "X:L X:R", "Z=", s="=>")
call("from one side to the other", "h1:< => ", "sub", "X:R X:L", "Z=")

TURNS = dict(r=90, s=180, f=360)
op("missingangle", "∡", "T A B", "W S", "Z")
for t, k in TURNS.items():
    rule("know turn", f"T.0:{t} => " + " ".join(f"W.{i}:'{x}'" for i, x in enumerate(reversed(f"_{k}"))))
blank_on("W")
call("the parts that are known", "=> ", "add", "A= B=", "S=")
call("what is left of the whole angle", "=> ", "sub", "W= S=", "Z=")
op("turnangle", "◔", "A B", "W Q", "Z")
rule("know turn", "A.0:a => W.0:0 W.1:6 W.2:3 W.3:'_'", a=D)
blank_on("W")
call("one part of the turn", "=> ", "div", "W= B=", "Q=")
call("so many of them", "=> ", "mult", "Q= A=", "Z=")
op("anglekind", "∟", "A", "", "K")
call("compare with a right angle", "=> ", "compare", "A= '90", "h0")
rule("acute, right or obtuse", "h0:s => K.0:k", s=S, k=lambda s: dict(zip(S, "aro"))[s])

# ==== Shapes

op("trianglebyangles", "△", "A B C", "", "K")
for i, x in enumerate("ABC"):
    call("which kind is each angle?", "=> ", "anglekind", f"{x}=", f"h{i}")
rule("the largest angle names it", "h0:x h1:y h2:z => K.0:k", x="aro", y="aro", z="aro", k=lambda x, y, z: max(x, y, z, key="aro".index))
op("trianglebysides", "▵", "A B C", "", "K")
for i, (x, y) in enumerate(("AB", "BC", "AC")):
    call("compare the sides", "=> ", "compare", f"{x}= {y}=", f"h{i}")
rule("how many sides are equal?", "h0:x h1:y h2:z => K.0:k", x=S, y=S, z=S, k=lambda x, y, z: {0: 1, 1: 2, 3: 3}.get((x + y + z).count("="), 1))
# sides 3 to 0 in turn. P: marks for parallel, T: marks for equally long, C: x if the corners are right
op("foursides", "◇", "P T C", "", "K")
MARKS = "-xX"
rule("not parallel", "P.3:p P.2:q P.1:r P.0:s => K.0:0", p=MARKS, q=MARKS, r=MARKS, s=MARKS, when=lambda p, q, r, s: not p == r != "-" and not q == s != "-")
rule("one pair of parallel sides", "P.3:p P.2:q P.1:r P.0:s => K.0:1", p=MARKS, q=MARKS, r=MARKS, s=MARKS, when=lambda p, q, r, s: (p == r != "-") != (q == s != "-"))
rule("two pairs of parallel sides", "P.3:p P.2:q P.1:p P.0:q T.3:a T.2:b C.0:c => K.0:k", p="xX", q="xX", a=MARKS, b=MARKS, c="-x",
     k=lambda p, q, a, b, c: (5 if c == "x" else 4) if a == b != "-" else 3 if c == "x" else 2)

op("symmetric", "⌘", "A B C D", "F", "K")
for i, x in enumerate("ABCD"):
    call("fold each row", f"{x}.4:: => ", "fold", f"{x}=", f"F.{i}")
    rule("one row that doesn't match", f"F.{i}:n => K.0:n")
rule("every row matches", "F.0:y F.1:y F.2:y F.3:y => K.0:y")
op("fold", "⋮", "R", "M", "K")
rule("start at the fold", "R.4:: => M.4:y")
op("mirror", "⌗", "A B C D")
for j in range(1, 6):
    P.now = "fold"
    if j < 5:
        rule("go out from the fold", f"M.{5 - j}:y R.{4 + j}:x R.{4 - j}:x => M.{4 - j}:y", x="ox")
        rule("two that differ", f"R.{4 + j}:x R.{4 - j}:y => K.0:n", x="ox", y="ox", when=lambda x, y: x != y)
        rule("all the way out", f"M.{5 - j}:y R.{4 + j}:'_' R.{4 - j}:'_' => K.0:y")
    P.now = "mirror"
    for x in "ABCD" if j < 5 else "":
        rule("just as far on the other side", f"{x}.4:: {x}.{4 + j}:x => {x}.{4 - j}:x", x="ox_")

# ==== Counting, and line plots. H1 to H9: what stands over the ticks, from the bottom

op("count", "#", "D T", "", "C")
rule("start at 0", "D.0:x => C.top:0", x=B + "×")
rule("count one more", "C.c+1:k D.c:x T.0:x => C.c:m", k=D[:9], x=N + "×", m=lambda k, x: k + 1)
rule("go on past the others", "C.c+1:k D.c:x T.0:t => C.c:k", k=D, x=B + "×", t=N + "×", when=lambda k, x, t: x != t)
H = " ".join(f"H{j}" for j in range(1, 10))
op("buildplot", "⊥", "D T", f"N {H}", tall=True)
call("count each number", "T.c:t => ", "count", "D= T.c", "N.c", t=N)
for j in range(1, 10):
    rule("so many marks over it", f"N.c:{j} => H{j}.c:×")
    if j > 1:
        rule("and the marks below", f"H{j}.c:× => H{j - 1}.c:×")
op("plotrange", "↔", "T", f"{H} F G A", "Z", tall=True)
TICK = dict(t=N)
rule("no mark yet", "T.c+1:'_' T.c:t H1.c:'_' => F.c:o", **TICK)
rule("the smallest with a mark", "T.c+1:'_' T.c:t H1.c:× => A.1:t", **TICK)
rule("no mark yet", "F.c+1:o T.c:t H1.c:'_' => F.c:o", **TICK)
rule("the smallest with a mark", "F.c+1:o T.c:t H1.c:× => A.1:t", **TICK)
rule("no mark yet", "T.0:t H1.0:'_' => G.0:o", **TICK)
rule("the largest with a mark", "T.0:t H1.0:× => A.0:t", **TICK)
rule("no mark yet", "G.c:o T.c+1:t H1.c+1:'_' => G.c+1:o", **TICK)
rule("the largest with a mark", "G.c:o T.c+1:t H1.c+1:× => A.0:t", **TICK)
rule("from the smallest to the largest", "A.1:a A.0:b => Z.0:z", a=N, b=N, fact="gap", when=lambda a, b: a <= b, z=lambda a, b: b - a)
K = range(8)
op("plottotal", "⋕", "T B", f"{H} N " + " ".join(f"P{k}" for k in K) + " " + " ".join(f"S{k}" for k in K), "W R", tall=True)
call("count the marks", "T.c:t => ", "count", "H|c '×", "N.c", t=N)
for k in K:
    call("so many of that number", f"T.{k}:t N.{k}:n => ", "times", f"N.{k} T.{k}", f"P{k}=", t=N, n=N)
    rule("the first ones", f"T.{k + 1}:'_' P{k}.c:p => S{k}.c:p", p=B)
    rule("no marks, nothing to add", f"T.{k + 1}:'_' N.{k}:0 => S{k}.0:0 S{k}.1:'_'")
    blank_on(f"S{k}", f"T.{k + 1}:'_' N.{k}:0")
    if k < 7:
        rule("no marks, nothing to add", f"T.{k}:t N.{k}:0 S{k + 1}.c:s => S{k}.c:s", t=N, s=B)
        call("put them with the others", f"S{k + 1}.0:s P{k}.0:p => ", "add", f"S{k + 1}= P{k}=", f"S{k}=", s=D, p=D)
call("how many wholes", "=> ", "div", "S0= B=", "W= R=")

# ==== The value of an expression. It stands between two blanks. A result is written in the squares of what was worked out, and a
# square that this leaves empty gets a ~. B and A: what stands before and after each number

op("value", "=", "E", "B A M N", "V")
OPS, X, NAMES = "+-*/()", D + "~", D + "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
rule("what stands before a number", "E.c:x E.c+1:s => B.c:s", x=X, s=OPS + "_")
rule("what stands before a number", "E.c:x E.c+1:y B.c+1:s => B.c:s", x=X, y=X, s=OPS + "_")
rule("what stands after a number", "E.c+1:x E.c:s => A.c+1:s", x=X, s=OPS + "_")
rule("what stands after a number", "E.c+1:x E.c:y A.c:s => A.c+1:s", x=X, y=X, s=OPS + "_")
for k in range(1, PLACES - 1):                            # h0: one sign at a time
    for sign in "*/":
        rule("multiply first" if sign == "*" else "divide first", f"E.{k}:{sign} B.{k + 1}:s E.{k - 1}:x => h0:{NAMES[k]} M.{k}:'^'", s="_+-(", x=X)
    for sign in "+-":
        rule("add from the left" if sign == "+" else "subtract from the left", f"E.{k}:{sign} B.{k + 1}:s A.{k - 1}:t => h0:{NAMES[k]} M.{k}:'^'", s="_(", t="_+-)")
    rule("take off the brackets", f"E.{k}:) B.{k + 1}:( => h0:{NAMES[k]} M.{k}:'^'")
call("work out that part", "M.c:'^' => ", "part", "E= M=", "N=")
call("go on with the rest", "M.c:'^' => ", "value", "N=", "V=")
rule("only a number is left", "B.c+1:'_' A.c+1:'_' E.c+1:x E.c:s => M.c+1:e", x=D, s="~_")
rule("only a number is left", "M.c:e E.c+j:x => V.j:x", x=D)
rule("only a number is left", "M.c:e E.c+j:s => V.j:'_'", s="~_", places="j > 0")
blank_on("V")

# M: ^ at the sign, e at the last digit of the number before it and d at its other digits, f and g at those of the number after it, ~ at
# the squares between, k at what stands in the brackets, and o at all that stays as it is
op("part", "⊡", "E M", "P Q C", "N")
rule("the number before the sign", "M.c:'^' E.c:s E.c+1:~ => M.c+1:~", s="+-*/")
rule("the number before the sign", "M.c:'^' E.c:s E.c+1:x => M.c+1:e", s="+-*/", x=D)
rule("the number before the sign", "M.c:~ E.c+1:~ => M.c+1:~")
rule("the number before the sign", "M.c:~ E.c+1:x => M.c+1:e", x=D)
rule("the number before the sign", "M.c:m E.c+1:x => M.c+1:d", m="ed", x=D)
rule("the number after the sign", "M.c+1:'^' E.c+1:s E.c:~ => M.c:~", s="+-*/")
rule("the number after the sign", "M.c+1:~ E.c:~ => M.c:~")
for m, sign in (("^", "E.c+2:s"), ("~", ""), ("g", "")):
    of = dict(s="+-*/") if sign else {}
    rule("the number after the sign", f"M.c+2:'{m}' {sign} E.c+1:x E.c:y => M.c+1:g", x=D, y=D, **of)
    rule("the number after the sign", f"M.c+2:'{m}' {sign} E.c+1:x E.c:y => M.c+1:f", x=D, y=OPS + "_~", **of)
rule("the brackets", "M.c:'^' E.c:) E.c+1:x => M.c+1:k", x=X)
rule("the brackets", "M.c:k E.c+1:x => M.c+1:k", x=X)
rule("the brackets", "M.c:k E.c+1:( => M.c+1:'^'")
rule("the others stay", "M.c:m E.c+1:s => M.c+1:o", m="ed", s=OPS + "_~")
rule("the others stay", "M.c:'^' E.c:( E.c+1:s => M.c+1:o", s=OPS + "_~")
rule("the others stay", "M.c+1:f E.c:s => M.c:o", s=OPS + "_~")
rule("the others stay", "M.c+1:'^' E.c+1:) E.c:s => M.c:o", s=OPS + "_~")
for a, b in (("c", "c+1"), ("c+1", "c")):
    rule("the others stay", f"M.{a}:o E.{b}:s => M.{b}:o", s=X + OPS + "_")
rule("write them out", "M.c:e M.c+j:m E.c+j:x => P.j:x", m="ed", x=D)
rule("write them out", "M.c:f M.c+j:m E.c+j:x => Q.j:x", m="fg", x=D)
rule("write them out", "M.c:e M.c+j:o => P.j:'_'")
rule("write them out", "M.c:f M.c+j:m => Q.j:'_'", m="~^")
blank_on("P")
blank_on("Q")
for sign, work in (("+", "add"), ("-", "sub"), ("*", "mult"), ("/", "div")):
    call(f"work out {sign}", f"M.c:'^' E.c:{sign} => ", work, "P= Q=", "C=")
rule("with the result in its place", "M.c:f C.j:x => N.c+j:x", x=D)
rule("nothing in the squares left over", "M.c:f C.j:'_' M.c+j:m => N.c+j:~", m="~^ged")
rule("without the brackets", "M.c:'^' E.c:b => N.c:~", b="()")
rule("write the rest again", "M.c:m E.c:x => N.c:x", m="ok", x=X + OPS + "_")
