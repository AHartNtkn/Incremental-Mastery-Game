# Formal definition of subjects

A subject is a grid of cells on a sheet of paper, a set of symbols, and a program: a fixed set of rules for writing symbols in cells. A person who has memorized the rules solves a problem by applying them, one at a time, in any order they choose.

One example runs through the document: working out 5 + 2 by counting on.

## 1. The grid and the symbols

The **sheet** is a rectangle in the plane. Its width w and height h are the same for all subjects. The unit of length is the smallest width at which a person can write a symbol and read it again.

A **grid** is a finite set Q of polygons that lie on the sheet and don't overlap. The polygons are called cells. Each cell contains a circle of diameter 1. A grid therefore has at most 4wh/π cells.

**L** is a finite set of relations between cells. Each relation takes a fixed number of cells, and it is defined from the shapes and positions of the cells. For example, two cells share an edge if their boundaries have a line segment in common.

**Σ** is a finite set. Its members are called symbols.

A **filling** is a partial function from Q to Σ. It describes what is written on the page. If f is a filling and p is a cell, then f(p) is the symbol in p, and f(p) is undefined if nothing is written in p.

**In the example,** Q is a grid of 3 rows and 11 columns of squares with sides of length 1. Σ consists of the digits 0 to 9, + and =. The center of each cell gives its row and its column, and L has three relations:

- row(p, q): p and q are in the same row.
- next(p, q): q is in the same row as p, one column to the right.
- above(p, q): p is in the same column as q, one row up.

## 2. Rules

A rule says: if these cells hold these symbols, and the cells are placed like this, then write these symbols in those cells. It refers to cells by variables, so that it can be used anywhere on the page.

A **rule** r consists of three parts:

- **V(r)** is a finite set of variables. Each variable stands for a cell.
- **cond(r)** is a finite set of conditions, in which every variable in V(r) occurs. A condition has one of two forms. The form v : s, where v is a variable and s is a symbol, says that v holds s. The form ℓ(v₁, …, vₘ), where ℓ is a relation in L that takes m cells, says that ℓ is true of those cells.
- **body(r)** is a finite, nonempty set of expressions v : s, where v is a variable and s is a symbol. Each says to write s in v.

A rule is written cond(r) ⇒ body(r). A **program** is a finite set of rules.

**In the example,** the program has 91 rules. There is one Count rule for every j from 0 to 8 and k from 1 to 9, and one Finish rule for every j from 0 to 9.

- **Count:** c : +, row(c, q), above(p, q), p : j, q : k, next(p, p′), next(q, q′) ⇒ p′ : j + 1, q′ : k − 1
- **Finish:** c : +, row(c, q), above(p, q), p : j, q : 0, e : =, next(e, o) ⇒ o : j

Here j + 1 and k − 1 stand for the digits with those values.

## 3. Problems and tasks

A **problem** is a filling. It is what is written on the page at the start.

A **task** consists of three parts:

- **X** is a set of problems.
- **out** is a partial function that takes a filling to an answer. It says how to read the answer off the page, and it is undefined where there is no answer to read.
- **spec** is a function that takes each problem in X to the set of its right answers. It is stated without using the program.

A **subject** consists of a grid Q, a set L of relations, a set Σ of symbols, a program and a finite set of tasks.

**In the example,** there is one task. X has a problem for every two digits i and j with i + j at most 9. In that problem, i is in the second cell of the top row, + and j are in the first two cells of the middle row, and = is in the first cell of the bottom row. The value out(f) is the digit in the second cell of the bottom row. The set of right answers is {i + j}.

## 4. Solving a problem

An **instance** is a rule applied to particular cells. Formally, it is a pair (r, θ), where r is a rule and θ is a function from V(r) to Q.

An instance (r, θ) is a **move** from a filling f to a filling g if all of these are true:

- For each condition v : s of r, f(θ(v)) = s.
- For each condition ℓ(v₁, …, vₘ) of r, ℓ is true of θ(v₁), …, θ(vₘ).
- For each v : s in body(r), g(θ(v)) = s.
- g agrees with f wherever f is defined, and g is defined at no other cells except the cells θ(v) with v : s in body(r).
- g is not equal to f.

So a move writes at least one new symbol, and it never changes a symbol that is already there.

A filling g can be **reached** from a problem x if there is a finite sequence of moves that starts at x and ends at g. The sequence may be empty. For a program P and a problem x, **P(x)** is the set of all answers out(g), where g can be reached from x and out(g) is defined.

**In the example,** three moves solve the problem for 5 + 2: Count, Count, Finish. The page then looks like this, and P(x) = {7}.

```
  5 6 7
+ 2 1 0
= 7
```

A person may also know by heart that 5 + 2 = 7. That is one more rule:

- **Fact:** c : +, next(c, q), above(p, q), p : 5, q : 2, e : =, next(e, o) ⇒ o : 7

With this rule in the program, the person can choose between writing the 7 at once and counting. P(x) is still {7}.

## 5. Questions about a program

- A program P is **right** for a task if, for every x in X, P(x) is not empty and is a subset of spec(x).
- Two programs P and P′ **give the same answers** on a task if P(x) = P′(x) for every x in X.
- A person can **get stuck** on a problem x if some filling g can be reached from x such that out(g) is undefined and there is no move from g.

Each of these can be settled by a finite calculation once the right answers are known, because Q and Σ are finite and so there are finitely many fillings.
