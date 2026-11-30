import { describe, expect, it } from "vitest";
import { chooseSubject } from "./load";

describe("chooseSubject: no subject is named in the game", () => {
  it("runs the stub when no subject has a DAG or the stub is asked for", () => {
    expect(chooseSubject(null, []).subject).toBeUndefined();
    expect(chooseSubject("stub", ["grade4"]).subject).toBeUndefined();
  });
  it("runs the only subject with a DAG", () => {
    expect(chooseSubject(null, ["a"])).toEqual({ subject: "a", note: undefined });
  });
  it("runs the first of several and says how to choose", () => {
    const c = chooseSubject(null, ["a", "b"]);
    expect(c.subject).toBe("a");
    expect(c.note).toContain("?content=");
  });
  it("runs the subject asked for, and the stub with a note when it has no DAG", () => {
    expect(chooseSubject("b", ["a", "b"]).subject).toBe("b");
    const c = chooseSubject("c", ["a", "b"]);
    expect(c.subject).toBeUndefined();
    expect(c.note).toContain("content/c/dag.json");
  });
});
