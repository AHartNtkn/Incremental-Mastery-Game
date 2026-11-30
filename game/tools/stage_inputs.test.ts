// The per-subject stages' declared inputs cover every file their commands load (decision 2026-11-30 "The game's
// path stages declare their tools' whole import closure"): a file that a tool or a subject's item module imports,
// but no input glob names, could change without the stage going stale. The closure is computed, not listed: esbuild
// bundles each stage's tool and every subject's item module (which reference_path.ts imports by path at run time)
// and reports the files it read. The declared set is procedure/verify.py's expand of the stage's inputs, the one
// function the pipeline uses.
import { describe, expect, it } from "vitest";
import { build } from "esbuild";
import { execFileSync } from "node:child_process";
import { join, relative } from "node:path";
import { GAME, subjects } from "./subjects";

const REPO = join(GAME, "..");

function declared(stage: string): Set<string> {
  const py = `import json,sys; sys.path.insert(0,'procedure'); import verify as V
base, spec = V.pipeline('game'); st = next(s for s in spec['stages'] if s['id'] == '${stage}')
print(json.dumps(V.expand(base, st['inputs'])))`;
  return new Set(JSON.parse(execFileSync("python3", ["-c", py], { cwd: REPO, encoding: "utf8" })));
}

async function closure(entries: string[]): Promise<string[]> {
  const r = await build({ entryPoints: entries, bundle: true, write: false, metafile: true, platform: "node", format: "esm", outdir: join(GAME, ".closure"), logLevel: "silent", absWorkingDir: GAME });
  return Object.keys(r.metafile.inputs).filter((p) => !p.includes("node_modules")).map((p) => relative(REPO, join(GAME, p))).sort();
}

describe("the path stages' inputs cover their import closure", () => {
  const modules = subjects().flatMap((s) => (s.module ? [s.module] : []));
  it.each([
    ["reference-path", [join(GAME, "tools/reference_path.ts"), ...modules]],
    ["coin-schedule", [join(GAME, "tools/coin_schedule.ts")]],
  ])("%s", async (stage, entries) => {
    const have = declared(stage);
    const missing = (await closure(entries as string[])).filter((f) => !have.has(f));
    expect(missing).toEqual([]);
  }, 60_000);
});
