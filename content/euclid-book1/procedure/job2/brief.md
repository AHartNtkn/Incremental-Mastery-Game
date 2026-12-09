# Job 2: divide worked solutions into steps (Euclid Book I)

Repository /home/user/Incremental-Mastery-Game (do NOT run git commit, pull, push, stash or checkout; the orchestrator commits). Subject folder content/euclid-book1/procedure/.

## What governs this work (read in the repository, follow exactly)
- procedure/P.md, section "Step 2: dividing": "Step 2: divide each worked solution into its steps", "One step, however it is written", "No circular solutions".
- procedure/tasks.md, job 2: you see the collected problems and their solutions, never where any came from.
- procedure/solutions.py docstring: the file you write, divided/<problem>.<solution>.json, field by field.
- CLAUDE.md: "Right, not plausible", "Would you be proud of it?".

## What you may read
Only content/euclid-book1/procedure/domain/collect/collected.json (your problems' entries, and other entries only to find the id of a collected problem a group of steps answers). Never open anything else under domain/ (sources.json, found/, problems.json, solve_these.json), nor the old solutions/, bank/ or tools/ of the earlier pipeline: they are not evidence and must not shape your division.

## What you do, for each solution in your list, one at a time
1. Read the problem (gives, asks) and the solution text in full.
2. Divide it into the steps a student takes (P step 2): a line that does several steps becomes several steps; a step the text skips is written as its own step; lines a learner could not do one without the other are one step. A group of steps that together answers another collected problem is one step with `answers` set to that problem's id, its steps not written out; find such a problem with `python3 content/euclid-book1/procedure/job2/find.py "<what is given>" "<what is asked>"`, which ranks collected problems by what they give and ask with letters set aside (collected problems are written in their own figure's letters, so a search by a result's usual name or by your text's letters misses them). Euclid's own propositions and their corollaries are all collected problems, so a step resting on one of them is an `answers` step: before your first solution, save the output of `python3 content/euclid-book1/procedure/job2/find.py --common` to a file and search it (it holds every problem with two or more solutions, which is most but not all of the propositions; a proposition with one collected solution is not in it); for every result a text cites or uses without proving it, look in that list first, then run find.py with the result written both in plain words and as a statement about a lettered figure, the way collected problems are written ("straight lines AB and CD cutting at E" / "angle AEC equal to angle DEB"), and grep collected.json for a word the result must use before calling it missing.
3. For each step write `works_on` ("given:<name>" or earlier step ids) and `produces` (values, figures and relations, in plain terms of the figure's letters, never the source's wording); `decides` only for a step that decides which step comes next or what a step works on; `answer` lists the steps whose results are what the problem asks.
4. Write divided/<problem>.<solution>.json and run `python3 procedure/solutions.py content/euclid-book1` from the repository root; fix every fault it reports for your files (it also reports undivided solutions of others: ignore those).
5. Read your file back against the text: every step the text takes or skips is there, nothing is added that the text does not do or need, nothing is circular. Then ask whether any part of it is something you aren't proud of; fix it.

A text may end with a few lines of a following remark that are not part of the solution: ignore them. If a text is otherwise not a solution of this problem as cut, do not divide it: report it as not_divided with its reason (see below). Job 1 recuts it.

## Rules the trial settled
- Where several collected problems give and ask the same thing, `answers` names the one with the smallest id, and the report lists the duplicates under "duplicates" for job 1 to merge.
- A step that uses only part of what a collected problem asks (the base angles of a proposition that also asks the angles under the base) answers that problem; `produces` names only the part used.
- A text that rests on ratio, proportion, similar figures or trigonometry is outside Book I's domain: do not divide it; report it as not_divided with reason "cites_outside" and name the result in notes. Job 1 drops it.
- Faults earlier divisions made that no reader catches, so check for them: a step that builds what the problem already gives (use the given instead); a result applied several times in one step (one step per use); a "similarly" case left as one step (write out its steps); a `works_on` that does not name what the step uses; two exclusive cases with no step that `decides` between them; a centre of a given circle used but never found (find it as a step unless the problem gives it).
- A step `produces` in the letters the problem's gives use. Where the text letters its figure differently, map its letters onto the gives' letters and say so in notes; where they can't be mapped, use the text's letters and say so.
- A step the text skips (including the other direction of a locus, or a construction the text only refers to) is written as its own step, since P step 2 asks for it; say in notes which steps you supplied. Never replace the text's method with another.
- A result applied a general number of times (once per side of an n-sided figure, once per point of division) is one step whose `produces` says it is applied to each; one step per use applies where the uses can be counted.
- `decides` names every later step that belongs to only one of the cases it decides, and each case's first step works on the deciding step.
- Where a text fits more than one not_divided reason, report cites_outside if it applies (job 1 drops such a text), and otherwise the first that applies in the list below; name the others in notes.
- not_divided, with one of these reasons: "other_item" (it solves another item, or runs into or opens with another item's text), "starts_mid" (it rests on points or results set up outside the text), "stops_early" (it stops before what the problem asks; stopping in a part the problem does not ask for is fine), "states_only" (it only states the result or points to a method), "analysis_only" (it assumes what is asked and never constructs or proves it), "two_methods" (it holds a second complete method, such as after "Otherwise thus"; job 1 splits it), "cites_outside" (see below), "illegible" (OCR has lost lines or letters so the steps cannot be followed without inventing them), "names_source" (it names an author, a work's title, an examination or a year; a bare page number or section number does not count).
- A text with an analysis followed by a synthesis is divided from the synthesis only; the analysis assumes the answer.
- A result inside the domain that the text cites and that find.py cannot find among the collected problems is one step with no `answers`; report it under "missing" in that solution's entry (the result in a few words and the wordings you tried), for job 1 to collect.
- A step whose result nothing later uses is left out, since the reader refuses it; say so in notes.

## Report
/tmp/pilot/div_<tag>.json (the orchestrator gives the tag and your list): {"<problem>.<solution>": {"status": "divided"|"not_divided", "reason": (not_divided only), "steps": n, "answers_used": [...], "missing": [{"result": "...", "tried": ["..."]}], "duplicates": [["smaller id", "other id"]], "notes": "..."}}. Reply with counts by status and reason, and any fault in the format or the reader, with no Book I content.
