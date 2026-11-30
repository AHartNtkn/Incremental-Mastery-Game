# Theory review 2 of note 92 §4.3 (C4, who may change a tool)

**Reviewer:** Review the pipeline and records tools (independent)
**Reviewed:** 7a7625fa, answering review 1: note 92 §4.3, §2.4 (M6), §5's C4 row
**Governing:** as review 1
**Verdict:** pass

## Review 1 F1: fixed

§4.3 now gives the 41 hand-resolved merges with the three tool files (merge 0233dae8), as `m4.py` prints them at ce0885c7. It also concludes, correctly, that conflicts on tool files happened under the status quo too and so do not separate the options.

## Review 1 F2: fixed

The quality term is now stated as unmeasured, and the reason given is the one I measured:

- the attribution goes to the last commit before each review;
- the 60 defects come from 25 commits, 24 of them builders';
- only one other-thread change (715eb9ce) was ever the reviewed change.

The 0.15 and 0.02 rates are withdrawn. M6, attribution by blame of the fixed hunk, is added to §2.4 with its method, and the method can see other threads' defects.

The section no longer claims that A4's second exit decides C4. It rests C4 on Anthony's adoption, and it states when C4 reopens: when M6 shows other threads' changes are worse by more than the waiting is worth under I1. That is a usable condition.

## Outside this review's question

The decision entry's **Who:** line still reads "Claude, by derivation (note 92 §4.3); adopted by Anthony". Its **Why:** and the note both say the adoption is what the decision rests on, not the derivation. "By derivation" now conflicts with that. It is worth rewording to "proposed by Claude (note 92 §4.3); adopted by Anthony".
