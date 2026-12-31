import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { loadContent } from "./content/load";
import { App } from "./ui/App";
import "./style.css";

const root = createRoot(document.getElementById("root")!);
loadContent(new URLSearchParams(location.search).get("content")).then(
  ({ pkg, note }) => {
    if (note) console.info(note);
    root.render(<StrictMode><App pkg={pkg} /></StrictMode>);
  },
  (e: Error) => root.render(<p style={{ padding: 16 }}>The course could not load: {e.message}</p>),
);
