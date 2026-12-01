import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";
import { pyodideFiles } from "../interfaces/vite-pyodide";
// The game imports the subject-free engine and the content modules from ../interfaces.
// Its tests share the interfaces' setup file, which lets the worker read Vitest's RPC between tests.
export default defineConfig({
  plugins: [react(), pyodideFiles()], base: "./", optimizeDeps: { exclude: ["pyodide"] }, server: { fs: { allow: [".."] } },
  test: { setupFiles: ["../interfaces/src/yield-between-tests.ts"] },
});
