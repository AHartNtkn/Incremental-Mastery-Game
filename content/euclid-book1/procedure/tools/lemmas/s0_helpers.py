"""Helpers for worker s0's lemmas and solutions (no lemma here)."""


def s0_fresh(t, k, avoid=""):
    """k letters no point of the trace (or `avoid`) is named by, in order; never R, which names the right
    angle in the step library's terms."""
    used = set(t.points) | set(t.coords) | set(t.__dict__.get("reserved", ())) | {"R"} | set(avoid) | set(t.__dict__.get("s0_avoid", ()))
    return trace.fresh(t, k, avoid=used, prefer="EFGHKLMNPQSTUVWXYZ")
