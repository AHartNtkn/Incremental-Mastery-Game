declare module "virtual:problems" {
  import type { ProblemSet } from "../../interfaces/src/library/problems";
  /** Per subject that has any, what loads all its skills' problems (vite-problems.ts). */
  const problems: Record<string, () => Promise<{ default: ProblemSet[] }>>;
  export default problems;
}
