// Things of the world by their size, each size ten times the one before: a link of the first size is a metre long, and
// everything is drawn at its true size beside its link. For a view that goes ten times farther off, or closer.
// Each thing stands on (0, 0) and is drawn for a link 48 wide.
import type { Svgx } from "dragology";

const NIGHT = "#1e2a4a", PALE = "#cbd5e1", LIT = "#fde68a", MID = "#94a3b8", DEEP = "#64748b";
const p = (d: string, fill: string, stroke = "none", w = 2): Svgx => <path d={d} fill={fill} stroke={stroke} strokeWidth={w} strokeLinejoin="round" strokeLinecap="round" />;
const eye = (x: number, y: number, r = 1.6): Svgx => <circle cx={x} cy={y} r={r} fill={NIGHT} />;

const THINGS: Svgx[][] = [
  // a metre a link
  [
    <g>{/* a child, waving */}
      {p("M-9 0V-22M9 0V-22", "none", "#38bdf8", 9)}{p("M-13 -20V-40Q0 -50 13 -40V-20z", "#f97316")}{p("M-13 -38L-24 -24M13 -38L25 -56", "none", "#fcd9b6", 6)}
      <circle cx={0} cy={-54} r={12} fill="#fcd9b6" />{p("M-13 -55Q-10 -70 2 -68Q14 -66 13 -55Q2 -62 -13 -55z", "#78350f")}{eye(-3, -52)}{eye(5, -52)}{p("M-2 -47Q1 -44 5 -47", "none", NIGHT, 1.5)}
    </g>,
    <g>{/* a penguin */}
      {p("M-10 0h9M2 0h9", "none", "#f59e0b", 5)}{p("M-17 -4Q-20 -56 0 -58Q20 -56 17 -4z", "#0f172a", PALE, 1.5)}{p("M-10 -4Q-12 -40 0 -42Q12 -40 10 -4z", "#f8fafc")}
      {p("M-17 -34L-26 -14M17 -34L26 -14", "none", "#0f172a", 6)}<circle cx={5} cy={-49} r={3} fill="#f8fafc" />{eye(5, -49, 1.4)}{p("M12 -50L22 -46L12 -44z", "#f59e0b")}
    </g>,
    <g>{/* a dog */}
      {p("M-26 0V-18M-16 0V-18M12 0V-18M21 0V-18", "none", "#b45309", 6)}{p("M-30 -30Q-30 -38 -20 -38H16Q26 -36 25 -24V-16H-30z", "#d97706")}{p("M-29 -34L-42 -50", "none", "#d97706", 6)}
      <circle cx={29} cy={-42} r={12} fill="#d97706" />{p("M36 -42h12v8h-14z", "#d97706")}{p("M22 -52L14 -34L25 -40z", "#92400e")}{eye(32, -45)}<circle cx={48} cy={-41} r={2.6} fill={NIGHT} />
    </g>,
  ],
  // ten metres a link
  [
    <g>{/* a blue whale, thirty metres */}
      {p("M-66 -16Q-60 -44 -14 -42Q34 -40 52 -22L70 -38L66 -14L70 2L50 -10Q10 6 -40 0Q-64 -2 -66 -16z", "#60a5fa")}{p("M-64 -12Q-40 -8 -8 -8Q-30 2 -44 -1Q-62 -3 -64 -12z", "#dbeafe")}{p("M-20 -8L-10 8L0 -8z", "#3b82f6")}{eye(-44, -18, 2)}
      {p("M-36 -44Q-38 -58 -48 -58M-36 -44Q-34 -58 -24 -58", "none", PALE, 2.5)}
    </g>,
    <g>{/* a house and an oak, ten and twenty metres */}
      {p("M44 0V-48", "none", "#78350f", 8)}<circle cx={44} cy={-62} r={26} fill="#16a34a" /><circle cx={30} cy={-50} r={16} fill="#15803d" /><circle cx={58} cy={-50} r={16} fill="#22c55e" />
      {p("M-44 0V-26H4V0z", "#e2e8f0")}{p("M-50 -25L-20 -48L10 -25z", "#ef4444")}{p("M-38 -18h9v9h-9zM-10 -18h9v9h-9z", LIT)}{p("M-24 0V-14h8V0z", "#7c2d12")}
    </g>,
    <g>{/* a dinosaur, twelve metres */}
      {p("M-6 0V-16L-2 -30M12 0V-16L10 -30", "none", "#15803d", 9)}{p("M-58 -20Q-30 -34 -10 -40Q6 -50 14 -62Q18 -74 40 -72L52 -64L50 -56L30 -54Q32 -30 14 -24Q-16 -16 -58 -20z", "#22c55e")}{p("M26 -40l8 4l-4 4", "none", "#15803d", 3)}
      {p("M34 -56L50 -56", "none", "#f8fafc", 3)}{eye(33, -66, 2.2)}{p("M-34 -31l5 -9l5 6l6 -9l5 7l6 -10l4 7", "none", "#15803d", 3)}
    </g>,
  ],
  // a hundred metres a link
  [
    <g>{/* an ocean liner, three hundred metres */}
      {p("M-74 -18H74L62 0H-60z", "#1d4ed8", PALE, 1.5)}{p("M-50 -18V-28H48V-18z", "#f8fafc")}{p("M-36 -28V-36H34V-28z", "#e2e8f0")}{p("M-22 -36l-3 -16h11v16zM0 -36l-3 -16h11v16zM22 -36l-3 -16h11v16z", "#ef4444")}
      {p("M-44 -23H44M-30 -32H30", "none", "#f59e0b", 2.5)}
    </g>,
    <g>{/* the great pyramid, two hundred and thirty metres wide */}
      {p("M-56 0L0 -68L56 0z", "#eab308")}{p("M0 -68L18 0H56z", "#a16207")}{p("M-44 -14H14M-32 -29H9M-20 -44H6", "none", "#ca8a04", 2)}{p("M-66 0q8 -6 16 0M50 0q8 -6 16 0", "none", "#fde68a", 3)}
    </g>,
    <g>{/* an iron tower, three hundred metres */}
      {p("M-34 0Q-8 -40 -3 -128H3Q8 -40 34 0H22Q14 -20 0 -20Q-14 -20 -22 0z", "#c2875a")}{p("M-19 -36H19M-9 -72H9", "none", "#f1c9a5", 5)}{p("M0 -128V-144", "none", "#f1c9a5", 3)}<circle cx={0} cy={-145} r={4} fill={LIT} />
    </g>,
  ],
  // a kilometre a link
  [
    <g>{/* a mountain, four kilometres high */}
      {p("M-74 0L-34 -84L-16 -58L16 -150L74 0z", "#64748b")}{p("M16 -150L30 0H74z", "#475569")}{p("M16 -150L0 -104L10 -112L18 -98L27 -110L34 -104zM-34 -84L-44 -62L-34 -68L-26 -60L-21 -66z", "#f8fafc")}
    </g>,
    <g>{/* a volcano */}
      {p("M-76 0Q-30 -20 -16 -92H18Q32 -20 76 0z", "#7f1d1d")}{p("M-16 -92H18L10 -70L4 -84L-2 -44L-8 -80z", "#fb923c")}{p("M0 -98Q-26 -110 -14 -126Q-22 -146 2 -146Q22 -156 28 -134Q44 -124 26 -110Q18 -98 0 -98z", MID)}{p("M-24 -100l-8 -8M24 -98l10 -6", "none", "#fbbf24", 3)}
    </g>,
    <g>{/* an iceberg */}
      {p("M-60 -18L-40 -62L-20 -50L8 -96L34 -60L62 -18z", "#e0f2fe")}{p("M8 -96L14 -18H62L34 -60z", "#93c5fd")}{p("M-74 -18H74V0H-74z", "#2563eb")}{p("M-66 -10q8 -5 16 0t16 0t16 0t16 0t16 0t16 0t16 0", "none", "#bfdbfe", 2.5)}
    </g>,
  ],
  // ten kilometres a link
  [
    <g>{/* an island from the air */}
      <ellipse cx={0} cy={-52} rx={76} ry={50} fill="#1d4ed8" />{p("M-56 -50Q-50 -88 -14 -84Q10 -96 34 -76Q62 -64 48 -38Q34 -12 0 -22Q-40 -12 -56 -50z", "#fde68a")}{p("M-46 -50Q-40 -78 -12 -75Q12 -86 30 -68Q50 -60 38 -41Q26 -22 0 -31Q-34 -24 -46 -50z", "#22c55e")}{p("M-14 -50L0 -70L16 -48z", "#64748b")}{p("M-6 -60L0 -70L6 -61z", "#fff")}
    </g>,
    <g>{/* a city from the air, at night */}
      <ellipse cx={0} cy={-52} rx={74} ry={48} fill="#334155" />{p("M-64 -52H64M0 -96V-8M-44 -84L44 -20M44 -84L-44 -20", "none", LIT, 2.5)}<ellipse cx={0} cy={-52} rx={44} ry={28} fill="none" stroke={LIT} strokeWidth={2.5} /><ellipse cx={0} cy={-52} rx={20} ry={13} fill={LIT} />
    </g>,
    <g>{/* a thunderstorm, fifteen kilometres high */}
      {p("M-58 -60Q-76 -84 -46 -94Q-40 -122 -8 -112Q16 -130 38 -108Q72 -106 64 -78Q72 -56 44 -56H-40Q-54 -54 -58 -60z", DEEP)}{p("M-52 -66Q-40 -86 -14 -80Q10 -94 30 -78Q54 -80 60 -66Q56 -58 44 -56H-40z", MID)}{p("M-6 -56L-20 -28H-6L-16 0L16 -36H2L10 -56z", LIT)}
    </g>,
  ],
];
/** The thing for size `k`, one of three by `which`; past the largest there is none. */
export const thing = (k: number, which: number): Svgx => <g>{THINGS[k]?.[which % 3] ?? <g />}</g>;
