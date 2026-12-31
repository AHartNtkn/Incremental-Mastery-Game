// The subjects' hand-made problems (content/<subject>/problems/<skill id>.json) as one module a subject, imported from
// "virtual:problems": per subject, a function that loads all its problem sets. A file is named for its skill, whose id
// may hold a ":", and Vite's dev server refuses to serve any path that has one, so the files are read here instead of
// being imported one by one. A course's problems then also load in one request rather than one a skill.
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { join, resolve, sep } from "node:path";
import type { Plugin } from "vite";

const CONTENT = resolve(import.meta.dirname, "..", "content");
const NAME = "virtual:problems", INSIDE = `\0${NAME}`;
const folder = (subject: string) => join(CONTENT, subject, "problems");

export function subjectProblems(): Plugin {
  return {
    name: "subject-problems",
    resolveId: (id) => (id === NAME || id.startsWith(`${NAME}/`) ? `\0${id}` : undefined),
    load(id) {
      if (id === INSIDE) {
        const subjects = readdirSync(CONTENT).filter((s) => existsSync(folder(s)));
        return `export default { ${subjects.map((s) => `${JSON.stringify(s)}: () => import(${JSON.stringify(`${NAME}/${s}`)})`).join(", ")} };\n`;
      }
      if (!id.startsWith(`${INSIDE}/`)) return;
      const dir = folder(id.slice(INSIDE.length + 1));
      const sets = readdirSync(dir).filter((f) => f.endsWith(".json")).sort().map((f) => {
        const path = join(dir, f), text = readFileSync(path, "utf8");
        try { JSON.parse(text); } catch (e) { throw new Error(`${path}: ${(e as Error).message}`); }
        return text;
      });
      return `export default [${sets.join(",\n")}];\n`;
    },
    // a problem file written, changed or removed while the game is open in development reloads it
    configureServer(server) {
      server.watcher.add(CONTENT);
      server.watcher.on("all", (_, path) => {
        if (!path.startsWith(CONTENT + sep) || !path.includes(`${sep}problems${sep}`)) return;
        for (const [id, m] of server.moduleGraph.idToModuleMap) if (id.startsWith(INSIDE)) server.moduleGraph.invalidateModule(m);
        server.ws.send({ type: "full-reload" });
      });
    },
  };
}
