"""A lemma written beneath one step (Trace.use) is proved on its own figure, as a cited proposition's proof is
(Trace._cite): the points its inputs name and what is drawn between them. What its proof constructs ends with it,
so that two uses of lemmas in one solution never meet each other's constructions.

    with t.use(name, reason), s5_own_figure(t, inputs):
        ...the lemma's steps...
"""
import contextlib as _s5_contextlib


@_s5_contextlib.contextmanager
def s5_own_figure(t, inputs):
    saved = t._enter_figure(list(inputs), None)
    ok = False
    try:
        yield
        ok = True
    finally:
        t._leave_figure(saved, None, ok)
