import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
// The game imports the subject-free engine and the content modules from ../interfaces.
export default defineConfig({ plugins: [react()], base: "./", server: { fs: { allow: [".."] } } });
