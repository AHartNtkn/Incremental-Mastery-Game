import { StrictMode, useState } from "react";
import { createRoot } from "react-dom/client";
import { algebraDomain } from "./algebra/view";
import { areaDomain } from "./arith/area";
import { lineDomain } from "./arith/numberline";
import { geometryDomain } from "./geometry/view";
import { logicDomain } from "./logic/view";
import { Shell } from "./Shell";
import "./style.css";

const tabs = [
  { key: "geometry", label: "Compass & straightedge", el: <Shell domain={geometryDomain} /> },
  { key: "algebra", label: "Linear equations", el: <Shell domain={algebraDomain} /> },
  { key: "logic", label: "Proof steps", el: <Shell domain={logicDomain} /> },
  { key: "area", label: "Area & perimeter", el: <Shell domain={areaDomain} /> },
  { key: "line", label: "Fractions on a line", el: <Shell domain={lineDomain} /> },
];

function App() {
  const [tab, setTab] = useState(() => {
    try {
      return localStorage.getItem("dragging-tab") ?? "geometry";
    } catch {
      return "geometry";
    }
  });
  const pick = (k: string) => {
    setTab(k);
    try {
      localStorage.setItem("dragging-tab", k);
    } catch {
      /* ignore */
    }
  };
  return (
    <main>
      <header>
        <h1>Dragging skill tests</h1>
        <p>
          Five skill-test interfaces built with <a href="https://declarative-dragging.github.io/">Dragology</a>{" "}
          (declarative dragging, UIST 2026). Each is a model state, a set of moves, and a grader that reads the state.
          Every drop is logged as a named move. The lesson/test switch changes only the drag specs, not the drawing.
        </p>
      </header>
      <nav className="tabs" role="tablist">
        {tabs.map((t) => (
          <button key={t.key} role="tab" aria-selected={t.key === tab} className={t.key === tab ? "on" : ""} onClick={() => pick(t.key)}>
            {t.label}
          </button>
        ))}
      </nav>
      {tabs.map((t) => (
        <div key={t.key} hidden={t.key !== tab}>
          {t.key === tab && t.el}
        </div>
      ))}
    </main>
  );
}

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
