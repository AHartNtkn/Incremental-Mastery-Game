// Serves Pyodide's own files at pyodide/ next to the page (dev server) and copies them there (build), so the
// subject's rules run in the browser from this package's pinned copy (src/engine/rules.ts). Used by the
// interfaces' and the game's Vite configs.
import { createReadStream, readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { dirname, join } from "node:path";
import type { Plugin } from "vite";

const FILES = ["pyodide.asm.js", "pyodide.asm.wasm", "python_stdlib.zip", "pyodide-lock.json", "pyodide.mjs", "pyodide.js"];
const dir = dirname(createRequire(import.meta.url).resolve("pyodide/package.json"));
const TYPES: Record<string, string> = { js: "text/javascript", mjs: "text/javascript", wasm: "application/wasm", zip: "application/zip", json: "application/json" };

export function pyodideFiles(): Plugin {
  return {
    name: "pyodide-files",
    configureServer(server) {
      server.middlewares.use((req, res, next) => {
        const m = /\/pyodide\/([^/?]+)(\?.*)?$/.exec(req.url ?? "");
        if (!m || !FILES.includes(m[1])) return next();
        res.setHeader("Content-Type", TYPES[m[1].split(".").pop()!] ?? "application/octet-stream");
        createReadStream(join(dir, m[1])).pipe(res);
      });
    },
    generateBundle() {
      for (const f of FILES) this.emitFile({ type: "asset", fileName: `pyodide/${f}`, source: readFileSync(join(dir, f)) });
    },
  };
}
