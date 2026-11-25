// A task in a card over the town. It opens with the offer and its reward
// (one or two short sentences), runs the problem, and closes when it's over.
// Building: walk through one with the guide, try one with hints, then one that
// counts. Research: one that counts. Stages show as dots, never as labels.

import { useMemo, useState } from "react";
import { resolveItem, type ContentPackage, type Node } from "../content/schema";
import { scriptOf } from "../../../interfaces/src/engine/annotate";
import { ItemRunner, type RunResult } from "./ItemRunner";

type Stage = "offer" | "walk" | "try" | "count" | "missed" | "show";
const seed = () => 1 + Math.floor(Math.random() * 1_000_000);
export const coins = (x: number) => `${Math.round(x).toLocaleString()} ◆`;

export function Card(props: {
  pkg: ContentPackage;
  node: Node;
  kind: "build" | "research";
  offer: string;
  startLabel: string;
  canStart: boolean;
  dev: boolean;
  onStart: () => void;
  onScored: (r: RunResult) => void;
  onClose: () => void;
}) {
  const { pkg, node, kind } = props;
  const lesson = resolveItem(pkg, node.lessonItems[0]);
  const scored = resolveItem(pkg, (kind === "build" ? node.gateItems : node.reviewItems)[0]);
  const seeds = useMemo(() => ({ walk: seed(), try: seed(), count: seed() }), []);
  const [stage, setStage] = useState<Stage>("offer");
  const stages: Stage[] = kind === "build" ? ["walk", "try", "count"] : ["count"];
  const widget = (id: string) => pkg.dag.items?.[id]?.widget ?? pkg.dag.items?.[id]?.format;
  const show = (id: string) => (s: any) => pkg.show?.(id, s) ?? (resolveItem(pkg, id)?.item as { show?: (s: any) => string })?.show?.(s) ?? "";

  const begin = () => {
    props.onStart();
    setStage(kind === "build" && lesson && scriptOf(lesson.item, seeds.walk).length ? "walk" : kind === "build" && lesson ? "try" : "count");
  };
  const scoredDone = (r: RunResult) => {
    props.onScored(r);
    if (r.verdict.ok) props.onClose();
    else setStage("missed");
  };
  const busy = stage === "walk" || stage === "try" || stage === "count";

  return (
    <div className="veil" onClick={() => !busy && props.onClose()}>
      <section className="card" role="dialog" aria-label={node.title} onClick={(e) => e.stopPropagation()}>
        <header className="cardhead">
          <h2>{node.title}</h2>
          {busy && stages.length > 1 && <span className="dots" aria-hidden="true">{stages.map((s) => <i key={s} className={s === stage ? "on" : stages.indexOf(s) < stages.indexOf(stage) ? "done" : ""} />)}</span>}
          {!busy && <button className="ghost close" aria-label="Close" onClick={props.onClose}>×</button>}
        </header>
        {stage === "offer" && (
          <>
            <p className="say">{props.offer}</p>
            <div className="actions"><button className="primary" disabled={!props.canStart || !scored} onClick={begin}>{props.startLabel}</button></div>
          </>
        )}
        {stage === "walk" && lesson && (
          <ItemRunner key="walk" catalog={lesson.catalog} item={lesson.item} mode="guide" seed={seeds.walk} widget={widget(lesson.item.id)} show={show(lesson.item.id)} dev={props.dev} submitLabel="Next" onDone={() => setStage("try")} />
        )}
        {stage === "try" && lesson && (
          <ItemRunner key="try" catalog={lesson.catalog} item={lesson.item} mode="lesson" seed={seeds.try} widget={widget(lesson.item.id)} show={show(lesson.item.id)} dev={props.dev} submitLabel="Next" onDone={() => setStage("count")} />
        )}
        {stage === "count" && scored && (
          <ItemRunner key="count" catalog={scored.catalog} item={scored.item} mode="test" seed={seeds.count} widget={widget(scored.item.id)} show={show(scored.item.id)} dev={props.dev} onDone={scoredDone} />
        )}
        {stage === "missed" && (
          <>
            <p className="say">{kind === "build" ? "Not quite. The plot will wait for you." : "Not quite. The researchers will be back soon."}</p>
            <div className="actions">
              <button className="ghost" onClick={props.onClose}>Later</button>
              {scored && scriptOf(scored.item, seeds.count).length > 0 && <button className="primary" onClick={() => setStage("show")}>Show me how</button>}
            </div>
          </>
        )}
        {stage === "show" && scored && (
          <ItemRunner key="show" catalog={scored.catalog} item={scored.item} mode="guide" seed={seeds.count} widget={widget(scored.item.id)} show={show(scored.item.id)} dev={props.dev} submitLabel="Close" onDone={props.onClose} />
        )}
      </section>
    </div>
  );
}
