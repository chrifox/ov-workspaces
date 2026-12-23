const mark = (id, kind, zone, at, rest = {}) => ({ type: "marker", id, kind, zone, at, ...rest });
const relief = (path, width, height) => ({ type: "relief", path, width, height });
const ridge = (path, crest_width, height, left, right) => ({ type: "ridge", path, crest_width, height, left, right });
const bowl = (centre, radius, depth, floor_radius, lip = 0.3) => ({ type: "bowl", centre, radius, depth, lip, floor_radius, lip_run: 4, wall_power: 1.6 });
const pool = (centre, radii, depth = 0.4) => ({ type: "water", centre, radii, depth });
const creek = (path, width) => ({ type: "stream", path, width, bank: 0.8 });
const bank = (path, high, low) => ({ type: "cutbank", path, right: { height: high, slope: 1.0, start: 2 }, left: { height: low, slope: 0.15 }, reach: 8 });
const trail = (path, width = 1.6) => ({ type: "path", role: "alt", path, width });
const hummocks = (points, height) => points.map(([x, y, len = 5, w = 3]) => relief([[x - len / 2, y], [x + len / 2, y + 1]], w, height));

const marsh = () => [
  bowl([610, 362], 58, 0.8, 38),
  bowl([604, 366], 20, 0.5, 8),
  ridge([[528, 318], [570, 320], [620, 322], [668, 320], [700, 314]], 8, 2, 9, 9),
  ridge([[536, 412], [590, 414], [650, 410], [690, 402]], 8, 2.6, 9, 9),
  creek([[545, 352], [570, 364], [596, 386], [626, 391], [662, 386]], 3),
  creek([[582, 336], [590, 356], [596, 386]], 2),
  creek([[664, 346], [652, 366], [640, 392]], 2.2),
  bank([[570, 364], [596, 386]], 1.3, 0.2),
  bank([[626, 391], [662, 386]], 1.1, 0.2),
  pool([556, 372], [7, 4]), pool([574, 356], [4, 3]), pool([588, 394], [9, 5]), pool([634, 398], [14, 7], 0.6),
  pool([656, 368], [5, 3.5]), pool([566, 346], [5, 3]), pool([648, 342], [6, 3.5]),
  ...hummocks([[552, 358], [562, 390], [580, 372], [594, 352], [612, 396], [622, 358], [642, 372], [658, 356], [668, 376], [676, 392], [548, 336], [600, 340]], 0.7),
  relief([[630, 356], [652, 352]], 8, 1.2),
  relief([[600, 372], [628, 372]], 7, 1.0),
  ridge([[576, 354], [600, 368], [622, 372]], 2.5, 0.6, 4, 4),
  relief([[536, 334], [560, 346], [585, 358], [598, 368]], 1.6, -0.15),
  trail([[520, 320], [540, 332], [560, 344], [580, 357], [598, 367]], 1.8),
  trail([[598, 367], [622, 372], [640, 366], [652, 354], [668, 338], [684, 326], [702, 301]], 1.8),
  trail([[600, 372], [586, 378]], 1.4),
  mark("island-cache", "cache", "Z07", [642, 354], { note: "island cache on the largest islet" }),
  mark("marsh-lure-cache", "cache", "Z07", [562, 390], { note: "lure cache on a side islet, past a plank spur" }),
  mark("marsh-sunk-cart", "glimpse", "Z07", [598, 371], { prop: "sunk-cart" }),
  mark("marsh-plank-gap", "glimpse", "Z07", [611, 370], { prop: "broken-plank-gap" }),
  mark("marsh-peat-dead-1", "glimpse", "Z07", [585, 354], { prop: "peat-dead" }),
  mark("marsh-peat-dead-2", "glimpse", "Z07", [610, 362], { prop: "peat-dead" }),
  mark("marsh-peat-dead-3", "glimpse", "Z07", [626, 356], { prop: "peat-dead" }),
  mark("marsh-peat-dead-4", "glimpse", "Z07", [598, 380], { prop: "peat-dead" }),
  mark("marsh-still-leak", "glimpse", "Z07", [604, 366], { prop: "still-leak" }),
  { type: "shrine", id: "S2e", n: 13, zone: "Z07", at: [682, 330] },
];

const hut = () => [
  relief([[316, 277], [322, 290]], 3, -0.6),
  relief([[334, 296], [330, 284]], 2, -0.3),
  pool([326, 273], [5, 3]),
  relief([[334, 308], [347, 304]], 8, 0.4),
  bank([[296, 288], [340, 292], [384, 298]], 0.8, 0.2),
  ridge([[352, 316], [372, 322]], 1, 0.8, 1.5, 1.5),
  mark("hut-coin-jar", "glimpse", "Z07", [338, 308], { prop: "coin-jar" }),
  mark("hut-skiff", "glimpse", "Z07", [322, 292], { prop: "hauled-out-skiff" }),
  mark("hut-net-rack", "glimpse", "Z07", [352, 300], { prop: "net-rack" }),
];

const camp = () => [
  relief([[172, 338], [220, 342]], 16, 0.5),
  ridge([[168, 322], [172, 352], [196, 372], [226, 366], [238, 342]], 3, 1.2, 3, 3),
  ...[[178, 334], [184, 352], [210, 336], [224, 352], [204, 364]].map((c) => bowl(c, 2.5, 0.3, 1.2, 0.1)),
  bowl([234, 360], 5, 1.2, 3, 0.4),
  ridge([[242, 352], [248, 364]], 2, 1.0, 2, 2),
  relief([[170, 366], [180, 370]], 2, -0.8),
  trail([[316, 346], [270, 340], [236, 338], [212, 340]], 2),
  mark("camp-name-stone", "glimpse", "Z07", [214, 330], { prop: "chiselled-name-stone" }),
  mark("camp-tally-cart", "glimpse", "Z07", [188, 334], { prop: "tally-cart" }),
  mark("camp-flagpoles", "glimpse", "Z07", [172, 326], { prop: "empty-flagpoles" }),
  mark("camp-latrine", "glimpse", "Z07", [174, 368], { prop: "latrine-trench" }),
];

const fen = () => [
  { type: "pit", path: [[847.5, 124], [850, 126], [853.5, 124.5]], floor: 3, level: 5, tiers: [{ rise: 3, run: 2.8, ledge: 5 }, { rise: 2.4, run: 2.3, ledge: 5 }], beyond: 1, open: { toward: [0, -1], slope: 0.55 }, foot_noise: 0.7, scree: { height: 0.9, width: 1.6 } },
  ridge([[860, 119], [861, 129]], 1, 0.8, 2, 2),
  relief([[842, 145], [858, 145]], 14, 6),
  bowl([836, 100], 24, 0.5, 14),
  pool([840, 92], [5, 3.5]), pool([852, 104], [4, 3]),
  creek([[826, 106], [814, 118], [800, 126]], 1.8),
  ...hummocks([[830, 92], [846, 96], [820, 108]], 0.3),
  trail([[782, 100], [800, 103], [818, 106], [832, 108], [842, 114], [850, 115]], 1.6),
  mark("bone-pit-cache", "cache", "Z04", [850, 141], { note: "essence cache on the far ledge of the pit" }),
];

const tor = () => [
  relief([[478, 62], [492, 62]], 8, 3.5),
  { type: "cliff", path: [[474, 56], [482, 50], [494, 52]], tiers: [{ rise: 2.2, run: 1.2, ledge: 1.5 }, { rise: 1.8, run: 1.0 }], breakup: 0.3, foot_noise: 1, tier_noise: 0.3, rise: "right" },
  bowl([480, 66], 3.5, 1.5, 2, 0.2), bowl([491, 64], 3.5, 1.5, 2, 0.2),
  relief([[483, 66], [488, 64]], 1.5, -1.0),
  ...hummocks([[470, 66, 3, 2], [496, 58, 3, 2], [474, 72, 3, 2], [490, 72, 3, 2]], 1.0),
  relief([[476, 74], [484, 74]], 6, 0.4),
  mark("tor-muster-cairn", "glimpse", "Z06", [482, 76], { prop: "muster-cairn" }),
];

const cutbankCave = () => [
  relief([[478, 216], [479, 217]], 3, -2),
  relief([[472, 230], [482, 234]], 4, 0.6),
  ridge([[466, 244], [476, 246], [488, 244]], 4, 2.5, 4, 3),
  trail([[476, 232], [470, 244], [466, 252]], 1.6),
  mark("cutbank-cache", "cache", "Z02", [470, 238], { note: "side niche, spiders above it" }),
];

const pilgrimCamp = () => [
  bowl([158, 206], 14, 1.8, 6, 0.3),
  ...hummocks([[146, 200, 4, 3], [150, 194, 4, 3], [168, 196, 4, 3], [170, 212, 4, 3]], 1.2),
  bowl([160, 206], 1.2, 0.3, 0.6, 0.1),
  relief([[154, 208], [162, 208]], 4, 0.2),
  creek([[158, 214], [154, 224], [150, 236]], 1.5),
];

const ledge = () => [
  { type: "terrace", path: [[130, 196], [150, 190]], step: 3, count: 1, run: 3, tread: 8, side: "right" },
  ridge([[132, 200], [158, 196]], 1.5, 0.8, 2, 2),
  ...hummocks([[136, 188, 3, 2], [146, 186, 3, 2], [152, 188, 3, 2]], 0.9),
  trail([[150, 206], [146, 198], [143, 193]], 1.4),
  mark("ledge-view", "vista", "Z01", [143, 193], { yaw: 200 }),
];

const sheepfold = () => [
  ridge([[84, 262], [100, 262], [100, 274], [84, 274], [84, 262]], 0.8, 0.7, 1, 1),
  ridge([[102, 264], [110, 264], [110, 270], [102, 270]], 0.8, 0.7, 1, 1),
  { type: "terrace", path: [[70, 280], [110, 284]], step: 0.8, count: 2, run: 4, tread: 6, side: "right" },
  pool([72, 262], [5, 3.5], 0.5),
  relief([[78, 254], [82, 256]], 3, 1.2),
  trail([[60, 250], [76, 260], [84, 268]], 1),
  trail([[112, 282], [100, 276], [92, 270]], 1),
];

const roofLedge = () => [
  { type: "terrace", path: [[610, 126], [650, 118]], step: 2.5, count: 1, run: 3, tread: 6, side: "right" },
  mark("roof-view", "vista", "Z03", [628, 120], { yaw: 180 }),
  mark("roof-boost", "glimpse", "Z03", [622, 128], { prop: "co-op-boost-spot" }),
];

export const subzoneFeatures = () => [...marsh(), ...hut(), ...camp(), ...fen(), ...tor(), ...cutbankCave(), ...pilgrimCamp(), ...ledge(), ...sheepfold(), ...roofLedge()];
