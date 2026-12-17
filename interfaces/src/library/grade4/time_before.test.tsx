import { execFileSync } from "node:child_process";
import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { DraggableRenderer } from "dragology";
import { describe, expect, it } from "vitest";
import { SUBTRACT, before, chunksOf, clockText, hourDrop, isBase, minuteDrop, parseTime, setClock, sideDrop, takeOff, timeBefore as def, type Clock, type TimeState } from "./time_before";
import { LIBRARY } from "../index";
import { records } from "../framework";

/** The procedure's judge, on many acts at once: [rule, inputs by name, result] each, answered "right", "wrong" or "out". */
function judge(cases: [string, Record<string, unknown>, unknown][]): string[] {
  const py = [
    "import sys, json",
    "sys.path.insert(0, 'procedure')",
    "import rules",
    "R = rules.load('content/grade4')['time_before']",
    "print(json.dumps([rules.verdict(R[c[0]], c[1], c[2]) for c in json.load(sys.stdin)]))",
  ].join("\n");
  return JSON.parse(execFileSync("python3", ["-c", py], { cwd: "..", input: JSON.stringify(cases), encoding: "utf8", maxBuffer: 1 << 26 }));
}
const one = (rule: string, inputs: Record<string, unknown>, result: unknown) => judge([[rule, inputs, result]])[0];

type Own = Extract<TimeState["steps"][number], { kind: "own" }>;
const owns = (s: TimeState) => s.steps.filter((r): r is Own => r.kind === "own");

/** The clock a length earlier, worked as a player who has the skill works it (an hour making 60 minutes, the clock
 *  going back past 12): the test's own arithmetic, kept apart from the component, which does none. */
function earlier(c: Clock, minutes: number): Clock {
  const day = 24 * 60;
  const at = (((c.h % 12) + (c.ap === "p" ? 12 : 0)) * 60 + c.m - minutes) % day;
  const x = (at + day) % day;
  const h24 = Math.floor(x / 60);
  return { h: h24 % 12 === 0 ? 12 : h24 % 12, m: x % 60, ap: h24 >= 12 ? "p" : "a" };
}
const minutesOf = (chunk: string) => (/^\d+\s*h/i.test(chunk) ? 60 : 1) * Number(/\d+/.exec(chunk)![0]);

/** A player who has the skill: each chunk in turn is taken from the time, the hands turned to the time that much
 *  earlier (only the hands that change), then the chunk taken off. */
function play(t: string, d: string): TimeState {
  let s = def.start({ t, d });
  for (const c of [...s.chunks]) {
    const to = earlier(before(s), minutesOf(c.text));
    if (to.m !== s.m) s = minuteDrop(s, to.m);
    if (to.h !== s.h) s = hourDrop(s, to.h);
    if (to.ap !== s.ap) s = sideDrop(s, to.ap);
    s = takeOff(s, c.id);
  }
  return s;
}

const len = (hours: number, minutes: number) => [hours ? `${hours} ${hours === 1 ? "hour" : "hours"}` : "", minutes ? `${minutes} ${minutes === 1 ? "minute" : "minutes"}` : ""].filter(Boolean).join(" ");

describe("time_before component", () => {
  it("is in the library; starts from the givens alone: the clock at the given time, the length uncut and untaken, no result", () => {
    expect(LIBRARY.grade4["time_before"]).toBe(def);
    const s = def.start({ t: "3:15 p.m.", d: "1 hour 50 minutes" });
    expect(s).toMatchObject({ skill: "time_before", h: 3, m: 15, ap: "p", done: [], steps: [], calls: {} });
    expect(s.chunks.map((c) => c.text)).toEqual(["1 hour", "50 minutes"]);
    expect(def.result(s)).toBeUndefined();
    expect(def.moves(s).length).toBe(59 + 11 + 1 + 2); // the minute hand to each other minute, the hour hand to each other hour, the switch, each chunk
    expect(chunksOf("40 minutes").map((c) => c.text)).toEqual(["40 minutes"]);
    expect(parseTime("12:05 a.m.")).toEqual({ h: 12, m: 5, ap: "a" });
    expect(clockText({ h: 12, m: 5, ap: "a" })).toBe("12:05 a.m.");
  });

  it("hand drops are parts of the step and record no result; the chunk taken off finishes it with the clock as it then is, right or wrong alike", () => {
    let s = def.start({ t: "3:15 p.m.", d: "40 minutes" });
    s = minuteDrop(s, 35);
    s = hourDrop(s, 2);
    expect(s.steps.map((r) => r.kind)).toEqual(["part", "part"]);
    const right = takeOff(s, "c0");
    expect(owns(right)[0]).toMatchObject({ rule: SUBTRACT, inputs: ["3:15 p.m.", "40 minutes"], result: "2:35 p.m." });
    // the same chunk taken off with the hour left alone, or with the clock untouched: carried out as given
    const wrong = takeOff(minuteDrop(def.start({ t: "3:15 p.m.", d: "40 minutes" }), 35), "c0");
    expect(owns(wrong)[0].result).toBe("3:35 p.m.");
    expect(owns(takeOff(def.start({ t: "3:15 p.m.", d: "40 minutes" }), "c0"))[0].result).toBe("3:15 p.m.");
    const [a, b, c] = judge([["subtract", { t: "3:15 p.m.", d: "40 minutes" }, "2:35 p.m."], ["subtract", { t: "3:15 p.m.", d: "40 minutes" }, "3:35 p.m."], ["subtract", { t: "3:15 p.m.", d: "40 minutes" }, "3:15 p.m."]]);
    expect([a, b, c]).toEqual(["right", "wrong", "wrong"]);
    // a chunk is taken off once; the next step starts from the clock as the last was taken off
    expect(def.moves(right).length).toBe(59 + 11 + 1);
    const two = def.start({ t: "3:15 p.m.", d: "1 hour 50 minutes" });
    const s2 = takeOff(hourDrop(two, 2), "c0");
    expect(owns(takeOff(setClock(s2, { h: 1, m: 25, ap: "p" }), "c1"))[1]).toMatchObject({ inputs: ["2:15 p.m.", "50 minutes"], result: "1:25 p.m." });
  });

  it("what the player builds agrees with the skill: the finished result is right by rule `result`, and each step by rule `subtract`, across the hours, the minutes, the borrowing and noon and midnight", () => {
    const times: string[] = [];
    for (const ap of ["a", "p"]) for (const h of [12, 1, 2, 3, 6, 11]) for (const m of [0, 5, 15, 30, 45, 59]) times.push(`${h}:${m < 10 ? "0" : ""}${m} ${ap}.m.`);
    const lengths: [number, number][] = [[0, 1], [0, 15], [0, 40], [0, 59], [0, 60], [0, 75], [0, 100], [1, 0], [2, 0], [5, 0], [11, 0], [12, 0], [13, 0], [24, 0], [37, 0], [100, 0], [1, 50], [2, 5], [3, 45], [12, 59], [48, 20], [99, 100], [100, 100]];
    const cases: [string, Record<string, unknown>, unknown][] = [];
    for (const t of times) for (const [h, m] of lengths) {
      const d = len(h, m), s = play(t, d);
      cases.push(["result", { t, d }, def.result(s)]);
      for (const r of owns(s)) cases.push(["subtract", { t: r.inputs[0], d: r.inputs[1] }, r.result]);
    }
    const verdicts = judge(cases);
    expect(cases.length).toBeGreaterThan(2000);
    expect(verdicts.filter((v) => v !== "right").length).toBe(0);
    expect(def.result(play("12:10 a.m.", "20 minutes"))).toBe("11:50 p.m.");
    expect(def.result(play("12:10 p.m.", "20 minutes"))).toBe("11:50 a.m.");
    expect(def.result(play("1:10 a.m.", "2 hours"))).toBe("11:10 p.m.");
    expect(def.result(play("3:15 p.m.", "100 hours"))).toBe("11:15 a.m.");
  });

  it("a step is the player's on every value: nothing in the base list takes a time and a length and gives the time before, small values or large", () => {
    for (const [t, d] of [["3:15 p.m.", "15 minutes"], ["3:00 p.m.", "1 hour"], ["3:15 p.m.", "40 minutes"], ["12:10 a.m.", "100 minutes"], ["1:10 a.m.", "100 hours"]]) {
      expect(isBase(SUBTRACT, [t, d])).toBe(false);
      // both kinds are carried out the same way: the hands as the player left them, the chunk recorded
      const s = takeOff(def.start({ t, d }), "c0");
      expect(owns(s)[0]).toMatchObject({ rule: SUBTRACT, inputs: [t, d], result: t });
    }
  });

  it("wrong builds are carried out as they are and judged wrong: the hour not borrowed, the side not turned, the wrong hour, the wrong chunk", () => {
    const t = "12:10 a.m.", d = "20 minutes";
    const base = def.start({ t, d });
    const set = (c: Clock) => def.result(takeOff(setClock(base, c), "c0")) as string;
    expect(one("result", { t, d }, set({ h: 11, m: 50, ap: "p" }))).toBe("right");
    expect(one("result", { t, d }, set({ h: 12, m: 50, ap: "a" }))).toBe("wrong"); // 12:50, nothing borrowed
    expect(one("result", { t, d }, set({ h: 11, m: 50, ap: "a" }))).toBe("wrong"); // the side not turned
    expect(one("result", { t, d }, set({ h: 11, m: 40, ap: "p" }))).toBe("wrong");
    // the whole length takes both chunks: one taken off leaves a result that is not the time that long before
    const u = def.start({ t: "3:15 p.m.", d: "1 hour 50 minutes" });
    const half = takeOff(hourDrop(u, 2), "c0");
    expect(one("result", { t: "3:15 p.m.", d: "1 hour 50 minutes" }, def.result(half))).toBe("wrong");
    expect(one("result", { t: "3:15 p.m.", d: "1 hour 50 minutes" }, def.result(play("3:15 p.m.", "1 hour 50 minutes")))).toBe("right");
    // the chunks may come in either order
    const rev = (() => { let s = u; s = setClock(s, { h: 2, m: 25, ap: "p" }); s = takeOff(s, "c1"); s = setClock(s, { h: 1, m: 25, ap: "p" }); return takeOff(s, "c0"); })();
    expect(def.result(rev)).toBe("1:25 p.m.");
    expect(owns(rev).map((r) => r.inputs)).toEqual([["3:15 p.m.", "50 minutes"], ["2:25 p.m.", "1 hour"]]);
  });

  it("records, moves and dragged: every drop is one recorded step; dragged names the piece whose drop it is", () => {
    const s = play("3:15 p.m.", "1 hour 50 minutes");
    expect(records(s).map((x) => x.record.kind)).toEqual(["part", "own", "part", "part", "own"]);
    expect(records(s).every((x) => x.chain.join(">") === "time_before")).toBe(true);
    const u = def.start({ t: "3:15 p.m.", d: "1 hour 50 minutes" });
    const ids = new Set(def.moves(u).map((t) => def.dragged(t)));
    expect([...ids].sort()).toEqual(["ap-knob", "chunk-c0", "chunk-c1", "hour-knob", "min-knob"]);
    expect(def.resultPieces!(s)).toEqual([{ id: "min-knob", value: 25 }, { id: "hour-knob", value: 1 }, { id: "ap-knob", value: "p" }]);
  });

  const html = (st: TimeState) => renderToStaticMarkup(createElement(DraggableRenderer as never, { draggable: def.draggable, initialState: st, width: 900, height: 640, onDropState: () => {} } as never));

  it("draws every piece with an id, the given time once (not where a caller shows it), no reading of the hands, and nothing chosen by the length", () => {
    const s = def.start({ t: "3:15 p.m.", d: "1 hour 50 minutes" });
    const h = html(s);
    expect(h.match(/>3:15 p\.m\.</g)?.length).toBe(1);
    expect(html({ ...s, shown: ["t"] })).not.toContain(">3:15 p.m.<");
    for (const id of ["hour-knob", "min-knob", "ap-knob", "chunk-c0", "chunk-c1", "dial", "thumb-0"]) expect(h).toContain(`id="${id}"`);
    // the picture before any move is the same whatever the length is (only its own pieces differ)
    const strip = (x: string) => x.replace(/<g id="chunk-c\d"[\s\S]*?<\/g>/g, "");
    expect(strip(html(def.start({ t: "3:15 p.m.", d: "40 minutes" })))).toBe(strip(html(def.start({ t: "3:15 p.m.", d: "100 minutes" }))).replace(/<g id="chunk-c1"[\s\S]*?<\/g>/, ""));
    // no digital reading of the clock after a move: the time appears as written only for the given
    const after = html(setClock(s, { h: 1, m: 25, ap: "p" }));
    expect(after).not.toContain("1:25");
    // right and wrong builds look alike: nothing coloured by correctness
    expect(after).not.toMatch(/#(16a34a|dc2626|22c55e|ef4444)/i);
    // the taken-off chunk and the small clock under it have ids a caller can see
    const t = play("3:15 p.m.", "1 hour 50 minutes");
    for (const id of ["thumb-1", "thumb-2", "chunk-c0", "chunk-c1"]) expect(html(t)).toContain(`id="${id}"`);
  });

  it("works at the largest values: 100 hours and 100 minutes, and a length of three chunks, are played through with every drop recorded", () => {
    const s = play("12:00 a.m.", "100 hours 100 minutes");
    expect(def.result(s)).toBe(clockText(earlier({ h: 12, m: 0, ap: "a" }, 100 * 60 + 100)));
    expect(owns(s).length).toBe(2);
    const three = play("9:30 a.m.", "1 hour 20 minutes 5 minutes");
    expect(owns(three).length).toBe(3);
    expect(html(three)).toContain("thumb-3");
  });
});
