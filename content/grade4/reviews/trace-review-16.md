# Trace review 16 (P step 2)

Independent reviewer, 2026-11-26, reading the bank after the rework for
[review 15](trace-review-15.md). Findings as reported, condensed;
dispositions follow.

## Findings: the bank does not pass yet (narrowly)

No Severe findings. Every answer recomputed is right.

### Medium

- **M-1.** The divide-or-recall choice is offered before `div.self`
  (MCAS-2024-29, MCAS-2026-36, NYSTP-2026-17) and missing before
  `th_missing`'s ÷ 10; NYSTP-2026-17 works out an answer its first step
  states.
- **M-2.** The `other_rectangle` divide route tests by recall, then
  divides.
- **M-3.** "Each tenth is ten hundredths" not traced for MCAS-2025-21.
- **M-4.** Doubling keyed three ways (judgment).

### Low

- **L-1.** Three test instances stored false, against items 2 and 51.
- **L-2.** The common numerator computed twice.
- **L-3.** A place found and not used (MCAS-2024-38).
- **L-4.** Heavy but sound routes (judgment).

### Recheck of review 15's dispositions

S-1, M-1, M-3, M-4, L-1 to L-4 hold; M-2 and L-5 partly (M-1, M-2 above).

## Dispositions

| # | Disposition |
|---|---|
| M-1 | Fixed (LOG 75). |
| M-2 | Fixed (LOG 75). |
| M-3 | Fixed (LOG 75). |
| M-4 | Kept, with the reason (LOG 75). |
| L-1 | Fixed (LOG 75). |
| L-2 | Fixed (LOG 75). |
| L-3 | Kept, with the reason (LOG 75). |
| L-4 | Kept (LOG 75). |
