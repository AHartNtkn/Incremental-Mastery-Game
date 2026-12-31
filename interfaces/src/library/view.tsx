// Components live on a table, on givens of the caller's choosing: for a maker to look at and a playtester to play.
// library.html?subject=<subject>&parts=<json: [{kind, givens}]>[&tools=<json: [kind]>]
import { useEffect, useState } from "react";
import { DraggableRenderer } from "dragology";
import { createRoot } from "react-dom/client";
import { CANVAS, FONT, table, tableDraggable, type AnyKind, type Kinds, type Table } from "./table";

const q = new URLSearchParams(location.search);
const files = import.meta.glob(["./*/*.tsx", "!./*/*.test.tsx"], { eager: true }) as Record<string, Record<string, unknown>>;
const kinds: Kinds = {};
for (const [path, m] of Object.entries(files)) if (path.startsWith(`./${q.get("subject")}/`)) {
  for (const x of Object.values(m)) if (x && typeof x === "object" && "kind" in x && "drops" in x) kinds[(x as AnyKind).kind] = x as AnyKind;
}
const start = table(kinds, JSON.parse(q.get("parts") ?? "[]"), q.has("tools") ? JSON.parse(q.get("tools")!) : undefined);
const drawing = tableDraggable(kinds);

function View() {
  const [past, setPast] = useState<Table[]>([start]);
  // once submitted: what each component plays out, one state after another, and nothing can be moved or taken back
  const [played, setPlayed] = useState<{ frames: Table[]; at: number }>();
  const now = played ? played.frames[played.at] : past[past.length - 1];
  const plays = start.parts.some((p) => kinds[p.kind].submitted);
  useEffect(() => {
    if (!played || played.at + 1 >= played.frames.length) return;
    const timer = setTimeout(() => setPlayed({ ...played, at: played.at + 1 }), 110);
    return () => clearTimeout(timer);
  }, [played]);
  const submit = () => {
    const last = past[past.length - 1];
    const runs = last.parts.map((p) => kinds[p.kind].submitted?.(p.s) ?? []);
    const count = Math.max(1, ...runs.map((r) => r.length));
    const frames = Array.from({ length: count }, (_, k) => ({ ...last, parts: last.parts.map((p, i) => (runs[i].length ? { ...p, s: runs[i][Math.min(k, runs[i].length - 1)] } : p)) }));
    setPlayed({ frames, at: 0 });
  };
  (window as unknown as { __TABLE__: Table }).__TABLE__ = now;
  return (
    <main id="ready" style={{ fontFamily: FONT, userSelect: "none" }}>
      <DraggableRenderer draggable={drawing} state={now} width={CANVAS.w} height={CANVAS.h} onDropState={(t: Table) => { if (t !== now) setPast([...past, t]); }} />
      <p><button id="undo" disabled={!!played || past.length < 2} onClick={() => setPast(past.slice(0, -1))}>Undo</button>
        {plays ? <button id="submit" disabled={!!played} onClick={submit}>Submit</button> : null}
        {played && played.at + 1 === played.frames.length ? <span id="done" /> : null}</p>
    </main>);
}
createRoot(document.getElementById("root")!).render(<View />);
