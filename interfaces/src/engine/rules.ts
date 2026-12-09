// A subject's skill rules, run in the game on whatever a player does (interfaces/README.md "Components work on
// any values"; note 169 §2). Subject-free.
//
// The rules have one live version: the subject's procedure/productions.py, the same file every stored worked
// solution is step-checked against, with its checkers (checkers.py, loaded beside it by construct.signature).
// The game does not retype them; it runs those files, and the procedure's own judgment of an act
// (procedure/construct.py `judge`), in Pyodide (CPython compiled to WebAssembly). Whether one step on its values
// is in the base (P, "Where the graph starts") is the step library's `base` productions, and, where the subject
// sets the base by values, its tools/base_map.py `step_base` on the step's values. Loading takes about a second
// and a half; a judgment then takes about ten microseconds.

/** How an act stands on its actual inputs: its production gives its result ("right"), does not ("wrong"),
 *  or the inputs are outside the production's arity, ports or bounds ("out"). */
export type Judgement = "right" | "wrong" | "out";

export interface Rules {
  /** The act of `rule` on `inputs` with result `result`; undefined for a rule the subject does not register. */
  judge(rule: string, inputs: unknown[], result: unknown): Judgement | undefined;
  /** Whether the checker `checker` accepts `result` on `givens`; undefined for a checker the subject lacks. */
  check(checker: string, givens: Record<string, unknown>, result: unknown): boolean | undefined;
  /** Whether a step of `rule` on these values is in the base: carried out by the component, never judged. */
  base(rule: string, inputs: unknown[], result: unknown): boolean;
}

/** The subject's Python files, by their path under content/<subject>/procedure/ (productions.py, and where the
 *  subject has them checkers.py, tools/base_map.py and the files it reads), and the procedure's construct.py. */
export type RuleSources = { construct: string; subject: Record<string, string> };

type Py = { FS: { mkdirTree(p: string): void; writeFile(p: string, s: string): void }; runPython(code: string): unknown; globals: { get(name: string): unknown } };

/** Load a subject's rules into Pyodide. `indexURL` is where Pyodide's own files are served: in the browser,
 *  pyodide/ next to the page by default (vite-pyodide.ts serves and copies them); under node, the package. */
export async function pythonRules(src: RuleSources, opts: { indexURL?: string } = {}): Promise<Rules> {
  if (!src.subject["productions.py"]) throw new Error("the subject has no procedure/productions.py");
  const { loadPyodide } = await import("pyodide");
  const indexURL = opts.indexURL ?? (isNode() ? await packageDir() : new URL("pyodide/", document.baseURI).href);
  const py = (await loadPyodide(indexURL ? { indexURL } : {})) as unknown as Py;
  py.FS.mkdirTree("/rules/subject");
  py.FS.writeFile("/rules/construct.py", src.construct);
  for (const [path, text] of Object.entries(src.subject)) {
    const dir = path.split("/").slice(0, -1).join("/");
    if (dir) py.FS.mkdirTree(`/rules/subject/${dir}`);
    py.FS.writeFile(`/rules/subject/${path}`, text);
  }
  py.runPython([
    "import sys, json",
    "sys.path.insert(0, '/rules')",
    "import construct as _C",
    "_P = _C.signature('/rules/subject')",
    "try:",
    "    sys.path.insert(0, '/rules/subject/tools')",
    "    import base_map as _B",
    "except ImportError:",
    "    _B = None",
    "def _judge(rule, inputs, result):",
    "    return _C.judge(_P, rule, json.loads(inputs), json.loads(result))",
    "def _check(name, givens, result):",
    "    f = _P.CHECKERS.get(name)",
    "    if f is None:",
    "        return None",
    "    try:",
    "        return bool(f(json.loads(givens), {}, json.loads(result)))",
    "    except Exception:",
    "        return False",
    "def _base(rule, inputs, result):",
    "    if rule in _P.BASE:",
    "        return True",
    "    return bool(_B is not None and _B.step_base({'rule': rule, 'result': json.loads(result)}, json.loads(inputs)))",
  ].join("\n"));
  const judge = py.globals.get("_judge") as (r: string, i: string, x: string) => string | undefined;
  const check = py.globals.get("_check") as (c: string, g: string, x: string) => boolean | undefined;
  const base = py.globals.get("_base") as (r: string, i: string, x: string) => boolean;
  const j = (v: unknown) => JSON.stringify(v ?? null);
  return {
    judge: (rule, inputs, result) => (judge(rule, j(inputs), j(result)) ?? undefined) as Judgement | undefined,
    check: (checker, givens, result) => check(checker, j(givens), j(result)) ?? undefined,
    base: (rule, inputs, result) => !!base(rule, j(inputs), j(result)),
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
