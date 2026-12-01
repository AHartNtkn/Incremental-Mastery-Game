import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";
import { pyodideFiles } from "./vite-pyodide";
export default defineConfig({ plugins: [react(), pyodideFiles()], base: "./", optimizeDeps: { exclude: ["pyodide"] }, test: { setupFiles: ["./src/yield-between-tests.ts"] } });
