// A task in a card over the town. Tapping the bubble (which shows the cost and
// reward) opens it straight into the problem; it closes when it's over.
// Every problem is one of the skill's hand-made problems on its table (interfaces/src/library/problems.ts), a
// playground: any valid route passes, every drop is kept and undo is free.
// Building (design.md "What it is"): walk through the worked example with the player's own hands, do the fixed practice
// problems in order, then scored problems from the hard pool: two, and a third only if they disagree; the majority
// decides (theory/42). A practice problem answered wrong is followed by a walk through its solution, then the next one;
// the third wrong answer fails the lesson, which waits for a later day and then starts over.
// Research: one scored problem. Stages show as dots, with one short line saying whether the current one counts
// (the player must be able to tell what happens next).

import { useMemo, useState } from "react";
import { passes, solutionDrops, startOf, type Problem } from "../../../interfaces/src/library/problems";
import type { Kinds } from "../../../interfaces/src/library/table";
import type { ContentPackage, Node } from "../content/schema";
import { Workspace, type Run } from "./Workspace";
import { outcomeOf } from "../core/blame";
import { gradeOf, pacesOf, readMinutes } from "../core/pace";
import { lessonVerdict, mergeOutcomes, voteOf } from "../core/lesson";
import type { Outcome } from "../core/game";
import { LESSON_AGREEING_SCORED, LESSON_WRONG_ANSWERS } from "../core/constants.generated";
import type { Exposure, UnitMem } from "../core/memory";
import { pickProblem } from "../core/problems";

type Stage = "walk" | "try" | "fix" | "count" | "missed" | "show";
/** An amount of inspiration, the currency learning earns (design.md "Two currencies, two jobs"). */
export const inspiration = (x: number) => `${(Math.round(x) || 0).toLocaleString()} ✨`;

export function Card(props: {
  pkg: ContentPackage;
  node: Node;
  kind: "build" | "research";
  /** Build: the lesson's merged outcome. Research: one outcome per problem. */
  onScored: (out: Outcome | Outcome[]) => void;
  /** The memory of each of the skill's hard problems the player has met (GameState.problems). */
  met: Record<string, UnitMem>;
  /** Game time in days, for the problems' recall. */
  now: number;
  /** A hard problem was met, and how (note 129 §3): solved at a grade, or "again" when it wasn't. */
  onMet: (id: string, how: Exposure) => void;
  /** One kind sentence for a miss that says what happens next. */
  missedText: string;
  onClose: () => void;
}) {
  const { pkg, node, kind } = props;
  const { kinds } = pkg, { set } = pkg.lessons[node.id];
  const [units] = useState(() => new Map(pkg.dag.nodes.map((n) => [n.id, n.newUnit])));
  // Only the submitted table is judged; each skill's time against its par on the posed problem grades it (core/pace.ts).
  const outcome = (p: Problem, r: Run): Outcome => {
    const took = r.end.log.flatMap((x) => (x.step === "move" ? [] : [x.step.skill]));
    const paces = pacesOf(r.drops, solutionDrops(kinds, p).map((d) => d.skill), readMinutes(p.prompt, pkg.players!.wordsPerMinute), node.id);
    return outcomeOf(node.id, passes(kinds, p, r.end), took, paces, (s) => units.get(s));
  };
  // A scored problem is a hard one the player has not met while there is one, then the one least likely recalled
  // (design.md A5 "Which problem comes up"). Those this card has already posed count as fully recalled.
  const pose = (before: Problem[]): Problem => {
    const met = { ...props.met };
    for (const p of before) met[p.id] = { s: Number.MAX_VALUE, d: 1, last: props.now };
    const id = pickProblem(set.pool.map((p) => p.id), met, props.now);
    return set.pool.find((p) => p.id === id)!;
  };
  const [stage, setStage] = useState<Stage>(kind === "build" ? "walk" : "count");
  // the practice problems posed so far, in their fixed order, and how many were answered wrong
  const [tries, setTries] = useState(0);
  const [wrong, setWrong] = useState(0);
  // the scored problems posed so far, and the results of those answered
  const [counts, setCounts] = useState<Problem[]>(() => (kind === "build" ? [] : [pose([])]));
  const [results, setResults] = useState<Outcome[]>([]);
  const trying: Problem | undefined = set.practice[tries - 1], counting = counts[counts.length - 1];
  // Practice may reopen the worked example; the practice problem stays as the player left it. Scored problems have
  // no such button (interfaces/README.md "The example uses the same tools").
  const [peek, setPeek] = useState(0);
  // a submitted answer is being played out: it counts, so there is no skipping past it
  const [playing, setPlaying] = useState(false);
  // the problem a miss is walked through on
  const [missed, setMissed] = useState<Problem | undefined>();
  const test = () => { setCounts([pose([])]); setStage("count"); };
  const nextTry = () => {
    if (tries >= set.practice.length) return test();
    setTries(tries + 1);
    setStage("try");
  };
  // closing the card on a scored problem that wasn't answered records it as met
  const close = () => {
    if (stage === "count" && counting) props.onMet(counting.id, "again");
    props.onClose();
  };
  const stages: Stage[] = kind === "build" ? ["walk", "try", "count"] : ["count"];
  const dot: Stage = stage === "fix" ? "try" : stage;

  // LESSON_WRONG_ANSWERS wrong answers in all, practice and scored together, fail the lesson, which waits for a
  // later day (design.md "What it is").
  const tryDone = (r: Run) => {
    const out = outcome(trying!, r);
    if (out.pass) return nextTry();
    setMissed(trying);
    setWrong(wrong + 1);
    if (wrong + 1 >= LESSON_WRONG_ANSWERS) {
      props.onScored(out);
      return setStage("missed");
    }
    setStage("fix");
  };
  const scoredDone = (r: Run) => {
    const out = outcome(counting, r);
    props.onMet(counting.id, out.pass ? gradeOf(out.pace?.[node.unit]) : "again");
    const all = [...results, out];
    if (!out.pass) setMissed(counting);
    let pass: boolean;
    if (kind === "build") {
      const v = lessonVerdict(all.map((x) => voteOf(node, x)), wrong);
      if (v === "more") {
        setResults(all);
        setCounts([...counts, pose(counts)]);
        return;
      }
      pass = v === "pass";
      // note 146: each passing scored problem's grade, and whether the skill was taught before them (the walkthrough
      // finished or a practice problem posed); a player who skipped the teaching was rated at first sight
      const items = all.filter((o) => o.pass).map((o) => gradeOf(o.pace?.[node.unit]));
      props.onScored({ ...mergeOutcomes(pass, all), items, taught: tries > 0 });
    } else {
      // a review is one FSRS rating: one scored problem (note 153)
      props.onScored(all);
      pass = all.every((o) => o.pass);
    }
    if (pass) props.onClose();
    else setStage("missed");
  };
  const busy = stage === "walk" || stage === "try" || stage === "fix" || stage === "count";
  // A player who already holds the skill may skip the worked example and practice and go straight to the scored
  // problems (design.md "Mastery learning").
  const skippable = kind === "build" && !playing && (stage === "walk" || stage === "try");
  const left = LESSON_WRONG_ANSWERS - wrong;
  const caption = stage === "walk" ? "Follow the steps."
    : stage === "try" ? `Your turn: ${tries} of ${set.practice.length}. ${left === 1 ? "One more wrong answer ends" : `${left} ${wrong ? "more " : ""}wrong answers end`} it for today.`
    : stage === "fix" ? "Not quite. Here's how it goes."
    : stage === "count" ? (counts.length > LESSON_AGREEING_SCORED ? "One more test problem." : kind === "build" ? `Now the test: ${counts.length} of ${LESSON_AGREEING_SCORED}.` : "")
    : stage === "show" ? "Here's how it goes." : "";
  const space = (p: Problem, mode: "free" | "walk", key: string, label: string, done: (r: Run) => void, lookBack?: () => void) => (
    <Posed key={key} kinds={kinds} problem={p} skill={node.id} mode={mode} label={label} onLookBack={lookBack} onPlaying={setPlaying} onDone={done} />
  );

  return (
    <div className="veil" onClick={() => !busy && close()}>
      <section className="card wide" role="dialog" aria-label={node.title} onClick={(e) => e.stopPropagation()}>
        <header className="cardhead">
          <h2>{node.title}</h2>
          {busy && stages.length > 1 && <span className="dots" aria-hidden="true">{stages.map((s) => <i key={s} className={s === dot ? "on" : stages.indexOf(s) < stages.indexOf(dot) ? "done" : ""} />)}</span>}
          {!busy && <button className="ghost close" aria-label="Close" onClick={close}>×</button>}
        </header>
        {caption && !(stage === "try" && peek > 0) && <p className="stage">{caption}{skippable && <> <button className="ghost skip" onClick={test}>Skip to the test</button></>}</p>}
        {stage === "walk" && space(set.example, "walk", "walk", "Next", nextTry)}
        {stage === "try" && peek > 0 && (
          <>
            <p className="stage">The worked example. <button className="ghost" onClick={() => setPeek(0)}>Back to my problem</button></p>
            {space(set.example, "walk", `peek${peek}`, "Got it", () => setPeek(0))}
          </>
        )}
        {stage === "try" && trying && (
          <div hidden={peek > 0}>
            {space(trying, "free", `try${tries}`, "Done", tryDone, () => setPeek((x) => x + 1))}
          </div>
        )}
        {stage === "fix" && missed && space(missed, "walk", `fix${tries}`, "Next", nextTry)}
        {stage === "count" && counting && space(counting, "free", `count${counts.length}`, "Done", scoredDone)}
        {stage === "missed" && (
          <>
            <p className="say">{props.missedText}</p>
            <div className="actions">
              <button className="ghost" onClick={close}>Later</button>
              {missed && <button className="primary" onClick={() => setStage("show")}>Show me how</button>}
            </div>
          </>
        )}
        {stage === "show" && missed && space(missed, "walk", "show", "Close", close)}
      </section>
    </div>
  );
}

/** One problem of `skill` on its table: free, or its solution walked. */
function Posed(props: { kinds: Kinds; problem: Problem; skill: string; mode: "free" | "walk"; label: string; onLookBack?: () => void; onPlaying: (on: boolean) => void; onDone: (r: Run) => void }) {
  const { kinds, problem, skill, mode } = props;
  const start = useMemo(() => startOf(kinds, problem), [kinds, problem]);
  const walk = useMemo(() => (mode === "walk" ? { steps: solutionDrops(kinds, problem), skill } : undefined), [kinds, problem, skill, mode]);
  return (
    <div className="problem">
      {problem.prompt && <p className="prompt">{problem.prompt}</p>}
      <Workspace kinds={kinds} start={start} mode={mode} walk={walk} submitLabel={props.label} onLookBack={props.onLookBack} onPlaying={props.onPlaying} onDone={props.onDone} />
    </div>
  );
}
