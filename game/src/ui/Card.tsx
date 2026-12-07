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
import type { Item } from "../../../interfaces/src/engine/types";
import { MAX_GUESS } from "../../../interfaces/src/engine/presentation";
import { posable } from "../../../interfaces/src/engine/skillfree";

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
  const lesson = resolveItem(pkg, node.lessonItems[0]);
  const scoredId = (kind === "build" ? node.gateItems : node.reviewItems)[0];
  const scored = resolveItem(pkg, scoredId);
  // in a passed item, each skill's time against its par grades its success (src/core/pace.ts); a failed one
  // blames the units its end state names (src/core/blame.ts)
  const outcomeIn = (r: NonNullable<typeof scored>, id: string) => (x: RunResult) => outcomeOf(node, x.verdict.ok, x.log,
    pacesOf(x.verdict.ok, x.log, pkg.dag.items?.[id]?.par), x.verdict.ok ? undefined : r.item.judge?.(x.state));
  // Every problem posed is a stored one the player has not met, while the family has one left, then the one
  // least likely recalled (note 129 §3; instances.ts): the worked example, each practice instance, each scored
  // item and each review, today or on a later day. "Show me how" walks the problem just missed, on purpose.
  // Items with no stored instances keep a random seed. Each problem met is recorded with how it was met: the
  // worked example as shown ("again"), an answered one by its outcome, one left unanswered as shown.
  // A posing is the item run (a group of stored problems compiled side by side, or the item at one seed) and
  // the stored problems it poses, each recorded as met (note 129 §3, theory/136). The worked example is the
  // item's own group (seed 0); every other posing is drawn by scoredSeeds: each member's answer class at
  // random, then that class's least-recalled problem, until a player without the skill passes the posing
  // with at most MAX_GUESS (practice is drawn the same way, so it poses what the scored items pose). A
  // posing is drawn from the memories as they stand plus the card's earlier posings, held as met now, so
  // drawing is free of side effects and no posing in this card picks a problem another one shows.
  type Posing = { id: string; item: Item<any>; seed: number; seeds: number[] };
  const pose = (id: string, before: (Posing | undefined)[], walk = false): Posing => {
    const it = resolveItem(pkg, id)?.item as Item<any> | undefined;
    const met: Record<number, UnitMem> = { ...props.problems[id] };
    for (const q of before) if (q?.id === id) for (const s of q.seeds) met[s] = { s: Number.MAX_VALUE, last: props.now };
    if (!it?.at) { const s = seed(); return { id, item: it!, seed: s, seeds: [] }; }
    if (walk) return { id, item: it, seed: 0, seeds: it.members ?? [0] };
    const open = it.draw ? posable(it.draw, props.learned) : () => true;
    if (it.draw && it.group) {
      const drawn = scoredDraw(it.draw, met, props.now, MAX_GUESS, open);
      const g = drawn.length > 1 ? it.group(drawn) : undefined;
      return g && g.seeds.length > 1 ? { id, item: g.item, seed: 0, seeds: g.seeds } : { id, item: it, seed: drawn[0], seeds: drawn.slice(0, 1) };
    }
    const s = pickSeed(it.stored, met, props.now, open);
    return { id, item: it, seed: s, seeds: [s] };
  };
  // the problems recorded so far: the worked example's as shown once it is on screen, each answered one by its
  // outcome; closing the card records the rest of what it showed as shown
  const recorded = useRef(new Set<string>());
  const settle = (id: string, s: number, how: Exposure) => {
    const key = `${id}@${s}`;
    if (recorded.current.has(key)) return;
    recorded.current.add(key);
    props.onMet(id, s, how);
  };
  const solved = (out: Outcome): Exposure => (out.pass ? gradeOf(out.pace?.[node.unit]) : "again");
  // Practice may look back at the worked example (the project lead, 2026-12-02 03:01; Math Academy does the same); the
  // practice problem stays as the player left it. Scored items have no look back: note 42 Q2 scores them unaided.
  const [peek, setPeek] = useState(0);
  const [walk] = useState<Posing | undefined>(() => (kind === "build" && lesson ? pose(node.lessonItems[0], [], true) : undefined));
  // the practice posings so far; all but the last were answered wrong (theory/127). The first is drawn when the
  // walkthrough ends, so skipping to the scored items shows (and records) no practice problem.
  const [tries, setTries] = useState<Posing[]>([]);
  const tried = tries[tries.length - 1];
  const [counts, setCounts] = useState<Posing[]>([]);
  const posings = () => [walk, ...tries, ...counts];
  useEffect(() => { if (walk) for (const s of walk.seeds) settle(walk.id, s, "again"); }, [walk]);
  // closing the card leaves its unanswered problems met as shown
  const close = () => {
    for (const q of posings()) if (q) for (const s of q.seeds) settle(q.id, s, "again");
    props.onClose();
  };
  const [results, setResults] = useState<RunResult[]>([]);
  const counting = counts[counts.length - 1];
  // the k-th scored attempt is judged by the item it was posed on (a drawn group is an item of its own)
  const outcome = (x: RunResult, k: number) => scored ? outcomeIn({ ...scored, item: counts[k].item }, scoredId)(x) : outcomeOf(node, x.verdict.ok, x.log);
  const [stage, setStageNow] = useState<Stage>(() =>
    kind === "build" && lesson && walk && scriptOf(walk.item, walk.seed).length ? "walk" : kind === "build" && lesson ? "try" : "count");
  // entering practice or the scored items with nothing posed there yet draws the first posing
  const setStage = (st: Stage) => {
    if (st === "try" && !tries.length && lesson) setTries([pose(node.lessonItems[0], posings())]);
    if (st === "count" && !counts.length && scored) setCounts([pose(scoredId, posings())]);
    setStageNow(st);
  };
  useEffect(() => { setStage(stage); }, []);
  const stages: Stage[] = kind === "build" ? ["walk", "try", "count"] : ["count"];
  const dot: Stage = stage === "fix" ? "try" : stage;
  const widget = (id: string) => pkg.dag.items?.[id]?.widget ?? pkg.dag.items?.[id]?.format;
  // a compiled item is drawn by the interfaces' renderer; anything else keeps its own view. Compiled
  // items are told by their display, not their id: a grouped item's id is its members' ids (compile.ts together)
  const instrument = (it: { display?: unknown }) => (it.display ? pkg.instrument : undefined);
  const show = (id: string) => (s: any) => pkg.show?.(id, s) ?? (resolveItem(pkg, id)?.item as { show?: (s: any) => string })?.show?.(s) ?? "";

  // After a miss the guide resumes from the player's last failed attempt (note 25 C5): their sound commits
  // stay, and it directs the rest, explaining the steps of the skills they got wrong.
  const [fix, setFix] = useState<{ on: NonNullable<typeof scored>; seed: number; c: Correction } | undefined>();
  // A practice instance answered wrong is corrected by the guide from the player's attempt, then a fresh one
  // is posed; the LESSON_WRONG_ANSWERS-th wrong one fails the lesson, which waits for a later day (theory/127;
  // decision 2026-12-01 "A lesson ends at its third wrong answer, from Math Academy's question window").
  const wrongTries = tries.length - 1;
  const tryDone = (r: RunResult) => {
    const tryOutcome = lesson ? outcomeIn({ ...lesson, item: tried.item }, node.lessonItems[0])(r) : undefined;
    if (tryOutcome) for (const s of tried.seeds) settle(node.lessonItems[0], s, solved(tryOutcome));
    if (r.verdict.ok || !lesson) return setStage("count");
    const c = correction(lesson.catalog, tried.item, tried.seed, r.log);
    setFix({ on: { ...lesson, item: tried.item }, seed: tried.seed, c });
    if (tries.length >= LESSON_WRONG_ANSWERS) {
      props.onScored(tryOutcome!);
      return setStage("missed");
    }
    if (c.script.length > 0) return setStage("fix");
    setTries((xs) => [...xs, pose(node.lessonItems[0], posings())]);
  };
  const nextTry = () => {
    setTries((xs) => [...xs, pose(node.lessonItems[0], posings())]);
    setStage("try");
  };
  const scoredDone = (r: RunResult) => {
    for (const s of counting.seeds) settle(scoredId, s, solved(outcome(r, counts.length - 1)));
    const all = [...results, r];
    if (scored) setFix({ on: { ...scored, item: counting.item }, seed: counting.seed, c: correction(scored.catalog, counting.item, counting.seed, r.log) });
    let pass: boolean;
    if (kind === "build") {
      const v = lessonVerdict(all.map((x, k) => voteOf(node, outcome(x, k))));
      if (v === "more") {
        setResults(all);
        setCounts((xs) => [...xs, pose(scoredId, posings())]);
        return;
      }
      pass = v === "pass";
      // note 146: each passing scored item's grade, and whether the skill was taught before them (the walkthrough
      // finished or a practice problem posed); a player who skipped the teaching was rated at first sight
      const outs = all.map(outcome);
      const items = outs.filter((o) => o.pass).map((o) => gradeOf(o.pace?.[node.unit]));
      props.onScored({ ...mergeOutcomes(pass, outs), items, taught: tries.length > 0 });
    } else {
      const outs = all.map(outcome);
      const sound = outs.map((o) => o.pass && Object.values(o.units).every(Boolean));
      if (props.reviewTree && reviewContinues(props.reviewTree, sound)) {
        setResults(all);
        setCounts((xs) => [...xs, pose(scoredId, posings())]);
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
  // The project lead 2026-11-24 23:18). The release rule is unchanged: note 42's certificate bounds both conditional
  // errors uniformly over every teaching outcome, so it holds with the worked example and practice skipped.
  const skippable = kind === "build" && !!scored && (stage === "walk" || stage === "try");
  const caption = stage === "walk" ? "Follow the guide. This one doesn't count."
    : stage === "try" ? (wrongTries === 0 ? `Your turn. Undo anything; ${LESSON_WRONG_ANSWERS} wrong answers end it for today.` : `A new one. ${LESSON_WRONG_ANSWERS - wrongTries === 1 ? "One more wrong answer ends" : `${LESSON_WRONG_ANSWERS - wrongTries} more wrong answers end`} it for today.`)
    : stage === "fix" ? (fix?.c.restore.length ? "Not quite. Here's how it goes from where it went wrong." : "Not quite. Here's how it goes.")
    : stage === "count" ? (counts.length > 1 ? "One more to decide. This one counts." : "This one counts.")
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
        {stage === "walk" && lesson && walk && (
          <ItemRunner key="walk" catalog={lesson.catalog} item={walk!.item} mode="guide" seed={walk!.seed} widget={widget(lesson.item.id)} instrument={instrument(lesson.item)} show={show(lesson.item.id)} dev={props.dev} submitLabel="Next" onDone={() => setStage("try")} />
        )}
        {stage === "try" && lesson && peek > 0 && (
          <>
            <p className="stage">The worked example. <button className="ghost" onClick={() => setPeek(0)}>Back to my problem</button></p>
            <ItemRunner key={`peek${peek}`} catalog={lesson.catalog} item={walk!.item} mode="guide" seed={walk!.seed} widget={widget(lesson.item.id)} instrument={instrument(lesson.item)} show={show(lesson.item.id)} dev={props.dev} submitLabel="Got it" onDone={() => setPeek(0)} />
          </>
        )}
        {stage === "try" && lesson && tried && (
          <div hidden={peek > 0}>
            <ItemRunner key={`try${tries.length}`} catalog={lesson.catalog} item={tried.item} mode="lesson" seed={tried.seed} widget={widget(lesson.item.id)} instrument={instrument(lesson.item)} show={show(lesson.item.id)} dev={props.dev} submitLabel="Next" onLookBack={walk && scriptOf(walk.item, walk.seed).length ? () => setPeek((x) => x + 1) : undefined} onDone={tryDone} />
          </div>
        )}
        {stage === "fix" && fix && (
          <ItemRunner key={`fix${tries.length}`} catalog={fix.on.catalog} item={fix.on.item} mode="guide" seed={fix.seed} resume={fix.c} widget={widget(fix.on.item.id)} instrument={instrument(fix.on.item)} show={show(fix.on.item.id)} dev={props.dev} submitLabel="Next" onDone={nextTry} />
        )}
        {stage === "count" && scored && counting && (
          <ItemRunner key={`count${counts.length}`} catalog={scored.catalog} item={counting.item} mode="test" seed={counting.seed} widget={widget(scored.item.id)} instrument={instrument(scored.item)} show={show(scored.item.id)} dev={props.dev} onDone={scoredDone} />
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
