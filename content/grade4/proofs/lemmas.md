# Lemmas for the certificate proofs

Code references are to `content/grade4/procedure/tools/teacher.py` unless
another file is named. A chart is a list of digit cells, lowest place
first. The tables L1–L8 are in `tools/prove.py`, which runs every tuple
through its production.

## L4. Charts and reading them

- `chart(t, n)` writes `pv.split` once per reference. The production takes
  whole numbers 0 to 9,999,999. It returns the digits, lowest first, so
  every cell is a digit 0–9 and the top cell of a number ≥ 1 is not 0.
- `as_number(t, cells)` drops top cells equal to 0 while more than one
  cell is left. It then calls `compose`, which writes `pv.compose` when
  two or more cells remain. That production takes 1 to 7 digits with a
  first digit that is not 0, which is exactly what `as_number` leaves.
  So `as_number` is in bounds on any chart of at most 7 digit cells.
  With one cell it writes nothing and returns the cell.
- `pv.count_places` takes a chart of 1 to 7 cells.

Table L4 runs the extreme tuples: 0, 9,999,999, and the leading digits 1
to 9 followed by 0 to 6 zeros.

## L1. Column addition of two numbers

**Claim.** Let a, b be whole numbers ≥ 1 of at most 6 digits, given as
charts A, B with n = max(|A|, |B|). `column_add_many(t, [A, B])` then:

- completes;
- receives only inputs in table L1 at every step;
- returns a chart of n or n + 1 digits that reads a + b, with a top digit
  that is not 0.

**Proof.** Induct on the column k = 0, …, n − 1 with this invariant:

- *carry* is None or a cell of value 1;
- the cells written so far and the carry satisfy
  Σ_{j<k} out_j·10^j + carry·10^k = (a mod 10^k) + (b mod 10^k).

Column k holds the cells ds (one or two digits) and the nonzero ones,
live. There are six cases.

1. **No carry, no live digit.** Nothing is added, and `_bring_down` gets
   the first cell, which is 0. With a second cell it writes
   `pv.all_zero` on (0, 0). Alone it writes `copy`, with no bounds.
2. **No carry, one live digit x.** `_bring_down` writes `pv.bring_down`
   on (x, 0), or `copy` when the column holds x alone.
3. **No carry, two live digits.** It writes `add.fact` on (x, y), with x
   and y from 1 to 9. The sum s is 2 to 18.
4. **A carry and no live digit.** `_bring_down(carry, ds)` writes
   `pv.bring_down` on (1, 0) or (1, 0, 0), and the carry ends.
5. **A carry and one live digit x.** It writes `add.fact` on (x, 1).
6. **A carry and two live digits.** It writes `add.fact` on (x, y), then
   `add.fact` on (s, 1) with s from 2 to 18.

In cases 3, 5 and 6 the column sum s′ is 2 to 19. Then:

- If s′ ≥ 10, it writes `add.decide_carry` (key "carry", run gives
  "carry"), `pv.ones` and `pv.tens` on s′. The new carry is 1.
- Otherwise it writes `add.decide_no_carry` on s′ (key "no carry") and
  s′ is written in place.

`_add_fact` (`teacher.py`) holds on every pair above, so `_plus` writes
`add.fact` and never `add.digit_on`. Every input tuple is in table L1. In
each case the written digit plus 10 × the new carry equals the column's
digits plus the old carry, so the invariant holds at k + 1.

After column n − 1, a remaining carry is written by `copy`. At the end
the invariant gives a + b. The top digit is the carry (1) or the top
column's value. That value is not 0, because the top column contains a
nonzero leading digit of a or b and receives nothing taken away. ∎

`PLACE` has seven entries, and the largest index used is n ≤ 6.

## L2. Column addition of three numbers

**Claim.** The same holds for three whole numbers ≥ 1 of at most 4
digits, with these changes:

- the carry is 1 or 2;
- column sums run up to 9 + 9 + 9 + 2 = 29;
- `_plus` writes `add.fact` where `_add_fact` holds and `add.digit_on`
  otherwise;
- the inputs are those of table L2.

**Proof.** The same as L1. The running sum after two digits is 2 to 18.
Adding a third digit, or the carry, gives the pairs that table L2
enumerates. For each pair the table puts it under the rule `_plus`
dispatches to, by `_add_fact` itself. A column sum s′ of 10 to 29 gives
`pv.ones`/`pv.tens` in bounds and a carry s′ // 10 of 1 or 2. ∎

## L3. Column subtraction

**Claim.** Let a > b ≥ 0 be whole numbers of at most 6 digits (b = 0
falls under case 1 in every column).
`column_sub(t, a, b)` then:

- completes;
- receives only inputs in table L3;
- returns a chart reading a − b, of |A| cells, whose cells are digits.

**Proof.** Let top be the working copy of A. Write D_k for
Σ_{j≥k} top[j]·10^j − Σ_{j≥k} B[j]·10^j. The invariant at column k has
three parts:

- (i) every top[j] for j ≥ k is a digit;
- (ii) D_k ≥ 0;
- (iii) the cells written so far read (a − b) mod 10^k, and
  D_k = (a − b) − that.

Initially D_0 = a − b > 0. The cases for column k, with B's digit d:

1. **d is absent or 0.** Either the cell is a leading 0 left by lending
  and is passed over (it is the last place, and `as_number` drops it), or
  `_bring_down` writes `copy`, `pv.all_zero` on (0, 0), or `pv.bring_down`
  on (top, 0) with top ≠ 0. All of these are in table L3.
2. **top[k] < d.** It writes `sub.decide_regroup` on (top, d), with the
   key "regroup" and run giving "regroup". By (ii), the places above k
   hold more than B's places above k, so some top[j] ≠ 0 with j > k.
   The loop stops at the first such j, writing `sub.decide_look_further`
   on each 0 and `sub.decide_lend_here` on top[j] ∈ 1..9. It then writes
   `sub.lend` on top[j], giving 0 to 8. For each place i between them it
   writes `pv.add_ten` on 0 and `sub.lend` on 10, giving 9. Then it
   writes `pv.add_ten` on top[k], giving 10 to 18 (since top[k] < d ≤ 9),
   and `sub.fact` on (top[k] + 10, d). Here
   d > top[k] + 10 − 10, so the difference is 1 to 9 and the pair is a
   fact. The cells are equal only if top + 10 = d, which is impossible,
   so `sub.self` is not written.
3. **top[k] ≥ d ≥ 1.** It writes `sub.decide_no_regroup` (key
   "no regroup"), then `sub.self` on (x, x) with x ≥ 1, or `sub.fact` on
   (x, y) with y < x ≤ 9.

Every tuple is in table L3. Lending moves one unit of 10^j into the
places below without changing D_k. After column k is written, D_{k+1} is
D_k less the written cell times 10^k. It is a multiple of 10^(k+1), and
it is more than −10^(k+1) because D_k ≥ 0 and the cell is at most 9.
So D_{k+1} ≥ 0, which is (ii). Every cell written and every top above k
is 0 to 9, which is (i), and (iii) follows from the subtraction in place
k. At k = |A|, D = 0 and the cells read a − b. ∎

## L5. Comparing two whole numbers

**Claim.** For whole numbers a ≠ b of 1 to 7 digits, `compare_big`:

- completes with inputs in tables L4 and L5;
- returns the relation's sign;
- never returns "=".

**Proof.**

1. It counts the places of both numbers (`pv.count_places`, L4) and
   compares the counts with `cmp.whole`. The counts are 1 to 7, which is
   inside its 0..1000 bound.
2. If the counts differ, it writes `cmp.decide_more_places` on the sign
   ("<" or ">"; run gives "more places wins"), and the sign of the counts
   is the sign of the numbers.
3. If the counts are equal, it writes `cmp.decide_same_places` on "="
   ("line up the places") and compares from the top place down with
   `cmp.digits` on two digits.
4. At the first place where the digits differ, it writes
   `cmp.decide_settled` on that sign, unless that place is the ones, where
   it writes no decision (`teacher.py`, `compare_big`).
5. While the digits are equal, it writes `cmp.decide_next_place` on "=".

Since a ≠ b, some place differs, so the loop ends on a sign that is not
"=". That sign is the numbers' sign, because the higher places are
equal. ∎

## L6. Rounding a three-digit number to the hundred

**Claim.** For 100 ≤ n ≤ 999 and the unit 100 (a given), `round_to`:

- completes by either method with inputs in tables L1, L4 and L6;
- returns a cell of value (n + 50) // 100 × 100;
- returns a cell whose chart is registered (`t.charts`).

**Proof.** Let H, T and O be n's hundreds, tens and ones digits, with
H ≥ 1. The method step (`rnd.meth_digit` or `rnd.meth_halfway`) takes
two whole numbers.

*Next digit* (`round_digit`, k = 2). It looks at T.

- **T ≥ 5.** It writes `rnd.decide_up` and then `pv.digit_up` on H.
  - If H < 9, the hundreds become H + 1.
  - If H = 9, it writes `pv.ones` on 10, giving 0, and, since the chart
    has no thousands, `pv.tens` on 10, giving a new place holding 1.
- **T < 5.** It writes `rnd.decide_down`.

It then writes `pv.zero_out` on O and on T, and writes `copy` for an
unchanged hundreds cell. `as_number` composes (H + 1)00, H00 or 1000
(L4).

*Halfway* (`round_half`).

1. It writes `pv.zero_out` on O and T, and `copy` on H. It composes H00
   (L4).
2. It writes `pv.half_unit` on 100, giving 50.
3. `add_any(H00, 50)` is not a fact, and the two are disjoint, so it
   writes `pv.combine` on (H00, 50), giving the halfway number H50.
4. Both n and H50 are below 1000, so it writes `cmp.whole` on (n, H50)
   (table L6 has every such pair).
5. On "<" it writes `rnd.decide_down_half` and returns H00.
6. Otherwise it writes `rnd.decide_up_half` and adds 100 to H00.
   `add_any` is neither a fact nor disjoint, so it uses column addition
   of H00 and 100 (L1). That writes `pv.all_zero` twice, `add.fact` on
   (H, 1), and, when H = 9, the carry into a new thousands place. The
   result is composed (L4).

In every branch the result is composed by `compose`, which registers its
chart, and the value is n rounded half up to the hundred, which is
(n + 50) // 100 × 100. ∎

## L7. Ordering four distinct whole numbers of six digits

**Claim.** For four distinct six-digit numbers, `line_up` and
`insert_all` (with `compare_big`, `tools/catalog.py`) complete with
inputs in tables L4, L5 and L7. They return the numbers from least to
greatest.

**Proof.**

*Lining up.*

1. It charts the four numbers and counts their places (L4). It writes
   `ord.by_places` on four counts of 6.
2. All four counts are equal, so it writes `ord.decide_next_place`. Its
   run on the ranks [0, 0, 0, 0] gives "compare the next place".
3. `_order_group` then writes `ord.by_digit` on the digits in place k of a
   group of two to four numbers (L7). It then writes
   `ord.decide_settled` or `ord.decide_next_place`, by whether the ranks
   are all different. The key is chosen by the same test the run
   applies.
4. It recurses on the subgroups of equal digits at place k − 1.
5. A subgroup of one returns. The numbers are distinct, so a subgroup of
   two or more differs at some lower place, and k ≥ 0 whenever a step is
   written.
6. The order produced is lexicographic on equal-length digit strings,
   which is numeric order.
7. It then writes `ord.next` on [x, its ordering steps] for the first
   three numbers. These inputs have at least two entries.

*Inserting.*

1. The first number starts the row with no step.
2. Each next number is compared with the placed ones from the greatest
   down by `compare_big` (L5), which never returns "=".
3. It writes `ins.decide_lower` on "<" and `ins.decide_here` on ">"
   (L7), then `ord.place` on [x, the row so far, the comparisons]. The
   comparisons run from the row's greatest down, each "<" but the last,
   which is ">" or reaches the row's start, and each is the true
   comparison of x with that member (L5). So `ord.place` is in bounds and
   gives the gap x goes in, counted from the row's start (table L7).
4. This is insertion sort, so the row is ascending.

Both methods end with `ans.state`, which has no bounds. ∎

## L8. A digit's value and the ratio of two

**Claim.** Let n be a whole number of 4 or 5 digits in which the digit
d ∈ 1..9 occurs exactly once, at place i. Then `digit_value(t, n, d)`
(`tools/catalog.py`):

- completes with inputs in tables L4 and L8;
- returns a cell of value d·10^i.

For a second such number m with d at place i + 1, `pv.place_ratio` on
(d·10^(i+1), d·10^i) is in bounds (table L8) and gives 10.

**Proof.**

1. `pv.split` charts n (L4).
2. `pv.place_of` gets the chart and d. Its bound is that d occurs in the
   chart exactly once, which holds by hypothesis. It returns i.
3. For i = 0 the cell itself is returned.
4. For 1 ≤ i ≤ 4 it writes `TERM[i]` on (d, i), and the `_term(i)` bound
   accepts that pair. The term is d·10^i.
5. For the ratio, d·10^(i+1) is a multiple of d·10^i, the quotient 10 is
   a power of ten, and both numbers written without trailing zeros are
   "d". ∎
