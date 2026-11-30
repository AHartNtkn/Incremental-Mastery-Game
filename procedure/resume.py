"""Resumable stages (note 93 R2): a stage that works unit by unit keeps each unit's result, so a run
that is cut off (a job limit, a container that stops) loses only the unit in progress.

`pipeline.py run` passes PIPELINE_INPUTS_DIGEST to a stage's commands: one hash of every declared input
as it was when the run started, and PIPELINE_INPUTS_STATS, a file of each input's stat at the start. A
tool stamps each unit's output with the digest and skips units whose output already carries it.
write_json stamps a unit only while every input's stat is still its start stat: a unit computed while an
input was changed, even one put back afterwards, is written unstamped and recomputed by the next run, in a
run that finishes and in one that is cut off (pipeline reviews 18 and 19):

    import resume
    for fid in families:
        out = OUT / f"{fid}.json"
        if resume.done(out):
            print(f"{fid}: kept from an earlier run with the same inputs"); continue
        rec = certify(fid)
        resume.write_json(out, rec)          # the record with its stamp, written atomically

Run outside the pipeline (no digest in the environment), nothing is skipped and nothing is stamped,
so a scratch run never passes for a pipeline run. Residual: a unit's result is reused only when every
declared input is unchanged; a tool that reads an undeclared file can reuse a stale unit, which
`verify.py --full` (a clean rebuild) shows.
"""
import json, os, pathlib, tempfile

KEY = "inputs_digest"


def stat(path):
    """An input's stat as [mtime_ns, ctime_ns, size, inode], or None if it is missing. A write changes it
    even when the content is put back; ctime cannot be set back by the writer."""
    try:
        s = os.stat(path)
    except OSError:
        return None
    return [s.st_mtime_ns, s.st_ctime_ns, s.st_size, s.st_ino]


def inputs_unchanged():
    """True when every declared input still has the stat it had when the run started (or outside a run)."""
    f = os.environ.get("PIPELINE_INPUTS_STATS")
    if not f:
        return True
    try:
        start = json.loads(pathlib.Path(f).read_text())
    except (OSError, ValueError):
        return False
    return all(stat(p) == v for p, v in start.items())


def digest():
    """The stage's input digest, or None outside a pipeline run."""
    return os.environ.get("PIPELINE_INPUTS_DIGEST") or None


def done(path, key=KEY):
    """True if the JSON output at path was written by a run with the same inputs as this one."""
    d = digest()
    p = pathlib.Path(path)
    if d is None or not p.is_file():
        return False
    try:
        return json.loads(p.read_text()).get(key) == d
    except (ValueError, AttributeError):
        return False


def write_json(path, rec, key=KEY, **dump):
    """Write rec (a dict) to path with this run's stamp, atomically: a run killed mid-write leaves the old
    file or the new one, never half of one."""
    p = pathlib.Path(path)
    d = digest()
    if d is not None and inputs_unchanged():
        rec = {**rec, key: d}
    p.parent.mkdir(parents=True, exist_ok=True)
    dump.setdefault("indent", 1)
    dump.setdefault("default", str)
    fd, tmp = tempfile.mkstemp(dir=p.parent, prefix=f".{p.name}.")
    with os.fdopen(fd, "w") as f:
        f.write(json.dumps(rec, **dump) + "\n")
    os.replace(tmp, p)
    return p
