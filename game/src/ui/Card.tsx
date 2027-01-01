// A task in a card over the town. Tapping what is on offer (which shows the cost and
// reward) opens it straight into the problem; it closes when it's over.
// Every problem is one of the skill's own, done on the board (interfaces/src/board/) or on a table of components
// (interfaces/src/library/problems.ts). Either way any valid route passes and undo is free.
// Building (design.md "Mastery learning"): walk through the worked example with the player's own hands, then solve an
// easy, a medium and a hard problem; after a wrong one among them, two more hard ones, without help (core/lesson.ts).
// Research: one hard problem. A wrong answer is always followed by a walk through that problem's solution. Marks show
// how far it has come and how each problem went.

import { useEffect, useMemo, useRef, useState } from "react";
import { passes, solutionDrops, startOf, type Problem as TableProblem } from "../../../interfaces/src/library/problems";
import { PosedBoard, WalkedBoard } from "../../../interfaces/src/board/Board";
import { isRight, type BoardProblem } from "../../../interfaces/src/board/problem";
import type { Kinds } from "../../../interfaces/src/library/table";
import type { ContentPackage, Node } from "../content/schema";
import { Workspace, type Run } from "./Workspace";
import { outcomeOf } from "../core/blame";
import { boardMinutes, gradeOf, pacesOf, readMinutes } from "../core/pace";
import { FIRST, isMore, lessonNext, lessonOutcome } from "../core/lesson";
import type { Outcome } from "../core/game";
import { LESSON_MORE } from "../core/constants.generated";
import type { Exposure, UnitMem } from "../core/memory";
import { pickProblem } from "../core/problems";

type Problem = TableProblem | BoardProblem;
type Stage = "example" | "solve" | "fix" | "over";
const MS_PER_MINUTE = 60_000;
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
  const { set } = pkg.lessons[node.id], wordsPerMinute = pkg.players!.wordsPerMinute;
  const [units] = useState(() => new Map(pkg.dag.nodes.map((n) => [n.id, n.newUnit])));
  // Only the submitted table is judged; each skill's time against its par on the posed problem grades it (core/pace.ts).
  const tableOutcome = (p: TableProblem, r: Run): Outcome => {
    const { kinds } = pkg;
    const took = r.end.log.flatMap((x) => (x.step === "move" ? [] : [x.step.skill]));
    const paces = pacesOf(r.drops, solutionDrops(kinds, p).map((d) => d.skill), readMinutes(p.prompt, wordsPerMinute), node.id);
    return outcomeOf(node.id, passes(kinds, p, r.end), took, paces, (s) => units.get(s));
  };
  // On the board the game can't tell which steps the player takes, so the whole time is the problem's own skill's.
  const boardOutcome = (p: BoardProblem, ok: boolean, minutes: number): Outcome =>
    ({ pass: ok, units: { [node.unit]: ok }, pace: { [node.unit]: { minutes, par: boardMinutes(p, wordsPerMinute) } } });
  // A hard problem is one the player has not met, while there is one, then the one least likely recalled
  // (design.md A5 "Which problem comes up"). Those this card has already posed count as fully recalled.
  const pose = (before: Problem[]): Problem => {
    const met = { ...props.met };
    for (const p of before) met[p.id] = { s: Number.MAX_VALUE, d: 1, last: props.now };
    const pool: Problem[] = set.pool, id = pickProblem(pool.map((p) => p.id), met, props.now);
    return pool.find((p) => p.id === id)!;
  };
  const [stage, setStage] = useState<Stage>(kind === "build" ? "example" : "solve");
  // the problem in hand, how each one before it went, and the hard ones posed so far
  const [now, setNow] = useState<Problem>(() => (kind === "build" ? set.easy : pose([])));
  const [results, setResults] = useState<Outcome[]>([]);
  const [hards, setHards] = useState<{ p: Problem; how: Exposure }[]>([]);
  // whether the worked example was walked, or opened again, before the first hard problem was answered
  const [taught, setTaught] = useState(false);
  // The first three problems may reopen the worked example; the problem stays as the player left it. The two more, and
  // research, have no such button (interfaces/README.md "The example uses the same tools").
  const [peek, setPeek] = useState(0);
  const passed = results.map((r) => r.pass), more = isMore(passed);
  const isHard = kind === "research" || lessonNext(passed) === "hard";
  const solve = (went: boolean[], before: Problem[]) => {
    const level = lessonNext(went);
    setNow(level === "easy" ? set.easy : level === "medium" ? set.medium : pose(before));
    setStage("solve");
  };
  const [mine, setMine] = useState<string>();
  const answered = (out: Outcome, text?: string) => {
    setMine(text);
    const all = [...results, out], went = all.map((x) => x.pass);
    const hard = isHard ? [...hards, { p: now, how: out.pass ? gradeOf(out.pace?.[node.unit]) : "again" as const }] : hards;
    if (isHard) props.onMet(now.id, hard[hard.length - 1].how);
    setResults(all);
    setHards(hard);
    const next = kind === "build" ? lessonNext(went) : out.pass ? "pass" : "fail";
    if (next === "pass" || next === "fail") props.onScored(kind === "build" ? lessonOutcome(next === "pass", all, hard.map((h) => h.how), taught) : all);
    if (!out.pass) setStage("fix");
    else if (next === "pass") props.onClose();
    else solve(went, hard.map((h) => h.p));
  };
  // after a miss's walk: on to the next problem, or the end
  const ended = kind === "research" || lessonNext(passed) === "fail";
  const goOn = () => (ended ? setStage("over") : solve(passed, hards.map((h) => h.p)));
  const marks = kind === "build" ? [undefined, ...FIRST, ...(more && passed.slice(0, FIRST.length).includes(false) ? Array<undefined>(LESSON_MORE).fill(undefined) : [])] : [];
  const at = stage === "example" ? 0 : stage === "solve" ? results.length + 1 : -1;
  const caption = stage === "example" ? "Follow the steps."
    : stage === "fix" ? "Not quite. Here's how it goes."
    : stage === "solve" && kind === "build" && more ? (results.length > FIRST.length ? "One left, on your own." : "Two more, on your own.") : "";
  const solving = (p: Problem, onShow?: () => void) =>
    "walk" in p ? <BoardProblemView problem={p} onShow={onShow} onDone={(ok, minutes, text) => answered(boardOutcome(p, ok, minutes), text)} />
      : <TableProblemView kinds={pkg.kinds} problem={p} skill={node.id} mode="free" label="Done" onLookBack={onShow} onDone={(r) => answered(tableOutcome(p, r))} />;
  const walking = (p: Problem, label: string, done: () => void, wrong?: string) =>
    "walk" in p ? <WalkedBoard walk={p.walk} mine={wrong} label={label} onDone={done} />
      : <TableProblemView kinds={pkg.kinds} problem={p} skill={node.id} mode="walk" label={label} onDone={done} />;

  return (
    <div className="veil" onClick={() => stage === "over" && props.onClose()}>
      <section className="card wide" role="dialog" aria-label={node.title} onClick={(e) => e.stopPropagation()}>
        <header className="cardhead">
          <h2>{node.title}</h2>
          {marks.length > 0 && <span className="dots" aria-hidden="true">{marks.map((_, i) => <i key={i} className={[i > FIRST.length ? "more" : "", i === at ? "on" : i === 0 ? "done" : passed[i - 1] === undefined ? "" : passed[i - 1] ? "done" : "miss"].join(" ")} />)}</span>}
          {stage === "over" && <button className="ghost close" aria-label="Close" onClick={props.onClose}>×</button>}
        </header>
        {caption && <p className="stage">{caption}{stage === "example" && <> <button className="ghost skip" onClick={() => solve([], [])}>I can already do this</button></>}</p>}
        {stage === "example" && <div key="example">{walking(set.example, "Next", () => { setTaught(true); solve([], []); })}</div>}
        {stage === "solve" && peek > 0 && (
          <>
            <p className="stage"><button className="ghost" onClick={() => setPeek(0)}>Back to my problem</button></p>
            <div key={`peek${peek}`}>{walking(set.example, "Got it", () => setPeek(0))}</div>
          </>
        )}
        {stage === "solve" && (
          <div key={`solve${results.length}`} hidden={peek > 0}>
            {solving(now, kind === "build" && !more ? () => { setPeek((x) => x + 1); if (!hards.length) setTaught(true); } : undefined)}
          </div>
        )}
        {stage === "fix" && <div key={`fix${results.length}`}>{walking(now, "Next", goOn, mine)}</div>}
        {stage === "over" && (
          <>
            <p className="say">{props.missedText}</p>
            <div className="actions"><button className="primary" onClick={props.onClose}>Close</button></div>
          </>
        )}
      </section>
    </div>
  );
}

/** One problem on the board, timed from when it appears to when it is handed in. */
function BoardProblemView(props: { problem: BoardProblem; onShow?: () => void; onDone: (ok: boolean, minutes: number, text: string) => void }) {
  const { problem } = props, since = useRef(0), took = useRef(0);
  useEffect(() => { since.current = Date.now(); }, []);
  const judge = (text: string) => { took.current = Date.now() - since.current; return isRight(problem, text); };
  return <PosedBoard posed={problem} ask={problem.ask} judge={judge} onShow={props.onShow} onDone={(text, ok) => props.onDone(ok, took.current / MS_PER_MINUTE, text)} />;
}

/** One problem of `skill` on its table: free, or its solution walked. */
function TableProblemView(props: { kinds: Kinds; problem: TableProblem; skill: string; mode: "free" | "walk"; label: string; onLookBack?: () => void; onDone: (r: Run) => void }) {
  const { kinds, problem, skill, mode } = props;
  const start = useMemo(() => startOf(kinds, problem), [kinds, problem]);
  const walk = useMemo(() => (mode === "walk" ? { steps: solutionDrops(kinds, problem), skill } : undefined), [kinds, problem, skill, mode]);
  return (
    <div className="problem">
      {problem.prompt && <p className="prompt">{problem.prompt}</p>}
      <Workspace kinds={kinds} start={start} mode={mode} walk={walk} submitLabel={props.label} onLookBack={props.onLookBack} onDone={props.onDone} />
    </div>
  );
}
