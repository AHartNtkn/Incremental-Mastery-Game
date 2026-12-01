// A task in a card over the town. Tapping the bubble (which shows the cost and
// reward) opens it straight into the problem; it closes when it's over.
// Building (theory/42): walk through one with the guide (the worked example),
// try one with feedback (practice), then scored items: two, and a third only
// if they disagree; the majority decides. Research: one that counts. Stages
// show as dots, with one short line saying whether the current one counts
// (the player must be able to tell what happens next).
//
// Guide pacing: the guide's direction shows at once (delay 0), both in the
// walkthrough and in "Show me how". Note 25 C6b sets the delay by the
// information the commit-before-reveal race buys, less the waiting it costs;
// nothing in the game reads guide timing yet (game/README.md choice 11), so
// the race buys nothing and the delay is zero. Any later positive delay shows
// its countdown (ItemRunner).

import { useMemo, useState } from "react";
import { resolveItem, type ContentPackage, type Node } from "../content/schema";
import { scriptOf } from "../../../interfaces/src/engine/annotate";
import { correction, leftUndone, type Correction } from "../../../interfaces/src/engine/correction";
import { ItemRunner, type RunResult } from "./ItemRunner";
import { outcomeOf } from "../core/blame";
import { pacesOf } from "../core/pace";
import { lessonVerdict, mergeOutcomes, voteOf } from "../core/lesson";
import type { Outcome } from "../core/game";
import { reviewContinues, type ReviewTree } from "../core/review";

type Stage = "walk" | "try" | "count" | "missed" | "show";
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
  /** One kind sentence for a miss that says what happens next. */
  missedText: string;
  onClose: () => void;
}) {
  const { pkg, node, kind } = props;
  const lesson = resolveItem(pkg, node.lessonItems[0]);
  const scoredId = (kind === "build" ? node.gateItems : node.reviewItems)[0];
  const scored = resolveItem(pkg, scoredId);
  // in a passed scored item, each skill's time against its par grades its success (src/core/pace.ts)
  const outcome = (x: RunResult, seedOf: number) => outcomeOf(node, x.verdict.ok, x.log, pacesOf(x.verdict.ok, x.log, pkg.dag.items?.[scoredId]?.par),
    scored && !x.verdict.ok ? leftUndone(scored.catalog, scored.item, seedOf, x.log) : undefined);
  const seeds = useMemo(() => ({ walk: seed(), try: seed() }), []);
  const [scoredSeeds, setScoredSeeds] = useState<number[]>(() => [seed()]);
  const [results, setResults] = useState<RunResult[]>([]);
  const countSeed = scoredSeeds[scoredSeeds.length - 1];
  const [stage, setStage] = useState<Stage>(() =>
    kind === "build" && lesson && scriptOf(lesson.item, seeds.walk).length ? "walk" : kind === "build" && lesson ? "try" : "count");
  const stages: Stage[] = kind === "build" ? ["walk", "try", "count"] : ["count"];
  const widget = (id: string) => pkg.dag.items?.[id]?.widget ?? pkg.dag.items?.[id]?.format;
  // a compiled item is drawn by the interfaces' renderer; a placeholder keeps the generic view
  const instrument = (id: string) => (pkg.items[id] ? pkg.instrument : undefined);
  const show = (id: string) => (s: any) => pkg.show?.(id, s) ?? (resolveItem(pkg, id)?.item as { show?: (s: any) => string })?.show?.(s) ?? "";

  // After a miss the guide resumes from the player's last scored attempt (note 25 C5): their sound commits
  // stay, and it directs the rest, explaining the steps of the skills they got wrong.
  const [fix, setFix] = useState<Correction | undefined>();
  const scoredDone = (r: RunResult) => {
    const all = [...results, r];
    if (scored) setFix(correction(scored.catalog, scored.item, countSeed, r.log));
    let pass: boolean;
    if (kind === "build") {
      const v = lessonVerdict(all.map((x) => voteOf(node, x.verdict.ok, x.log)));
      if (v === "more") {
        setResults(all);
        setScoredSeeds((xs) => [...xs, seed()]);
        return;
      }
      pass = v === "pass";
      props.onScored(mergeOutcomes(pass, all.map((x, k) => outcome(x, scoredSeeds[k]))));
    } else {
      const outs = all.map((x, k) => outcome(x, scoredSeeds[k]));
      const sound = outs.map((o) => o.pass && Object.values(o.units).every(Boolean));
      if (props.reviewTree && reviewContinues(props.reviewTree, sound)) {
        setResults(all);
        setScoredSeeds((xs) => [...xs, seed()]);
        return;
      }
      props.onScored(outs);
      pass = outs.every((o) => o.pass);
      if (pass) props.onClose();
      else setStage("missed");
      return;
    }
    if (pass) props.onClose();
    else setStage("missed");
  };
  const busy = stage === "walk" || stage === "try" || stage === "count";
  // A player who already holds the skill goes straight to the scored items (note 25 C6c, "advance the gate";
  // Anthony 2026-11-24 23:18). The release rule is unchanged: note 42's certificate bounds both conditional
  // errors uniformly over every teaching outcome, so it holds with the worked example and practice skipped.
  const skippable = kind === "build" && !!scored && (stage === "walk" || stage === "try");
  const caption = stage === "walk" ? "Follow the guide. This one doesn't count."
    : stage === "try" ? "Your turn. Mistakes here don't count."
    : stage === "count" ? (scoredSeeds.length > 1 ? "One more to decide. This one counts." : "This one counts.")
    : stage === "show" ? (fix?.restore.length ? "Here's how it goes from where it went wrong." : "Here's how it goes.") : "";

  return (
    <div className="veil" onClick={() => !busy && props.onClose()}>
      <section className="card" role="dialog" aria-label={node.title} onClick={(e) => e.stopPropagation()}>
        <header className="cardhead">
          <h2>{node.title}</h2>
          {busy && stages.length > 1 && <span className="dots" aria-hidden="true">{stages.map((s) => <i key={s} className={s === stage ? "on" : stages.indexOf(s) < stages.indexOf(stage) ? "done" : ""} />)}</span>}
          {!busy && <button className="ghost close" aria-label="Close" onClick={props.onClose}>×</button>}
        </header>
        {caption && <p className="stage">{caption}{skippable && <> <button className="ghost skip" onClick={() => setStage("count")}>Skip to the ones that count</button></>}</p>}
        {stage === "walk" && lesson && (
          <ItemRunner key="walk" catalog={lesson.catalog} item={lesson.item} mode="guide" seed={seeds.walk} widget={widget(lesson.item.id)} instrument={instrument(lesson.item.id)} show={show(lesson.item.id)} dev={props.dev} submitLabel="Next" onDone={() => setStage("try")} />
        )}
        {stage === "try" && lesson && (
          <ItemRunner key="try" catalog={lesson.catalog} item={lesson.item} mode="lesson" seed={seeds.try} widget={widget(lesson.item.id)} instrument={instrument(lesson.item.id)} show={show(lesson.item.id)} dev={props.dev} submitLabel="Next" onDone={() => setStage("count")} />
        )}
        {stage === "count" && scored && (
          <ItemRunner key={`count${scoredSeeds.length}`} catalog={scored.catalog} item={scored.item} mode="test" seed={countSeed} widget={widget(scored.item.id)} instrument={instrument(scored.item.id)} show={show(scored.item.id)} dev={props.dev} onDone={scoredDone} />
        )}
        {stage === "missed" && (
          <>
            <p className="say">{props.missedText}</p>
            <div className="actions">
              <button className="ghost" onClick={props.onClose}>Later</button>
              {scored && fix && fix.script.length > 0 && <button className="primary" onClick={() => setStage("show")}>Show me how</button>}
            </div>
          </>
        )}
        {stage === "show" && scored && (
          <ItemRunner key="show" catalog={scored.catalog} item={scored.item} mode="guide" seed={countSeed} resume={fix} widget={widget(scored.item.id)} instrument={instrument(scored.item.id)} show={show(scored.item.id)} dev={props.dev} submitLabel="Close" onDone={props.onClose} />
        )}
      </section>
    </div>
  );
}
