# Simulations (recorded evidence, not a pipeline)

The scripts here and their outputs in `results/` come from before
[note 66](../docs/theory/66-tools-as-the-only-write-path-resolution.md) (tools are the only
write path). No stage declares them: most outputs were made with command-line arguments
that were never stored, and the scripts need numpy and scipy, which the pipeline does not
install. Read `results/` as the record of past runs cited by notes 10–14, not as files a
tool keeps current.

When a note relies on a result here as current, give that script a stage in the research
pipeline (`docs/theory/certificates/pipeline.json`) with its arguments, and rerun it there
(decision "Research certificates and game constants are written by stages (T7, T8)").
Note 13 cites `results/interval_harvest.txt` this way; it is the first candidate. The
research-certificates builder in `procedure/owners.json` owns that move.

The memory model's parameters that the game uses are no longer read from
`mastery_sim.py` by hand: they are chosen inputs in `game/constants.inputs.json`, which
cite this file as their source.
