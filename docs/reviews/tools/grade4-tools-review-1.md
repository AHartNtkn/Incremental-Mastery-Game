# Tool review 1: grade4-tools (rank stage)

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 13cdc8d6:
- `tools/rank.py` (new);
- `tools/translate.py`: record reads `ranks/`;
- `tools/certify.py`: resume wrap;
- `tools/catalog.py`: M7 W01-F2 and W11-F1;
- `tools/prove.py`: `rank` entries;
- the five proofs' "Ranking of the copy step";
- `pipeline.json` and `TRANSLATE.md` §4.

**Governing:** decision 2026-11-30 "Grade 4 ranks drag templates whose responses leave R_T in a rank stage after certify"; note 78 rule 4; note 93 R2; CLAUDE.md rule 12
**Verdict:** fail

## What holds

- **rank.py implements rule 4's law** as the decision states it. R_T is the
  union of the certificates' results. At each context, W = V ∩ R_T and
  e = 1 − a/|W|. Families certified by enumeration are enumerated again
  over certify.py's support (`CE.instances(cls, limit, True)`, the same
  `LARGER` limits).
- **The record reads it correctly.**
  - It uses the rank stage's least where a family's responses leave R_T,
    and the certificate's least evidence elsewhere.
  - It refuses a template that has responses outside R_T but no rank entry.
  - `ranks/*.json` is a declared input of record.
- **certify.py's resume wrap** follows note 93 R2's pattern, `done` before
  the family and `write_json` after it, and `/procedure/resume.py` is
  declared as an input.
- **The generator fixes are right.**
  - FracCompareTest no longer drops an equal pair drawn false. It shows a
    false < or >, which keeps the declared box.
  - MulThenAdd now draws p1 = p2, which the declared box includes, and the
    story and both methods still read correctly.
- **verify.py** reports 0 errors.

## F1. Two proofs state a least ranking that instances in Θ refute

The coordinator asked whether the "Not yet argued" sections leave the
proofs incomplete. They do. Each proof states the copy step's least e over
Θ and says it is "the least the replays show". `rank.py` checks that value
only against replays: the bank, the witnesses, and one representative per
cell. That is a sample, not a proof, and for two families it misses
instances that go lower.

I drew instances from each family's own generator and ran `rank.least_at`
on them with R_T from the stored certificates (copy: 0 to 9):

| family | stated least | least found | instance |
|---|---|---|---|
| dec_closest | 2/3 | **0.5** | x = 0.98, cands 0.09, 0.57, 0.42 |
| closest_left | 2/3 | **0.5** | goal 660, done 60 and 173, cands 350, 400, 450, 500 |
| add_multi | 0.5 | 0.5 | (100,000 draws) |
| sub_multi | 0.5 | 0.667 | (100,000 draws; the witness gives 0.5) |
| estimate_total | 0.5 | 0.5 | (3,000 draws) |

In the dec_closest instance, the copy step's shown whole numbers are
{98, 100, 8, 9, 18}, so W = {8, 9}, a = 1 and e = 1/2. Yet
`rank.by_proof("dec_closest")` replays 404 instances and reports no
failure, and so does closest_left's run. So with the stored proofs, the
rank stage writes 2/3 for both families, and the record ranks their copy
template above what Θ supports.

This is the case CLAUDE.md rule 12 rules out: a value the procedure
determines (a certificate's least) rests on neither a construction nor a
proof. The add_multi, sub_multi and estimate_total values are not refuted
here, but they rest on the same unproven sentence.

**To pass:** make each of the five leasts a computed value or a proven
one. Either derive it in the proof from the chart's shape, or enumerate
the rank over the family's support as the enumeration families do. Then
correct dec_closest's and closest_left's leasts.

## F2. A refused rank run passes when it is run again (note 93 R2)

`rank.main` calls `resume.write_json(out, rec)` for a family before it
checks that family's failures. It raises `SystemExit` only after the loop.
So a refused run leaves a stamped `ranks/<fid>.json` that carries
`failures` and the refuted stated least. A rerun with the same inputs skips
that family as "kept from an earlier run", collects no failures, and
passes. `translate.record` reads only `["rank"]`, so it then takes the
refuted value.

I measured it with OUT pointed at the scratchpad, one family, a stated
least of 0.9, and `PIPELINE_INPUTS_DIGEST` set:

```
run 1: dec_closest copy|slot-fill 0.9 ... refused: a replay gives e = 0.667, below the proof's least 0.9
run 2: dec_closest kept from an earlier run with the same inputs ... passed
```

This is the defect pipeline review 19 found in the resume pattern: a kept
unit must be one that would pass. certify.py does not have it, because its
failures stay in the certificate, which the later checks read.

**To pass:** do not stamp a family whose failures are not empty (write it
unstamped, or not at all). Or re-raise the stored failures when a kept
family is skipped. Also make the record refuse a rank file that has
failures.

## Also (not counted)

- `procedure/owners.json`'s grade4-tools entry lists the stages trace,
  types, certify and record. It does not list grade4/rank.
- The full chain now running will reach rank with these proofs. It will
  pass, and it will write 2/3 for dec_closest and closest_left (F1).
