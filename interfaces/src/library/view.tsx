// One library component, live, on givens of the caller's choosing (note 169): for a maker to look at and
// drag what it builds. library.html?subject=<subject>&skill=<skill id>&givens=<json>&w=<px>&h=<px>.
// After each drop, window.__STATE__ is the component's state and window.__RECORDS__ its records (framework
// `records`), and #ready carries data-drops, for a driver such as scripts/look.ts to read.
import { DraggableRenderer } from "dragology";
import { createRoot } from "react-dom/client";
import { records, type ComponentState } from "./framework";
import { LIBRARY } from "./index";

const q = new URLSearchParams(location.search);
const root = createRoot(document.getElementById("root")!);
const def = LIBRARY[q.get("subject") ?? ""]?.[q.get("skill") ?? ""];
const w = window as unknown as { __STATE__?: ComponentState; __RECORDS__?: unknown };
if (!def) root.render(<p id="missing">No component for {q.get("subject")} / {q.get("skill")} in the library.</p>);
else {
  const start = def.start(JSON.parse(q.get("givens") ?? "{}"));
  let drops = 0;
  const show = (s: ComponentState) => { w.__STATE__ = s; w.__RECORDS__ = records(s); };
  show(start);
  const draw = () => root.render(
    <main id="ready" data-drops={drops}>
      <DraggableRenderer draggable={def.draggable} initialState={start}
        width={Number(q.get("w") ?? def.size?.w ?? 900)} height={Number(q.get("h") ?? def.size?.h ?? 600)}
        onDropState={(s: ComponentState) => { drops++; show(s); draw(); }} />
    </main>,
  );
  draw();
}
