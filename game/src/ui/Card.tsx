// A task in a card over the town. Tapping the bubble (which shows the cost and
// reward) opens it straight into the problem; it closes when it's over.
// Building (theory/42): walk through one with the guide (the worked example),
// try one with feedback (practice), then scored items: two, and a third only
// if they disagree; the majority decides. Every item is a playground (decision
// 2026-12-01 "Items are playgrounds, not replays of one stored method"): any
// valid route passes, every move is kept and undo is free. Practice is a run of
// fresh instances, each answered once (theory/127, Math Academy's window counts
// fresh questions): a wrong one is followed by the guide's correction from the
// player's own attempt and then a fresh instance; the third wrong one fails the
// lesson, which waits for a later day, and blames the units its end state names. Research: one that counts. Stages
// show as dots, with one short line saying whether the current one counts
// (the player must be able to tell what happens next).
//
// Guide pacing: the guide's direction shows at once (delay 0), both in the
// walkthrough and in "Show me how". Note 25 C6b sets the delay by the
// information the commit-before-reveal race buys, less the waiting it costs;
// nothing in the game reads guide timing yet (game/README.md choice 11), so
// the race buys nothing and the delay is zero. Any later positive delay shows
// its countdown (ItemRunner).

import { useEffect, useRef, useState } from "react";
import { resolveItem, type ContentPackage, type Node } from "../content/schema";
import { scriptOf } from "../../../interfaces/src/engine/annotate";
import { correction, type Correction } from "../../../interfaces/src/engine/correction";
import { ItemRunner, type RunResult } from "./ItemRunner";
import { outcomeOf } from "../core/blame";
import { gradeOf, pacesOf } from "../core/pace";
import { lessonVerdict, mergeOutcomes, voteOf } from "../core/lesson";
import type { Outcome } from "../core/game";
import { reviewContinues, type ReviewTree } from "../core/review";
import { LESSON_WRONG_ANSWERS } from "../core/constants.generated";
import type { Exposure, UnitMem } from "../core/memory";
import { pickSeed, scoredSeeds as scoredDraw } from "../core/problems";
import { MAX_GUESS } from "../../../interfaces/src/engine/presentation";

type Stage = "walk" | "try" | "fix" | "count" | "missed" | "show";
const seed = () => 1 + Math.floor(Math.random() * 1_000_000);
/** An amount of inspiration, the currency study funds (decision 2026-11-26 "The learning currency is inspiration, not timber"). */
export const inspiration = (x: number) => `${(Math.round(x) || 0).toLocaleString()} ✨`;

export function Card(props: {
  pkg: ContentPackage;
  node: Node;
  kind: "build" | "research";
  dev: boolean;
  /** Build: the lesson's merged outcome. Research: one outcome per item. */
  onScored: (out: Outcome | Outcome[]) => void;
  /** Research: the review's item tree (theory/42 Q3). */
  reviewTree?: ReviewTree;
  /** Per item, the memory of each stored problem the player has met (GameState.problems). */
  problems: Record<string, Record<number, UnitMem>>;
  /** Game time in days, for the problems' recall. */
  now: number;
  /** A problem was met, and how (note 129 §3): solved at a grade, or "again" when its solution was shown. */
  onMet: (item: string, seed: number, how: Exposure) => void;
  /** One kind sentence for a miss that says what happens next. */
  missedText: string;
  onClose: () => void;
}) {
  const { pkg, node, kind } = props;
  const lesson = resolveItem(pkg, node.lessonItems[0]);
  const scoredId = (kind === "build" ? node.gateItems : node.reviewItems)[0];
  const scored = resolveItem(pkg, scoredId);
  // in a passed item, each skill's time against its par grades its success (src/core/pace.ts); a failed one
  // blames the units its end state names (src/core/blame.ts)
  const outcomeIn = (r: NonNullable<typeof scored>, id: string) => (x: RunResult) => outcomeOf(node, x.verdict.ok, x.log,
    pacesOf(x.verdict.ok, x.log, pkg.dag.items?.[id]?.par), x.verdict.ok ? undefined : r.item.judge?.(x.state));
  const outcome = scored ? outcomeIn(scored, scoredId) : (x: RunResult) => outcomeOf(node, x.verdict.ok, x.log);
  // Every problem posed is a stored one the player has not met, while the family has one left, then the one
  // least likely recalled (note 129 §3; instances.ts): the worked example, each practice instance, each scored
  // item and each review, today or on a later day. "Show me how" walks the problem just missed, on purpose.
  // Items with no stored instances keep a random seed. Each problem met is recorded with how it was met: the
  // worked example as shown ("again"), an answered one by its outcome, one left unanswered as shown.
  const met = useRef<Record<string, Record<number, UnitMem>>>({ ...props.problems });
  const pending = useRef<[string, number][]>([]);
  const shownNow = useRef<[string, number][]>([]);
  const pose = (id: string, shown = false) => {
    const it = resolveItem(pkg, id)?.item;
    const s = it?.at ? pickSeed(it.stored, met.current[id] ?? {}, props.now) : seed();
    // held as met at once, so no other posing in this card picks it again
    met.current[id] = { ...met.current[id], [s]: { s: Number.MAX_VALUE, last: props.now } };
    (shown ? shownNow : pending).current.push([id, s]);
    return s;
  };
  // a scored posing: the least-recalled problem, with the next-least-recalled ones beside it until the
  // product of their recalls is at most MAX_GUESS (theory/129 §3); one problem while an unmet one is left
  const poseScored = (id: string) => {
    const it = resolveItem(pkg, id)?.item;
    if (!it?.at || !it.group) return [pose(id)];
    const drawn = scoredDraw(it.stored, met.current[id] ?? {}, props.now, MAX_GUESS);
    const ss = drawn.length > 1 ? it.group(drawn).seeds : drawn;
    for (const s of ss) { met.current[id] = { ...met.current[id], [s]: { s: Number.MAX_VALUE, last: props.now } }; pending.current.push([id, s]); }
    return ss;
  };
  const settle = (id: string, s: number, how: Exposure) => {
    const k = pending.current.findIndex(([i, x]) => i === id && x === s);
    if (k >= 0) pending.current.splice(k, 1);
    props.onMet(id, s, how);
  };
  const solved = (out: Outcome): Exposure => (out.pass ? gradeOf(out.pace?.[node.unit]) : "again");
  useEffect(() => {
    for (const [id, s] of shownNow.current.splice(0)) props.onMet(id, s, "again");
  });
  // closing the card leaves its unanswered problems met as shown
  const close = () => {
    for (const [id, s] of pending.current.splice(0)) props.onMet(id, s, "again");
    props.onClose();
  };
  // Practice may look back at the worked example (Anthony, 2026-12-02 03:01; Math Academy does the same); the
  // practice problem stays as the player left it. Scored items have no look back: note 42 Q2 scores them unaided.
  const [peek, setPeek] = useState(0);
  const [walkSeed] = useState(() => (kind === "build" && lesson ? pose(node.lessonItems[0], true) : 0));
  // the practice instances posed so far, one seed each; all but the last were answered wrong (theory/127)
  const [trySeeds, setTrySeeds] = useState<number[]>(() => (kind === "build" && lesson ? [pose(node.lessonItems[0])] : []));
  const trySeed = trySeeds[trySeeds.length - 1];
  const [scoredSeeds, setScoredSeeds] = useState<number[][]>(() => [poseScored(scoredId)]);
  const [results, setResults] = useState<RunResult[]>([]);
  const countSeeds = scoredSeeds[scoredSeeds.length - 1];
  // several problems are one item posed at seed 0; one is the item at its seed
  const counted = scored && countSeeds.length > 1 && scored.item.group ? scored.item.group(countSeeds) : undefined;
  const countItem = counted?.item ?? scored?.item;
  const countSeed = counted && counted.seeds.length > 1 ? 0 : countSeeds[0];
  const [stage, setStage] = useState<Stage>(() =>
    kind === "build" && lesson && scriptOf(lesson.item, walkSeed).length ? "walk" : kind === "build" && lesson ? "try" : "count");
  const stages: Stage[] = kind === "build" ? ["walk", "try", "count"] : ["count"];
  const dot: Stage = stage === "fix" ? "try" : stage;
  const widget = (id: string) => pkg.dag.items?.[id]?.widget ?? pkg.dag.items?.[id]?.format;
  // a compiled item is drawn by the interfaces' renderer; a placeholder keeps the generic view. Compiled
  // items are told by their display, not their id: a grouped item's id is its members' ids (compile.ts together)
  const instrument = (it: { display?: unknown }) => (it.display ? pkg.instrument : undefined);
  const show = (id: string) => (s: any) => pkg.show?.(id, s) ?? (resolveItem(pkg, id)?.item as { show?: (s: any) => string })?.show?.(s) ?? "";

  // After a miss the guide resumes from the player's last failed attempt (note 25 C5): their sound commits
  // stay, and it directs the rest, explaining the steps of the skills they got wrong.
  const [fix, setFix] = useState<{ on: NonNullable<typeof scored>; seed: number; c: Correction } | undefined>();
  // A practice instance answered wrong is corrected by the guide from the player's attempt, then a fresh one
  // is posed; the LESSON_WRONG_ANSWERS-th wrong one fails the lesson, which waits for a later day (theory/127;
  // decision 2026-12-01 "A lesson ends at its third wrong answer, from Math Academy's question window").
  const wrongTries = trySeeds.length - 1;
  const tryDone = (r: RunResult) => {
    if (lesson) settle(node.lessonItems[0], trySeed, solved(outcomeIn(lesson, node.lessonItems[0])(r)));
    if (r.verdict.ok || !lesson) return setStage("count");
    const c = correction(lesson.catalog, lesson.item, trySeed, r.log);
    setFix({ on: lesson, seed: trySeed, c });
    if (trySeeds.length >= LESSON_WRONG_ANSWERS) {
      props.onScored(outcomeIn(lesson, node.lessonItems[0])(r));
      return setStage("missed");
    }
    if (c.script.length > 0) return setStage("fix");
    setTrySeeds((xs) => [...xs, pose(node.lessonItems[0])]);
  };
  const nextTry = () => {
    setTrySeeds((xs) => [...xs, pose(node.lessonItems[0])]);
    setStage("try");
  };
  const scoredDone = (r: RunResult) => {
    for (const s of counted?.seeds ?? countSeeds) settle(scoredId, s, solved(outcome(r)));
    const all = [...results, r];
    if (scored && countItem) setFix({ on: { ...scored, item: countItem }, seed: countSeed, c: correction(scored.catalog, countItem, countSeed, r.log) });
    let pass: boolean;
    if (kind === "build") {
      const v = lessonVerdict(all.map((x) => voteOf(node, outcome(x))));
      if (v === "more") {
        setResults(all);
        setScoredSeeds((xs) => [...xs, poseScored(scoredId)]);
        return;
      }
      pass = v === "pass";
      props.onScored(mergeOutcomes(pass, all.map(outcome)));
    } else {
      const outs = all.map(outcome);
      const sound = outs.map((o) => o.pass && Object.values(o.units).every(Boolean));
      if (props.reviewTree && reviewContinues(props.reviewTree, sound)) {
        setResults(all);
        setScoredSeeds((xs) => [...xs, poseScored(scoredId)]);
        return;
      }
      props.onScored(outs);
      pass = outs.every((o) => o.pass);
      if (pass) close();
      else setStage("missed");
      return;
    }
    if (pass) close();
    else setStage("missed");
  };
  const busy = stage === "walk" || stage === "try" || stage === "fix" || stage === "count";
  // A player who already holds the skill goes straight to the scored items (note 25 C6c, "advance the gate";
  // Anthony 2026-11-24 23:18). The release rule is unchanged: note 42's certificate bounds both conditional
  // errors uniformly over every teaching outcome, so it holds with the worked example and practice skipped.
  const skippable = kind === "build" && !!scored && (stage === "walk" || stage === "try");
  const caption = stage === "walk" ? "Follow the guide. This one doesn't count."
    : stage === "try" ? (wrongTries === 0 ? `Your turn. Undo anything; ${LESSON_WRONG_ANSWERS} wrong answers end it for today.` : `A new one. ${LESSON_WRONG_ANSWERS - wrongTries === 1 ? "One more wrong answer ends" : `${LESSON_WRONG_ANSWERS - wrongTries} more wrong answers end`} it for today.`)
    : stage === "fix" ? (fix?.c.restore.length ? "Not quite. Here's how it goes from where it went wrong." : "Not quite. Here's how it goes.")
    : stage === "count" ? (scoredSeeds.length > 1 ? "One more to decide. This one counts." : "This one counts.")
    : stage === "show" ? (fix?.c.restore.length ? "Here's how it goes from where it went wrong." : "Here's how it goes.") : "";

  return (
    <div className="veil" onClick={() => !busy && close()}>
      <section className="card" role="dialog" aria-label={node.title} onClick={(e) => e.stopPropagation()}>
        <header className="cardhead">
          <h2>{node.title}</h2>
          {busy && stages.length > 1 && <span className="dots" aria-hidden="true">{stages.map((s) => <i key={s} className={s === dot ? "on" : stages.indexOf(s) < stages.indexOf(dot) ? "done" : ""} />)}</span>}
          {!busy && <button className="ghost close" aria-label="Close" onClick={close}>×</button>}
        </header>
        {caption && !(stage === "try" && peek > 0) && <p className="stage">{caption}{skippable && <> <button className="ghost skip" onClick={() => setStage("count")}>Skip to the ones that count</button></>}</p>}
        {stage === "walk" && lesson && (
          <ItemRunner key="walk" catalog={lesson.catalog} item={lesson.item} mode="guide" seed={walkSeed} widget={widget(lesson.item.id)} instrument={instrument(lesson.item)} show={show(lesson.item.id)} dev={props.dev} submitLabel="Next" onDone={() => setStage("try")} />
        )}
        {stage === "try" && lesson && peek > 0 && (
          <>
            <p className="stage">The worked example. <button className="ghost" onClick={() => setPeek(0)}>Back to my problem</button></p>
            <ItemRunner key={`peek${peek}`} catalog={lesson.catalog} item={lesson.item} mode="guide" seed={walkSeed} widget={widget(lesson.item.id)} instrument={instrument(lesson.item)} show={show(lesson.item.id)} dev={props.dev} submitLabel="Got it" onDone={() => setPeek(0)} />
          </>
        )}
        {stage === "try" && lesson && (
          <div hidden={peek > 0}>
            <ItemRunner key={`try${trySeeds.length}`} catalog={lesson.catalog} item={lesson.item} mode="lesson" seed={trySeed} widget={widget(lesson.item.id)} instrument={instrument(lesson.item)} show={show(lesson.item.id)} dev={props.dev} submitLabel="Next" onLookBack={scriptOf(lesson.item, walkSeed).length ? () => setPeek((x) => x + 1) : undefined} onDone={tryDone} />
          </div>
        )}
        {stage === "fix" && fix && (
          <ItemRunner key={`fix${trySeeds.length}`} catalog={fix.on.catalog} item={fix.on.item} mode="guide" seed={fix.seed} resume={fix.c} widget={widget(fix.on.item.id)} instrument={instrument(fix.on.item)} show={show(fix.on.item.id)} dev={props.dev} submitLabel="Next" onDone={nextTry} />
        )}
        {stage === "count" && scored && (
          <ItemRunner key={`count${scoredSeeds.length}`} catalog={scored.catalog} item={countItem!} mode="test" seed={countSeed} widget={widget(scored.item.id)} instrument={instrument(scored.item)} show={show(scored.item.id)} dev={props.dev} onDone={scoredDone} />
        )}
        {stage === "missed" && (
          <>
            <p className="say">{props.missedText}</p>
            <div className="actions">
              <button className="ghost" onClick={close}>Later</button>
              {fix && fix.c.script.length > 0 && <button className="primary" onClick={() => setStage("show")}>Show me how</button>}
            </div>
          </>
        )}
        {stage === "show" && fix && (
          <ItemRunner key="show" catalog={fix.on.catalog} item={fix.on.item} mode="guide" seed={fix.seed} resume={fix.c} widget={widget(fix.on.item.id)} instrument={instrument(fix.on.item)} show={show(fix.on.item.id)} dev={props.dev} submitLabel="Close" onDone={close} />
        )}
      </section>
    </div>
  );
}
