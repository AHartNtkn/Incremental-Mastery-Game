// A subject's skill rules, run in the game on any inputs (decision 2026-12-01 "Items are playgrounds, not
// replays of one stored method", rule 2; note 116 B1). Subject-free.
//
// The rules have one live version: the subject's procedure/productions.py, the same file every stored
// worked solution is step-checked against. The game does not retype them; it runs that file, and the
// procedure's own judgment of an act (procedure/construct.py `judge`) and of a value's sorts (`sorts_of`),
// in Pyodide (CPython compiled to WebAssembly). Loading takes about a second and a half; a judgment then
// takes about ten microseconds.

import type { Sorted } from "./bindings";

/** How an act stands on its actual inputs: its production gives its result ("right"), does not ("wrong"),
 *  or the inputs are outside the production's arity, ports or bounds, so the act carries no evidence ("out"). */
export type Judgement = "right" | "wrong" | "out";

export interface Rules {
  /** The act of `rule` on `inputs` with result `result` (values as the traces store them); undefined for a
   *  rule the subject does not register. */
  judge(rule: string, inputs: unknown[], result: unknown): Judgement | undefined;
  /** The sorts a value is in, with their refinements (productions.py SORTS and REFINE). */
  sorts(value: unknown): Sorted;
}

/** The Python sources the rules need, by file name: the procedure's construct.py and the subject's productions.py. */
export type RuleSources = { construct: string; productions: string };

type Py = { FS: { mkdirTree(p: string): void; writeFile(p: string, s: string): void }; runPython(code: string): unknown; globals: { get(name: string): unknown } };

/** Load a subject's rules into Pyodide. `indexURL` is where Pyodide's own files are served: in the browser,
 *  pyodide/ next to the page by default (vite-pyodide.ts serves and copies them); under node, the package. */
export async function pythonRules(src: RuleSources, opts: { indexURL?: string } = {}): Promise<Rules> {
  const { loadPyodide } = await import("pyodide");
  const indexURL = opts.indexURL ?? (isNode() ? await packageDir() : new URL("pyodide/", document.baseURI).href);
  const py = (await loadPyodide(indexURL ? { indexURL } : {})) as unknown as Py;
  py.FS.mkdirTree("/rules/subject");
  py.FS.writeFile("/rules/construct.py", src.construct);
  py.FS.writeFile("/rules/subject/productions.py", src.productions);
  py.runPython([
    "import sys, json",
    "sys.path.insert(0, '/rules')",
    "import construct as _C",
    "_P = _C.signature('/rules/subject')",
    "def _judge(rule, inputs, result):",
    "    return _C.judge(_P, rule, json.loads(inputs), json.loads(result))",
    "def _sorts(v):",
    "    return json.dumps(_C.sorts_of(_P, json.loads(v)))",
  ].join("\n"));
  const judge = py.globals.get("_judge") as (r: string, i: string, x: string) => string | undefined;
  const sorts = py.globals.get("_sorts") as (v: string) => string;
  const memo = new Map<string, Sorted>();
  return {
    judge: (rule, inputs, result) => (judge(rule, JSON.stringify(inputs), JSON.stringify(result)) ?? undefined) as Judgement | undefined,
    sorts: (value) => {
      const k = JSON.stringify(value);
      let s = memo.get(k);
      if (!s) { s = JSON.parse(sorts(k)) as Sorted; memo.set(k, s); }
      return s;
    },
  };
}

/** Under node, the pyodide package's own folder (its inference fails when a bundler such as Vitest moves it). */
async function packageDir(): Promise<string> {
  const moduleName = "node:module", pathName = "node:path";
  const { createRequire } = (await import(/* @vite-ignore */ moduleName)) as typeof import("node:module");
  const path = (await import(/* @vite-ignore */ pathName)) as typeof import("node:path");
  return path.dirname(createRequire(import.meta.url).resolve("pyodide/package.json")) + path.sep;
}

const isNode = () => typeof process !== "undefined" && !!(process as { versions?: { node?: string } }).versions?.node;
