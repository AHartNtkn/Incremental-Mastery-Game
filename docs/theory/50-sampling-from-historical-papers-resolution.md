# Sampling a target whose instruments are historical papers

> **Superseded** by [decisions.md, "2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code"](../decisions.md#2026-11-30-notes-that-state-game-or-pipeline-rules-are-records-the-rule-lives-in-its-code) (2026-11-30). The text below no longer applies; follow the pointer.

2026-11-26. Procedure only: no subject content. Answers four questions
that note 39 leaves open when the target is a classical text and its
instruments are examination papers no longer set. Under the decision of
2026-11-25 these are research questions. They arose in the Book I restart;
the application is in `content/euclid-book1/DOMAIN.md`.

## The questions

Note 39 assumes a publisher that tags each item (S3), a current
specification (S2), and a weighting of D taken from the forms (S1). Papers
set on a classical text differ in four ways.

1. The publisher's tag is often on a whole paper or on a run of questions
   (a syllabus line at the head of the paper, or a rubric naming which
   questions the candidates for one syllabus answer), not on each item.
   Many papers cover several parts of the text and tag nothing finer.
2. Some papers are set on a proper part of the declared scope (a range of
   the text's propositions only).
3. The instruments are discontinued, so no specification is current.
4. The papers mix three kinds of request that §7.9 item 7 weights
   separately: using the text's results, reproducing the text (its
   statements, and the proofs or constructions of its propositions), and
   new problems. Where a declaration has set those weights, each item needs
   a class, and nothing yet says how to assign it without judgment.

## Result

**H1. A tag may sit on a paper or on a run of items.** A syllabus line that
heads a paper or a section, and a rubric that names the questions
answered under one syllabus, are the publisher's alignment tags at that
grain. S3 applies at the finest grain the publisher gives: an item is in
scope when the finest tag that covers it is in the declared set. A form
on which no publisher tag separates in-scope items from the rest is
dropped whole, and the build records it as dropped with that reason.

*Why.* S3 asks for the publisher's own statement of which items serve which
target, so that no builder sorts items by reading them. A paper heading or
a rubric is exactly such a statement, made by the publisher before the
paper was set. Dropping an untagged form whole keeps the rest of S3: no
item is read against a name, and since the choice depends only on the
form's metadata, it does not change the frequencies within any kept form.

**H2. A paper set on a proper part of the scope is not a sample of the
target.** When a paper's tag names a strict subset of the declared scope,
leave the paper out under S1. A paper whose tag is a strict superset enters
only through finer tags (H1).

*Why.* S1 takes forms because they are drawn to represent the target. A
paper on a part of the scope represents a different target, the part, and
pooling it would over-weight that part by as many forms as were set on it.

**H3. For a discontinued instrument, the current specification is the
last.** For each publisher, take the administrations given under the last
version of the specification whose tags include the declared scope, as far
as forms of it can be found. A version is fixed by the paper's own headings
and rubrics, and it changes only when what they declare about the target
changes: which of its tags cover the declared scope, or the scope such a
tag names. A change in how many questions a run holds, in the wording of a
heading or rubric, or in a tag that does not cover the declared scope does
not start a new version. (Amended 2026-11-26 after domain review 1 of Book I: the first
text, "a change in a rubric that defines the in-scope run", read literally
made every paper its own version.) "Can be found" is made reproducible by
storing the search: the archive, the exact queries, the number of
documents each returned, and the rule that flagged a document as holding a
form. Every flagged form under the chosen version is taken.

*Why.* S2 restricts forms to the current specification because only those
estimate the current target. When no version is current, the last one is
the publisher's final statement of the target. A version is a statement of
the target, so only a change in what is declared to be examined separates
two versions. The number of questions in a run is the size of one form's
sample of the target, not the target; counting it as a version change
would split forms that sample the same target and shrink the pool S2 asks
for. Storing the search turns
"every form available" from a claim about the builder's diligence into a
procedure a second builder can rerun and get the same forms.

**H4. Class an item by matching its requested result against the text.**
Each item, or each part of an item that asks for its own result, gets
one class.

- *Reproducing:* the requested result is, up to lettering and wording, one
  of four things. (a) A statement of the text: a definition, postulate,
  axiom, enunciation or corollary. (b) The meaning of words the text uses:
  defining one of its terms, or telling two of them apart, whether or not
  the edition states the meaning. (c) The proof or construction of one of
  the text's statements (enunciations and corollaries alike) as the edition
  prints it. A proof the edition does not print, including one asked "after
  the manner of" a printed proof, is not under (c). (d) A request that names its result
  only by pointing at the text ("its corollaries", "Euclid's proof") is
  read in each admissible edition as what that edition prints there, and
  that reading is then classed by (a) to (c). A number or other value counts under (a) when
  it is the content of one of the text's statements.
- *Using or new:* everything else. These two are told apart only when a
  declaration weights them differently. Otherwise they are kept together,
  at the frequencies the forms give.

The text is fixed per publisher: the edition that publisher's syllabus
names, or, where it names none, the admissible editions: editions of the
text published on or before the administration whose content is consistent
with that publisher's papers (their references, and anything the papers'
own words presuppose the text contains). Each publisher's edition, or the
editions examined and the evidence that admits them, is declared in the
domain declaration. Publishers may follow different editions; each item is
classed against its own publisher's. A part is reproducing only if it
matches in every admissible edition; one admissible edition in which it does
not match makes it using or new, and its requested result is then the
reading of the editions in which it does not match (when those readings
differ, each is its own problem, and they share the part's weight equally).
~~The enunciations of the text's propositions and their numbering are common
to every edition, so a match against an enunciation holds in all of them;
only corollaries, printed proofs and pointer requests need editions
examined.~~ (Struck 2026-11-26 after domain review 3: reading the editions
showed rewording, renumbering and omitted proofs.) The editions examined
are the editions of the text among the documents of the stored search
(H3), each dated by the date that search gives, so two builders examine
the same list. Every part classed reproducing is matched against every
admissible edition, enunciations included. A request in a paper to define
or distinguish a term presupposes that the text uses it, so an edition
that does not use the term is not consistent with that publisher's papers.
When a request (or one reading of it) asks for several results, each is
its own requested result (note 39 S4) and they share that request's
weight equally. The class
is recorded on the item row. The declared weights then apply per class.
Within a class, each item keeps weight 1 (S1, S2), except that items a form
sets as alternatives ("answer either 8 or 9") share the weight of the one
slot equally. (Amended 2026-11-26 after domain review 1 of Book I.)

*Why.* §7.9 item 7 makes the weights of the three classes a design input,
so they cannot come from the forms. The forms still estimate the
distribution within each class. Matching a requested result against the
text's finite list of statements and propositions, and against the words
the text uses, is a test with a fixed reference, so two builders reach the
same class. Clause (b) does not depend on the edition because a request
for a meaning asks for recall of vocabulary whichever edition wrote it
down; tying it to the edition's wording would class the same request
differently across editions. It does not read the
text's headings or named concepts as input to the construction (§7.2). It
compares a problem's requested result with the source's statements, which
is how the class itself is defined. A part with its own requested result
is a separate problem (note 39 S4 stores one row per part), so it gets its
own class: an item that asks to prove a proposition and then a new
consequence of it has one reproducing part and one new part.

*Why the amendments.* The edition is a fact about each publisher's
candidates, so evidence from one publisher cannot fix another's. When the
evidence leaves the edition open, the reproducing class claims that the
requested result was printed in the candidate's text; a claim that fails in
some admissible edition is not established, and H4 classes by an
established match. Clause (c) covers corollaries because a corollary the
edition proves is text to recall exactly as an enunciation is; a proof the
edition does not print is a proof the candidate has to find, which is what
the using-or-new class means. Clause (d) reads a pointer in each edition
because the pointer has no content of its own: what the candidate was asked
for is what the candidate's text printed there, and that reading is classed
like any other request. When the readings differ, the parts read as new are
the ones a candidate of the publisher could have met as new problems, so
they are the problems D samples. (Clause (d) was first written as needing no
edition; domain review 2 showed that contradicts (c) and the every-edition
rule, and it was corrected the same day.) Alternatives share a slot because the form asks each candidate
for one of them: weight 1 each would give that slot twice the share the
form gives it, against S1's rule that the forms set the frequencies.

## What this changes

Note 39 gains a pointer to H1–H4 for subjects whose instruments are
historical papers. Note 15 §7.2 is unchanged. `procedure/check.py` is
unchanged. `items.csv` gains two columns: `tag_kept` (the S3 filter of
H1) and `class` (H4). `in_scope` keeps its meaning for the checks: the item
is in the support of D, that is, its tag is kept and its class has
positive weight. Only those items need a family.
