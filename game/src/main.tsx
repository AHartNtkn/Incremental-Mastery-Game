import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { loadContent } from "./content/load";
import { App } from "./ui/App";
import "./style.css";

const root = createRoot(document.getElementById("root")!);
loadContent().then(
  ({ pkg }) => root.render(<StrictMode><App pkg={pkg} /></StrictMode>),
  (e: Error) => root.render(<p style={{ padding: 16 }}>The course could not load: {e.message}</p>),
);
