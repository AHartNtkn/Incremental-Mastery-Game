import { StrictMode, useState } from "react";
import { createRoot } from "react-dom/client";
import type { Mode } from "./engine/session";
import { SLICE_ITEMS } from "./euclid/skills/items";
import { Workspace } from "./euclid/ui/Workspace";
import "./style.css";

function App() {
  const [i, setI] = useState(0);
  const [mode, setMode] = useState<Mode>("guide");
  return (
    <main>
      <header><h1>Teaching interfaces: first slice</h1></header>
      <div className="row">
        <select value={i} onChange={(e) => setI(Number(e.target.value))}>
          {SLICE_ITEMS.map((it, k) => <option key={it.id} value={k}>{it.id}</option>)}
        </select>
        <div className="seg" role="group" aria-label="Mode">
          {(["guide", "lesson", "test"] as Mode[]).map((m) => (
            <button key={m} className={m === mode ? "on" : ""} onClick={() => setMode(m)}>{m}</button>
          ))}
        </div>
      </div>
      <Workspace key={`${i}-${mode}`} item={SLICE_ITEMS[i]} mode={mode} />
    </main>
  );
}

createRoot(document.getElementById("root")!).render(<StrictMode><App /></StrictMode>);
