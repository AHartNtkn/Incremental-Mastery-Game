# Tool review 4: procedure-p

**Reviewer:** Review the pipeline and records tools (W8)
**Reviewed:** 32122e3 (decision "A problem is a written anchor exactly when its family is outside the domain support; the session setup is kernel")
**Verdict:** pass

## Review 3 F1: fixed

`bank()` now refuses both directions:
- a problem whose family no in-scope item names, but which lacks `written_anchor`;
- a problem marked `written_anchor` whose family is in D's support.

I repeated review 3's probe in a scratch copy of Book I:
- **Strip the mark from a problem in an anchor family:** refused ("…which no in-scope item names, but is not marked written_anchor").
- **Mark a problem in a sampled family:** refused ("…is marked written_anchor but its family … is in D's support").

Keying the rule to D's support rather than to membership of anchor_families.json is right. Note 15 §7.3 step 4 defines a written anchor by the support. Grade 4 keeps its written anchors in domain/families.json, so a rule keyed to the file would have missed them.

If the domain's files are missing, the support is empty and every problem is refused. That is loud, not silent.

147 procedure tests pass. Both subjects' checks pass, and `verify.py` reports 0 errors.
