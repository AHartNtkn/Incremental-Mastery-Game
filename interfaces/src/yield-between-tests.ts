// Vitest setup file of the interfaces and game suites (their vite.config.ts `test.setupFiles`).
//
// A Vitest worker sends each test's progress to the main process by RPC and drops the call with
// "Timeout calling onTaskUpdate" when no reply has been read within 60 s. The reply is read only
// when the worker's event loop turns, and Vitest runs a file's tests one after another on promise
// continuations alone, so a file of synchronous tests never turns it: three forecast tests of 20 to
// 29 s each under the push gate's parallel suites held the loop past 60 s, and the gate refused the
// push on that harness error with every test passing (2026-12-01, 4 of 5 pushes of one thread).
//
// After every test this waits for one turn of the event loop. setImmediate runs in the check phase,
// after the poll phase that reads the pending reply, so every reply is read between tests and only a
// single test that runs 60 s by itself can still lose it. Such a test is failed here by name, since
// it has broken the worker's RPC whatever its own result.
import { afterEach } from "vitest";
import { setImmediate as turn } from "node:timers/promises";

const RPC_TIMEOUT_MS = 60_000; // birpc's default, which Vitest 3 uses for the worker's calls

afterEach(async (ctx) => {
  const start = ctx.task.result?.startTime;
  await turn();
  if (start !== undefined && Date.now() - start >= RPC_TIMEOUT_MS)
    throw new Error(`"${ctx.task.name}" held the Vitest worker for ${Math.round((Date.now() - start) / 1000)} s, ` +
      `past its ${RPC_TIMEOUT_MS / 1000} s RPC timeout: split it into tests that each finish well inside that.`);
});
