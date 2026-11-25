import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { loadContent } from "./content/load";
import { App } from "./ui/App";
import "./style.css";

loadContent().then(({ pkg, note }) => {
  createRoot(document.getElementById("root")!).render(<StrictMode><App pkg={pkg} note={note} /></StrictMode>);
});
