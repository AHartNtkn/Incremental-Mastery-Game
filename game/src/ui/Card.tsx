// A task in a card over the town. Tapping the bubble (which shows the cost and
// reward) opens it straight into the problem; it closes when it's over.
// Every problem is one of the skill's problems posed on its library component (interfaces/src/library/item.ts),
// a playground: any valid route passes, every drop is kept and undo is free.
// Building (theory/42): walk through the worked example with the player's own hands, try one with feedback
// (practice), then scored problems: two, and a third only if they disagree; the majority decides. Practice is a
// run of fresh problems, each answered once (theory/127): a wrong one is followed by a walk through its intended
// solution and then a fresh problem; the third wrong answer fails the lesson, which waits for a later day.
// Research: one scored problem. Stages show as dots, with one short line saying whether the current one counts
// (the player must be able to tell what happens next).

import { useEffect, useMemo, useRef, useState } from "react";
import { judge, scriptDrops, walkOf, type SkillItem } from "../../../interfaces/src/library/item";
import { posable } from "../../../interfaces/src/engine/skillfree";
import type { ContentPackage, Node } from "../content/schema";
import { Workspace, type Run } from "./Workspace";
import { outcomeOf } from "../core/blame";
import { gradeOf, pacesOf } from "../core/pace";
import { lessonVerdict, mergeOutcomes, voteOf } from "../core/lesson";
import type { Outcome } from "../core/game";
import { LESSON_WRONG_ANSWERS } from "../core/constants.generated";
import type { Exposure, UnitMem } from "../core/memory";
import { pickSeed } from "../core/problems";

type Stage = "walk" | "try" | "fix" | "count" | "missed" | "show";
/** An amount of inspiration, the currency learning earns (design.md "Two currencies, two jobs"). */
export const inspiration = (x: number) => `${(Math.round(x) || 0).toLocaleString()} ✨`;

export function Card(props: {
  pkg: ContentPackage;
  node: Node;
  kind: "build" | "research";
  /** Build: the lesson's merged outcome. Research: one outcome per problem. */
  onScored: (out: Outcome | Outcome[]) => void;
  /** Per item, the memory of each of its problems the player has met (GameState.problems). */
  problems: Record<string, Record<number, UnitMem>>;
  /** Game time in days, for the problems' recall. */
  now: number;
  /** Whether the player has learned a skill (its lesson passed): a problem with prerequisites of its own is
   *  posed only once all of them are (engine/skillfree.ts posable). */
  learned: (skill: string) => boolean;
  /** A problem was met, and how (note 129 §3): solved at a grade, or "again" when its solution was shown. */
  onMet: (item: string, seed: number, how: Exposure) => void;
  /** One kind sentence for a miss that says what happens next. */
  missedText: string;
  onClose: () => void;
}) {
  const { pkg, node, kind } = props;
  const item = pkg.items[node.item!] as SkillItem;
  const id = item.node;
  const units = useMemo(() => new Map(pkg.dag.nodes.map((n) => [n.id, n.newUnit])), [pkg]);
  // An attempt is judged by the subject's rules on its end state (item.ts judge); each skill's time against its
  // par on the posed problem grades its success (core/pace.ts), and blame and credit go to the skill each
  // record was made in (core/blame.ts).
  const outcome = (k: number, r: Run): Outcome => {
    const v = judge(item, k, r.end, pkg.rules!);
    return outcomeOf(item, v, (s) => units.get(s), pacesOf(r.drops, pkg.par?.[id], scriptDrops(item, k), id));
  };
  // Every problem posed is one the player has not met while the skill has one left, then the one least likely
  // recalled (note 129 §3): the worked example, each practice problem, each scored problem and each review, today
  // or on a later day. The worked example is problem 0. A posing is drawn from the memories as they stand plus the
  // card's earlier posings, held as met now, so no posing in this card picks a problem another one shows.
  const open = posable(item.draw, props.learned);
  const pose = (before: (number | undefined)[], walk = false): number => {
    if (walk && open(0)) return 0;
    const met: Record<number, UnitMem> = { ...props.problems[id] };
    for (const k of before) if (k !== undefined) met[k] = { s: Number.MAX_VALUE, d: 1, last: props.now };
    return pickSeed(item.problems.length - 1, met, props.now, open);
  };
  // the problems recorded so far: the worked example's as shown once it is on screen, each answered one by its
  // outcome; closing the card records the rest of what it showed as shown
  const recorded = useRef(new Set<number>());
  const settle = (k: number, how: Exposure) => {
    if (recorded.current.has(k)) return;
    recorded.current.add(k);
    props.onMet(id, k, how);
  };
  const solved = (out: Outcome): Exposure => (out.pass ? gradeOf(out.pace?.[node.unit]) : "again");
  // Practice may reopen the worked example; the practice problem stays as the player left it. Scored problems have
  // no such button (interfaces/README.md "The example uses the same tools").
  const [peek, setPeek] = useState(0);
  const [walk] = useState<number | undefined>(() => (kind === "build" ? pose([], true) : undefined));
  // the practice problems so far; all but the last were answered wrong (theory/127). The first is drawn when the
  // walkthrough ends, so skipping to the scored problems shows (and records) no practice problem.
  const [tries, setTries] = useState<number[]>([]);
  const tried = tries[tries.length - 1];
  const [counts, setCounts] = useState<number[]>([]);
  const posings = () => [walk, ...tries, ...counts];
  useEffect(() => { if (walk !== undefined) settle(walk, "again"); }, [walk]); // eslint-disable-line react-hooks/exhaustive-deps
  const close = () => {
    for (const k of posings()) if (k !== undefined) settle(k, "again");
    props.onClose();
  };
  const [results, setResults] = useState<Outcome[]>([]);
  const counting = counts[counts.length - 1];
  const [stage, setStageNow] = useState<Stage>(() => (kind === "build" ? "walk" : "count"));
  // entering practice or the scored problems with nothing posed there yet draws the first posing
  const setStage = (st: Stage) => {
    if (st === "try" && !tries.length) setTries([pose(posings())]);
    if (st === "count" && !counts.length) setCounts([pose(posings())]);
    setStageNow(st);
  };
  useEffect(() => { setStage(stage); }, []); // eslint-disable-line react-hooks/exhaustive-deps
  const stages: Stage[] = kind === "build" ? ["walk", "try", "count"] : ["count"];
  const dot: Stage = stage === "fix" ? "try" : stage;
  // the problem a miss is walked through on: the practice problem or the scored one just answered wrong
  const [missed, setMissed] = useState<number | undefined>();

  // A practice problem answered wrong is walked through from its start (interfaces/README.md "After a failed
  // problem"), then a fresh one is posed (design.md "Lessons have limits": a retry gives a new problem).
  // LESSON_WRONG_ANSWERS wrong answers in all, practice and scored together, fail the lesson, which waits for a
  // later day (design.md "Mastery learning").
  const wrongTries = tries.length - 1;
  const tryDone = (r: Run) => {
    const out = outcome(tried, r);
    settle(tried, solved(out));
    if (out.pass) return setStage("count");
    setMissed(tried);
    if (tries.length >= LESSON_WRONG_ANSWERS) {
      props.onScored(out);
      return setStage("missed");
    }
    setStage("fix");
  };
  const nextTry = () => {
    setTries((xs) => [...xs, pose(posings())]);
    setStage("try");
  };
  const scoredDone = (r: Run) => {
    const out = outcome(counting, r);
    settle(counting, solved(out));
    const all = [...results, out];
    setMissed(counting);
    let pass: boolean;
    if (kind === "build") {
      const v = lessonVerdict(all.map((x) => voteOf(node, x)), Math.max(0, tries.length - 1));
      if (v === "more") {
        setResults(all);
        setCounts((xs) => [...xs, pose(posings())]);
        return;
      }
      pass = v === "pass";
      // note 146: each passing scored problem's grade, and whether the skill was taught before them (the walkthrough
      // finished or a practice problem posed); a player who skipped the teaching was rated at first sight
      const items = all.filter((o) => o.pass).map((o) => gradeOf(o.pace?.[node.unit]));
      props.onScored({ ...mergeOutcomes(pass, all), items, taught: tries.length > 0 });
    } else {
      // a review is one FSRS rating: one scored problem (note 153)
      props.onScored(all);
      pass = all.every((o) => o.pass);
    }
    if (pass) close();
    else setStage("missed");
  };
  const busy = stage === "walk" || stage === "try" || stage === "fix" || stage === "count";
  // A player who already holds the skill may skip the worked example and practice and go straight to the scored
  // problems (design.md "Mastery learning").
  const skippable = kind === "build" && (stage === "walk" || stage === "try");
  const caption = stage === "walk" ? "Follow the steps."
    : stage === "try" ? (wrongTries === 0 ? `Your turn. Undo anything; ${LESSON_WRONG_ANSWERS} wrong answers end it for today.` : `A new one. ${LESSON_WRONG_ANSWERS - wrongTries === 1 ? "One more wrong answer ends" : `${LESSON_WRONG_ANSWERS - wrongTries} more wrong answers end`} it for today.`)
    : stage === "fix" ? "Not quite. Here's how it goes."
    : stage === "count" ? (counts.length > 1 ? "One more test problem." : kind === "build" ? "Now the test." : "")
    : stage === "show" ? "Here's how it goes." : "";
  const space = (k: number, mode: "free" | "walk", key: string, label: string, done: (r: Run) => void, lookBack?: () => void) => (
    <Workspace key={key} def={item.def} lib={item.lib} start={item.def.start(item.problems[k].givens)} mode={mode}
      walk={mode === "walk" ? { item, drops: walkOf(item, k) } : undefined} submitLabel={label} onLookBack={lookBack} onDone={done} />
  );

  return (
    <div className="veil" onClick={() => !busy && close()}>
      <section className="card wide" role="dialog" aria-label={node.title} onClick={(e) => e.stopPropagation()}>
        <header className="cardhead">
          <h2>{node.title}</h2>
          {busy && stages.length > 1 && <span className="dots" aria-hidden="true">{stages.map((s) => <i key={s} className={s === dot ? "on" : stages.indexOf(s) < stages.indexOf(dot) ? "done" : ""} />)}</span>}
          {!busy && <button className="ghost close" aria-label="Close" onClick={close}>×</button>}
        </header>
        {caption && !(stage === "try" && peek > 0) && <p className="stage">{caption}{skippable && <> <button className="ghost skip" onClick={() => setStage("count")}>Skip to the test</button></>}</p>}
        {item.prompt && <p className="prompt">{item.prompt}</p>}
        {stage === "walk" && walk !== undefined && space(walk, "walk", "walk", "Next", () => setStage("try"))}
        {stage === "try" && peek > 0 && walk !== undefined && (
          <>
            <p className="stage">The worked example. <button className="ghost" onClick={() => setPeek(0)}>Back to my problem</button></p>
            {space(walk, "walk", `peek${peek}`, "Got it", () => setPeek(0))}
          </>
        )}
        {stage === "try" && tried !== undefined && (
          <div hidden={peek > 0}>
            {space(tried, "free", `try${tries.length}`, "Next", tryDone, walk !== undefined ? () => setPeek((x) => x + 1) : undefined)}
          </div>
        )}
        {stage === "fix" && missed !== undefined && space(missed, "walk", `fix${tries.length}`, "Next", nextTry)}
        {stage === "count" && counting !== undefined && space(counting, "free", `count${counts.length}`, "Done", scoredDone)}
        {stage === "missed" && (
          <>
            <p className="say">{props.missedText}</p>
            <div className="actions">
              <button className="ghost" onClick={close}>Later</button>
              {missed !== undefined && <button className="primary" onClick={() => setStage("show")}>Show me how</button>}
            </div>
          </>
        )}
        {stage === "show" && missed !== undefined && space(missed, "walk", "show", "Close", close)}
      </section>
    </div>
  );
}
