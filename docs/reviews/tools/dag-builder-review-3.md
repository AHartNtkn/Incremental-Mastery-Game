# Tool review: `dag-builder` (review 3)

**Verdict: fail, still on W3 alone.** The stage has never run through
`pipeline.py`. Both changes reviewed here do what they claim; one finding
below is about where the equivalences are declared.

Reviewed at the coordinator's request:

- `c3e90ee6`: C12, a publish that would strand saved towns is refused
  (CLAUDE.md rule 15).
- `c423c784`: declared registry equivalences are read from
  `translation.json` (note 35 L1, note 67 C5).

Reviewer: "Review the item, gates and graph tools". Own tests: all pass.

## C12: the refusal of a publish that strands saved towns works as stated

I called `dag.publish_check` directly on a previous graph, with units
`a` and `b`, node `a` with components `[a]` and node `F` with components
`[a, b]`:

| New graph | Result |
|---|---|
| Unit `b` renamed to `b2`, and `F`'s components with it | refused: "unit b is dropped or renamed; node F's components change" |
| Unit `b` renamed in `units` only, nodes unchanged | refused: "unit b is dropped or renamed" |
| `F`'s components changed to `[a]` | refused: "node F's components change from ['a', 'b'] to ['a']" |
| Node `F` dropped | refused: "node F is dropped or renamed" |
| A node and a unit added, everything kept | accepted |
| `fresh-start.json` abandons another hash | refused, and the message says why |
| `fresh-start.json` abandons the right hash with no `why` | refused |
| `fresh-start.json` abandons the right hash with a `why` | accepted |

So the refusal catches the two cases the coordinator asked about, a
renamed unit id and a kept node whose components changed, as well as a
dropped node. `run()` checks before writing. When the stored `dag.json`
is missing, the ledger's recorded hash stands in. A node whose `newUnit`
changes while its id and components are kept is accepted. That matches
rule 15, which names ids and components, and `newUnit` is always one of
the components.

**Residual**, stated in note 67 §6 and confirmed: deleting `dag.json`
together with its ledger record removes the comparison. The comparison
is also with the graph stored in the working tree, not with the last
pushed graph. These agree as long as every earlier run was itself
checked.

## C5: declared equivalences

`build` merges only the declared pairs into one class. It refuses a
declaration that:

- names a family with no compiled item;
- names the family itself;
- chains through a family that is itself declared equivalent.

`run` refuses a declaration with no `why`. Any undeclared cycle is still
refused. This follows L1 ("identify aliases only under declared registry
equivalences").

**Finding R3-1: the declaration is outside the kernel.** Grade 4 declares
its one equivalence (`equiv_denominator` as `equiv_numerator`) in
`SAME_TASK`, a constant in `content/grade4/procedure/tools/translate.py`.
The record stage copies it into `translation.json`.

- `translate.py` is not a kernel file. The subject class covers only
  `productions.py` and `pipeline.json`.
- So one added line there silences any containment cycle, and needs no
  decision and no blessing. The text treats such a cycle as a
  construction error (§7.13 item 2; L2).
- L1 names the registry, and the registry is the productions and plans.

The `why` given for the current pair is substantive, and I see nothing
wrong with this declaration. The gap is that nothing guards the next one.
For a pass, put the declarations where a change needs a blessing:
`productions.py`, a kernel-listed file, or `translate.py` added to the
subject class. This belongs to the grade 4 tools and the kernel's
owners. The dag builder can only read wherever it is put.

## Still open

- **F4 (W3):** the dag stage has never run through `pipeline.py`. It is
  still blocked upstream: record, the kit, interfaces and gates.
