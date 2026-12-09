import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";
import { pyodideFiles } from "../interfaces/vite-pyodide";
import { pngSprites } from "./vite-png-sprite";
// The game imports the subject-free engine and the component library from ../interfaces; React and dragology
// resolve to the game's own copies, so the components share the game's React.
// Its tests share the interfaces' setup file, which lets the worker read Vitest's RPC between tests.
export default defineConfig({
  plugins: [pngSprites(), react(), pyodideFiles()], base: "./", optimizeDeps: { exclude: ["pyodide"] }, server: { fs: { allow: [".."] } },
  resolve: { dedupe: ["react", "react-dom", "dragology"] },
  test: { setupFiles: ["../interfaces/src/yield-between-tests.ts"] },
});
