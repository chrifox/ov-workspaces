const relief = (path, width, height) => ({ type: "relief", path, width, height });
const ridge = (path, crest_width, height, left, right) => ({ type: "ridge", path, crest_width, height, left, right });

const CUT_WIDE = { width: 14, share: 0.45 };
const CUT_NARROW = { width: 6.5, share: 0.55 };
export const roadCut = (main, x0, x1, depth) => {
  const path = main.filter((p) => p[0] >= x0 && p[0] <= x1);
  return [CUT_WIDE, CUT_NARROW].map((c) => relief(path, c.width, -depth * c.share));
};

export const z01Relief = (main) => [
  relief([[10, 140], [120, 134]], 45, 6),
  relief([[120, 196], [120, 256]], 28, 3.5),
  ...[[114, 230, 1.6], [108, 233, -1.0], [127, 233, -1.5]].map(([x, y, h]) => relief([[x, y], [x + 4, y]], 14, h)),
  relief([[153, 195.6], [157, 195.6]], 16, -2.5),
  relief([[142, 191], [148, 191]], 12, 3),
  ridge([[36, 186], [98, 178]], 16, 4.5, 26, 26),
  ridge([[152, 252], [216, 246]], 16, 4.5, 20, 18),
  ridge([[206, 184], [211, 254]], 14, 3, 26, 26),
  { type: "terrace", path: [[254, 186], [254, 262]], step: 2, count: 1, run: 32, tread: 14, side: "right", fade: 24 },
  ...roadCut(main, 192, 228, 1.8),
];

const RIVER_CORE_DEPTH = 0.85;
export const z02Relief = (river, main) => [
  { type: "stream", path: river, width: 13, bank: 2, core: { depth: RIVER_CORE_DEPTH }, label: "river, flows west from the aquifer outflow below the Climb" },
  {
    type: "fall",
    id: "fall-river-head",
    foot: [870, 274.5],
    yaw: 90,
    width: 6,
    pool: { radii: [9, 7.5], depth: 2.5 },
    ledge: 0.4,
    cave: { width: 5, height: 3.2 },
    label: "river head fall: plunge pool (the only swim) and the cave ledge behind the sheet",
  },
  relief(river, 55, -3.5),
  {
    type: "cutbank",
    path: river.filter((p) => p[0] >= 440 && p[0] <= 500),
    right: { height: 1.4, slope: 1.2, start: 5 },
    left: { height: 0.6, slope: 0.12 },
    terrace: { side: "right", at: 7.7, height: 1.1, run: 1.0 },
    reach: 26,
    graded: false,
  },
  {
    type: "cutbank",
    path: river.filter((p) => p[0] >= 340 && p[0] <= 400),
    right: { height: 1.6, slope: 1.2, start: 5 },
    left: { height: 0.6, slope: 0.12 },
    terrace: { side: "right", at: 8.0, height: 1.4, run: 1.2 },
    reach: 26,
    graded: false,
  },
  { type: "terrace", path: river.filter((p) => p[0] >= 290 && p[0] <= 500), step: 2, count: 1, run: 12, tread: 40, side: "right", start: 28, fade: 40 },
];

export const z03Relief = (main) => [
  ridge([[562, 152], [568, 214]], 8, 3, 14, 14),
  ...roadCut(main, 554, 570, 1.8),
  ridge([[566, 106], [596, 103]], 14, 2.5, 26, 26),
  ridge([[596, 102], [696, 106]], 20, 3, 8, 8),
  ridge([[604, 103], [646, 102]], 20, 2.8, 8, 4.5),
  ridge([[640, 110], [690, 108]], 20, 2.8, 8, 4.5),
  ridge([[612, 142], [672, 142]], 40, 2.5, 14, 4),
  relief([[624, 113], [662, 111]], 30, 4),
];

export const z04Relief = () => [
  { type: "bowl", centre: [800, 78], radius: 40, depth: 6, lip: 2.2, floor_radius: 20, lip_run: 12, wall_power: 1.5 },
];

const SCREE_CUT = { width: 25, extent: 12, angle: 35, at: 0.04, tongues: 0.45 };
const TIERS = [{ rise: 6, run: 2.4 }, { rise: 3.5, run: 4.5, ledge: 3, ledge_slope: 0.45 }, { rise: 7.5, run: 3 }, { rise: 2.5, run: 4 }];
const face = { tiers: TIERS, breakup: 0.35, foot_noise: 3, tier_noise: 4 };
export const z05Cliffs = (north, south, west, southWest) => [
  { type: "cliff", path: north, ...face, scree: SCREE_CUT, boulders: { count: 24, spread: 14, scale: [1.2, 2.6] } },
  { type: "cliff", path: south, ...face, boulders: { count: 10, spread: 12, scale: [1.2, 2.2] } },
  { type: "cliff", path: west, ...face, boulders: { count: 12, spread: 12, scale: [1.2, 2.4] } },
  { type: "cliff", path: southWest, ...face, tiers: TIERS.map((t) => ({ ...t, run: Math.max(t.run, t.rise * 1.2) })), boulders: { count: 10, spread: 12, scale: [1.2, 2.2] } },
];

export const z05Relief = () => [
  relief([[928, 100], [932, 100]], 26, 4),
  ridge([[934, 40], [960, 34], [992, 38]], 4, 3, 6, 6),
  ridge([[952, 116], [974, 120], [996, 112]], 4, 3, 6, 6),
];

export const z06Relief = () => [ridge([[486, 34], [484, 74]], 14, 6.5, 21, 14)];
