// A lesson (the construction) or a review (the researchers' findings) as a
// sequence of item runs on the engine.
// Lesson: walk through a worked example with the guide, practise with
// lesson feedback, then one scored gate problem on fresh numbers.
// Review: one scored problem on fresh numbers.
// After a scored problem that doesn't pass, the guide walks through that same
// problem as the correction.

import { useMemo, useState } from "react";
import { resolveItem, type ContentPackage, type Node } from "../content/schema";
import { ItemRunner, type RunResult } from "./ItemRunner";
import { scriptOf } from "../../../interfaces/src/engine/annotate";

type Phase = "example" | "practice" | "scored" | "result" | "correction";

const freshSeed = () => 1 + Math.floor(Math.random() * 1_000_000);

export function TaskFlow(props: {
  pkg: ContentPackage;
  node: Node;
  kind: "lesson" | "review";
  dev: boolean;
  onScored: (r: RunResult) => void;
  onClose: () => void;
}) {
  const { pkg, node, kind } = props;
  const lessonRef = resolveItem(pkg, node.lessonItems[0]);
  const scoredRef = resolveItem(pkg, (kind === "lesson" ? node.gateItems : node.reviewItems)[0]);
  const lessonItem = lessonRef?.item, scoredItem = scoredRef?.item;
  const seeds = useMemo(() => ({ example: freshSeed(), practice: freshSeed(), scored: freshSeed() }), []);
  const hasExample = !!lessonItem && scriptOf(lessonItem, seeds.example).length > 0;
  const [phase, setPhase] = useState<Phase>(kind === "lesson" && lessonItem ? (hasExample ? "example" : "practice") : "scored");
  const [result, setResult] = useState<RunResult | null>(null);
  const widgetOf = (id: string) => pkg.dag.items?.[id]?.widget ?? pkg.dag.items?.[id]?.format;
  const show = (id: string) => (s: any) => pkg.show?.(id, s) ?? (resolveItem(pkg, id)?.item as { show?: (s: any) => string })?.show?.(s) ?? JSON.stringify(s);

  if (!scoredItem || !scoredRef) {
    return (
      <div className="task">
        <h2>{node.title}</h2>
        <p className="fail">This topic's problems aren't written yet (item {(kind === "lesson" ? node.gateItems : node.reviewItems)[0] ?? "none"}).</p>
        <button onClick={props.onClose}>Close</button>
      </div>
    );
  }

  const steps: Phase[] = kind === "lesson" ? [...(hasExample ? ["example" as Phase] : []), "practice", "scored"] : ["scored"];
  const label: Record<Phase, string> = { example: "Worked example", practice: "Practice", scored: kind === "lesson" ? "Raise the building" : "Findings", result: "", correction: "Walkthrough" };

  return (
    <div className="task">
      <div className="taskhead">
        <h2>{kind === "lesson" ? `Building: ${node.title}` : `Findings at ${node.title}`}</h2>
        <ol className="steps">
          {steps.map((s) => <li key={s} className={s === phase ? "on" : steps.indexOf(s) < steps.indexOf(phase as Phase) || phase === "result" || phase === "correction" ? "done" : ""}>{label[s]}</li>)}
        </ol>
      </div>
      {phase === "example" && (
        <>
          <p className="muted">Follow along: make each move yourself. The goal shows first; a pointer follows if you wait.</p>
          <ItemRunner key="ex" catalog={lessonRef!.catalog} item={lessonItem!} mode="guide" seed={seeds.example} widget={widgetOf(lessonItem!.id)} show={show(lessonItem!.id)} dev={props.dev} onDone={() => setPhase("practice")} />
        </>
      )}
      {phase === "practice" && (
        <>
          <p className="muted">Your turn. If a move is wrong you'll hear why, and nothing counts against you.</p>
          <ItemRunner key="pr" catalog={lessonRef!.catalog} item={lessonItem!} mode="lesson" seed={seeds.practice} widget={widgetOf(lessonItem!.id)} show={show(lessonItem!.id)} dev={props.dev} submitLabel="Check" onDone={() => setPhase("scored")} />
        </>
      )}
      {phase === "scored" && (
        <>
          <p className="muted">{kind === "lesson" ? "Now one on your own. Submit once when you're done." : "The researchers need this worked out. Submit once when you're done."}</p>
          <ItemRunner key="sc" catalog={scoredRef.catalog} item={scoredItem} mode="test" seed={seeds.scored} widget={widgetOf(scoredItem.id)} show={show(scoredItem.id)} dev={props.dev}
            onDone={(r) => { setResult(r); props.onScored(r); setPhase("result"); }} />
        </>
      )}
      {phase === "result" && result && (
        <div className="result">
          {result.verdict.ok ? (
            <p className="pass big">{kind === "lesson" ? `${node.title} is built.` : `The research at ${node.title} moves forward.`}</p>
          ) : (
            <>
              <p className="big">{kind === "lesson" ? "Not yet. The site is laid out and waits for another go, free." : "The researchers found loose ends. They'll have more for you sooner."}</p>
              <p className="muted">{result.verdict.error}</p>
            </>
          )}
          <div className="row">
            {!result.verdict.ok && scriptOf(scoredItem, seeds.scored).length > 0 && <button onClick={() => setPhase("correction")}>Walk through this problem</button>}
            <button className="primary" onClick={props.onClose}>Back to town</button>
          </div>
        </div>
      )}
      {phase === "correction" && (
        <ItemRunner key="co" catalog={scoredRef.catalog} item={scoredItem} mode="guide" seed={seeds.scored} widget={widgetOf(scoredItem.id)} show={show(scoredItem.id)} dev={props.dev} onDone={props.onClose} />
      )}
    </div>
  );
}
