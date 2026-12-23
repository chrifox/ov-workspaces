import { writeFileSync } from "node:fs";
import { z01Relief, z02Relief, z03Relief, z04Relief, z05Cliffs, z05Relief, z06Relief } from "./mkch1-relief.mjs";
import { landmarks } from "./mkch1-landmarks.mjs";
import { detourFeatures, detourLinks, farBankZone } from "./mkch1-detours.mjs";

const STEP = 0.25;
const EXIT_RUN = 28;
const zone = (id, name, elevation, tags, outline, major = false, params = {}) => ({ id, name, major, elevation, ceiling: 0, tags, outline, params });
const zones = [
  zone("Z01", "Road start", 0, ["shrine", "teach-move"], [[8, 196], [30, 176], [70, 166], [112, 172], [150, 186], [188, 204], [198, 224], [186, 244], [150, 256], [110, 268], [100, 286], [76, 304], [40, 306], [14, 294], [6, 262], [6, 238]], false, { hills_in_zone: 2 }),
  zone("Z02", "Riverbend", 0, ["shrine"], [[248, 212], [270, 190], [310, 176], [360, 170], [410, 178], [448, 196], [462, 220], [446, 244], [408, 254], [360, 250], [320, 256], [280, 252], [256, 238]]),
  zone("Z03", "Waystation yard", 5, ["shrine", "combat-space", "dark-overtaken"], [[508, 160], [512, 120], [548, 104], [600, 100], [660, 100], [708, 108], [736, 134], [742, 176], [726, 214], [690, 236], [630, 242], [570, 238], [528, 222], [510, 194]], true),
  zone("Z04", "Hollow (dead ring)", 8, ["guide-traces", "dead-ring"], [[742, 66], [752, 40], [780, 22], [816, 20], [846, 38], [856, 68], [850, 100], [864, 118], [862, 139], [848, 147], [834, 139], [800, 134], [766, 128], [746, 102]], true),
  zone("Z05", "Cliff foot (guide boss)", 11, ["boss", "shrine", "restore-or-kill"], [[906, 70], [914, 40], [942, 18], [980, 14], [1008, 28], [1020, 60], [1016, 96], [996, 126], [958, 138], [922, 128], [904, 102]], true),
  zone("Z06", "Arch knoll", 8, ["optional", "lookout", "sees-arches"], [[428, 64], [440, 40], [474, 24], [514, 24], [546, 44], [552, 72], [530, 94], [490, 100], [450, 90]], false, { hills_in_zone: 1.5 }),
];

const WANDER_STEP = 5;
const WANDER_SHARE = 0.07;
const WANDER_MAX = 5;
const FAR_WANDER_SHARE = 0.15;
const FAR_WANDER_MAX = 11;
const NEAR_SEGMENTS = 2;
const wander = (path, seed) => {
  const phase = (k) => ((Math.sin((seed + k) * 12.9898) * 43758.5453) % 1 + 1) % 1;
  const out = [path[0]];
  path.slice(1).forEach((b, i) => {
    const a = path[i];
    const length = Math.hypot(b[0] - a[0], b[1] - a[1]);
    const n = Math.max(2, Math.round(length / WANDER_STEP));
    const amp = i < NEAR_SEGMENTS ? Math.min(WANDER_MAX, length * WANDER_SHARE) : Math.min(FAR_WANDER_MAX, length * FAR_WANDER_SHARE);
    const p1 = phase(i * 2);
    const p2 = phase(i * 2 + 1);
    for (let k = 1; k < n; k++) {
      const t = k / n;
      const wave = 0.65 * Math.sin(Math.PI * 2 * (t * 1.3 + p1)) + 0.35 * Math.sin(Math.PI * 2 * (t * 2.9 + p2));
      const offset = amp * Math.sin(Math.PI * t) * wave;
      out.push([a[0] + (b[0] - a[0]) * t - ((b[1] - a[1]) / length) * offset, a[1] + (b[1] - a[1]) * t + ((b[0] - a[0]) / length) * offset].map((v) => Math.round(v * 10) / 10));
    }
    out.push(b);
  });
  return out;
};
const main = wander([[84, 226], [150, 216], [230, 224], [300, 230], [345, 226], [420, 212], [500, 196], [570, 186], [636, 180], [700, 166], [780, 126], [796, 118], [812, 108], [826, 100], [850, 104], [878, 114], [898, 106], [886, 94], [914, 86], [950, 74], [1004, 62], [1034, 58]], 1);
const runPath = [[30, 298], [50, 286], [64, 262], [76, 240], [84, 226]];
const runAt = (x) => {
  const i = runPath.findIndex((b, k) => k > 0 && x <= b[0]);
  const a = runPath[i - 1];
  const b = runPath[i];
  return [x, Math.round((a[1] + ((b[1] - a[1]) * (x - a[0])) / (b[0] - a[0])) * 10) / 10];
};
const alt = wander([[345, 226], [395, 190], [420, 150], [450, 112], [482, 101], [514, 92], [524, 68], [548, 100], [560, 140], [570, 186]], 2);
const river = [[900, 284], [850, 270], [830, 262], [770, 268], [710, 284], [650, 292], [590, 284], [530, 268], [496, 246], [478, 228], [452, 226], [428, 238], [392, 252], [360, 260], [330, 258], [290, 266], [250, 276], [200, 298], [140, 316], [70, 324], [-20, 326]];
const cliffNorth = [[914, 40], [942, 18], [980, 14], [1008, 28], [1017, 52]];
const cliffSouth = [[1019, 70], [1016, 96], [996, 126], [958, 138]];
const cliffWest = [[914, 40], [909, 56], [906, 70], [905.6, 82]];
const cliffSouthWest = [[922, 128], [958, 138]];

const inside = (p, o) => o.reduce((c, q, i) => { const r = o[(i + o.length - 1) % o.length]; return (q[1] > p[1]) !== (r[1] > p[1]) && p[0] < ((r[0] - q[0]) * (p[1] - q[1])) / (r[1] - q[1]) + q[0] ? !c : c; }, false);
const zoneAt = (p) => zones.findIndex((q) => inside(p, q.outline));
const samples = (path) => {
  const out = [];
  path.slice(1).forEach((b, i) => {
    const a = path[i];
    const n = Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / STEP);
    for (let k = 0; k < n; k++) out.push([a[0] + ((b[0] - a[0]) * k) / n, a[1] + ((b[1] - a[1]) * k) / n]);
  });
  return out.concat([path[path.length - 1]]);
};
const round = (p) => p.map((v) => Math.round(v * 100) / 100);
const crossings = (path) => {
  const out = [];
  let last = -1;
  let lastPoint = null;
  let leftAt = null;
  let from = null;
  samples(path).forEach((p) => {
    const at = zoneAt(p);
    if (at !== last) {
      if (last >= 0) { leftAt = lastPoint; from = zones[last].id; }
      if (at >= 0 && from && zones[at].id !== from) out.push({ from, to: zones[at].id, a: round(leftAt), b: round(p) });
      last = at;
    }
    lastPoint = p;
  });
  return out;
};
const exitFrom = (path) => {
  const pts = samples(path);
  const i = pts.length - 1 - [...pts].reverse().findIndex((p) => zoneAt(p) >= 0) + 1;
  const a = pts[i - 1];
  const prev = pts[i - 2];
  const len = Math.hypot(a[0] - prev[0], a[1] - prev[1]);
  return { from: zones[zoneAt(a)].id, a: round(a), b: round([a[0] + ((a[0] - prev[0]) / len) * EXIT_RUN, a[1] + ((a[1] - prev[1]) / len) * EXIT_RUN]) };
};

const order = (id) => zones.findIndex((q) => q.id === id);
const mainLinks = crossings(main).filter((l) => order(l.to) > order(l.from));
const links = [
  ...mainLinks.map((l) => ({ ...l, width: 6 })),
  ...crossings(alt).map((l) => ({ ...l, width: 4, kind: "optional" })),
];
const chain = mainLinks.map((l) => `${l.from}>${l.to}`).join(" ");
if (chain !== "Z01>Z02 Z02>Z03 Z03>Z04 Z04>Z05") throw new Error(`main road links: ${chain}`);
const exit = exitFrom(main);

const onRoad = (at) => {
  let best = { d: Infinity, p: at };
  main.slice(1).forEach((b, i) => {
    const a = main[i];
    const ex = b[0] - a[0];
    const ey = b[1] - a[1];
    const t = Math.max(0, Math.min(1, ((at[0] - a[0]) * ex + (at[1] - a[1]) * ey) / (ex * ex + ey * ey)));
    const p = [a[0] + t * ex, a[1] + t * ey];
    const d = Math.hypot(at[0] - p[0], at[1] - p[1]);
    if (d < best.d) best = { d, p: p.map((v) => Math.round(v * 10) / 10) };
  });
  return best.p;
};
const beside = (at, offset) => {
  const on = onRoad(at);
  let seg = [main[0], main[1]];
  let best = Infinity;
  main.slice(1).forEach((b, i) => {
    const a = main[i];
    const d = Math.min(Math.hypot(on[0] - a[0], on[1] - a[1]) + Math.hypot(on[0] - b[0], on[1] - b[1]) - Math.hypot(b[0] - a[0], b[1] - a[1]));
    if (d < best) { best = d; seg = [a, b]; }
  });
  const len = Math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]);
  return [Math.round((on[0] - ((seg[1][1] - seg[0][1]) / len) * offset) * 10) / 10, Math.round((on[1] + ((seg[1][0] - seg[0][0]) / len) * offset) * 10) / 10];
};
const WAYMARK_SIDE = -5;
const SHRINE_SIDE = 6;
const waymarkSpots = [[170, 226], mainLinks[0].b, mainLinks[1].b, mainLinks[2].b, [920, 82]];
const fordSpur = [onRoad([300, 231]), [303, 245], [307, 259], [311, 268], [315, 281]];
const lipSpur = [[524, 68], [506, 72], [498, 46], [500, 33], [483, 46]];
const allZones = [...zones, farBankZone(river)];
const scene = {
  version: 1,
  name: "ch1-low-road",
  map: { height: 440, z_origin: 360, units: "metres", origin_in_world_map_v1: [80, 580], world_map_m_per_px: 2 },
  defaults: { door_width: 5.0, corridor_height: 5.0, max_ramp_grade: 0.4, max_ramp_length: 120.0 },
  zones: allZones,
  links: [...links, ...detourLinks(allZones)],
  exits: [{ ...exit, width: 8, elevation: 11, label: "Ch 2 The Climb" }],
  features: [
    ...z02Relief(river, main),
    ...z01Relief(main),
    ...z03Relief(main),
    ...z04Relief(),
    ...z05Relief(),
    ...z06Relief(),
    ...z05Cliffs(cliffNorth, cliffSouth, cliffWest, cliffSouthWest),
    { type: "path", role: "main", path: main, width: 4 },
    { type: "path", role: "alt", path: alt, width: 2.5 },
    { type: "path", role: "alt", path: runPath, width: 4 },
    { type: "path", role: "alt", path: fordSpur, width: 2.5 },
    { type: "path", role: "alt", path: lipSpur, width: 2 },
    { type: "building", kind: "ruin", centre: [640, 142], size: [50, 34, 5], yaw: 0, open: ["s"], label: "Waystation" },
    { type: "well", centre: [688, 200], radius: 3, label: "well" },
    { type: "hollow", centre: [800, 78], radius: 44, label: "Hollow, dead ring" },
    { type: "shrine", id: "S1", n: 1, zone: "Z01", at: [128.5, 233] },
    { type: "shrine", id: "S2", n: 2, zone: "Z02", at: beside([345, 226], SHRINE_SIDE) },
    { type: "shrine", id: "S3", n: 3, zone: "Z03", at: [596, 200] },
    { type: "shrine", id: "S4", n: 4, zone: "Z06", at: [520, 60] },
    { type: "shrine", id: "S5", n: 5, zone: "Z05", at: [930, 96] },
    {type:"shrine", id:"S1b", n:6, zone:"Z02", at:[262, 204]},
    {type:"shrine", id:"S2b", n:7, zone:"Z02", at:[438, 222]},
    {type:"shrine", id:"S2c", n:8, zone:"Z03", at:[528, 203]},
    {type:"shrine", id:"S3b", n:9, zone:"Z03", at:[684, 204]},
    {type:"shrine", id:"S3c", n:10, zone:"Z04", at:[775, 115]},
    {type:"shrine", id:"S4b", n:11, zone:"Z05", at:[910, 110]},
    { type: "lookout", id: "L-arches", zone: "Z06", at: [482, 46], sees: "Ch 3 arches, about 650 m north-north-west" },
    { type: "boss", id: "B-guide", zone: "Z05", at: [972, 60], label: "Guide (boss, restore or kill)" },
    { type: "marker", id: "spawn", kind: "spawn", zone: "Z01", at: [34, 297], clear: 8 },
    { type: "marker", id: "spawn-p2", kind: "spawn-p2", zone: "Z01", at: [52, 303], clear: 6, note: "a little way down the river from the first pilgrim, same wounded state" },
    { type: "marker", id: "prop-rod", kind: "glimpse", zone: "Z01", at: [38, 300], prop: "rod" },
    { type: "marker", id: "prop-bait-tin", kind: "glimpse", zone: "Z01", at: [41, 298.5], prop: "bait-tin" },
    { type: "marker", id: "prop-creel-1", kind: "glimpse", zone: "Z01", at: [30, 301], prop: "creel" },
    { type: "marker", id: "prop-creel-2", kind: "glimpse", zone: "Z01", at: [56, 300], prop: "creel" },
    { type: "marker", id: "O1", kind: "obelisk", zone: "Z06", at: [492, 62], height: 30, note: "chapter obelisk, a far landmark for bearings that stands above the treeline or cavern roof" },
    { type: "marker", id: "guide-start", kind: "guide-start", zone: "Z01", at: [133, 228.4], clear: 15 },
    { type: "marker", id: "guide-gift", kind: "guide-gift", zone: "Z01", at: beside([174, 226], WAYMARK_SIDE - 2.5) },
    { type: "marker", id: "E-Z01-boar", kind: "encounter", zone: "Z01", at: [187, 222], count: 1, species: "boar", role: "weak", aggro_radius: 14, trail: [[172, 227], [180, 225], [187, 222]], note: "lone wounded boar on the blood trail after W1" },
    { type: "marker", id: "hollow-z01", kind: "hollow", zone: "Z01", at: beside([160, 226], -20), contains: ["lean-to", "torch", "letter", "keepsake"], keepsake: "kp-hollow-letter", note: "side hollow 20 m off the road after S1" },
    { type: "marker", id: "torch-z01-hollow", kind: "torch", zone: "Z01", at: beside([160, 226], -18), lit: 0 },
    { type: "marker", id: "ledge-z01", kind: "ledge", zone: "Z01", at: [145, 191], coop: "boost", note: "co-op boost ledge above the hollow" },
    { type: "marker", id: "cache-arch", kind: "cache", zone: "Z01", at: beside([222, 226], 9), note: "cache beside the low arch" },
    { type: "marker", id: "glimpse-cart", kind: "glimpse", zone: "Z01", at: [30, 216], prop: "cart" },
    { type: "marker", id: "glimpse-cup", kind: "glimpse", zone: "Z01", at: [32.5, 217.5], prop: "cup" },
    { type: "marker", id: "glimpse-bread", kind: "glimpse", zone: "Z01", at: [47, 222], prop: "bread" },
    { type: "marker", id: "glimpse-boot", kind: "glimpse", zone: "Z01", at: [56, 214], prop: "boot" },
    { type: "marker", id: "glimpse-pack", kind: "glimpse", zone: "Z01", at: [40, 220], prop: "pack" },
    { type: "marker", id: "glimpse-banner", kind: "glimpse", zone: "Z01", at: [78, 238], prop: "banner" },
    { type: "marker", id: "deed-dying-pilgrim", kind: "deed", zone: "Z02", at: beside([230, 221.5], -7), options: ["stay", "take-token", "leave"] },
    { type: "marker", id: "fork-z01-road", kind: "fork", zone: "Z01", at: onRoad([222, 226]) },
    { type: "marker", id: "E-Z02-sneak", kind: "encounter", zone: "Z02", at: [260, 218], count: 2, species: "boar", sleeping: 1, role: "weak", aggro_radius: 12, ambush: 1 },
    { type: "marker", id: "bloom-gate-z02", kind: "bloom-gate", zone: "Z02", at: onRoad([310, 229]) },
    { type: "marker", id: "E-Z06", kind: "encounter", zone: "Z06", at: [470, 62], count: 1, species: "stag", role: "elite", aggro_radius: 18 },
    { type: "marker", id: "E-Z03-well", kind: "encounter", zone: "Z03", at: [700, 212], count: 3, species: "boar", role: "standard", aggro_radius: 20 },
    { type: "marker", id: "E-Z03-ruin", kind: "encounter", zone: "Z03", at: [648, 152], count: 1, species: "ghoul", role: "standard", aggro_radius: 20 },
    { type: "marker", id: "torch-z03-ruin", kind: "torch", zone: "Z03", at: [654, 160], shootable: 1, lit: 1 },
    { type: "marker", id: "torch-z03-keeper", kind: "torch", zone: "Z03", at: [622, 130], lit: 0 },
    { type: "marker", id: "hearth", kind: "hearth", zone: "Z03", at: [634, 146] },
    { type: "marker", id: "E-Z03-patrol", kind: "encounter", zone: "Z03", at: [540, 225], count: 1, species: "boar", role: "standard", aggro_radius: 20, patrol: [[540, 225], [600, 232], [660, 236], [715, 215]] },
    {type:"marker", id:"E-Z03-link-west", kind:"encounter", zone:"Z03", at:[472.6, 182], count:1, species:"boar", role:"standard", aggro_radius:20},
    {type:"marker", id:"E-Z03-link-east", kind:"encounter", zone:"Z03", at:[507.4, 214.1], count:2, species:"boar", role:"standard", aggro_radius:20},
    {type:"marker", id:"E-Z03-yard-west", kind:"encounter", zone:"Z03", at:[571.7, 170.2], count:1, species:"ghoul", role:"standard", aggro_radius:20},
    {type:"marker", id:"E-Z03-yard-east", kind:"encounter", zone:"Z03", at:[703.9, 181.1], count:1, species:"boar", role:"standard", aggro_radius:20},
    {type:"marker", id:"E-Z03-link-hollow", kind:"encounter", zone:"Z03", at:[767.1, 153.9], count:1, species:"ghoul", role:"standard", aggro_radius:20},
    { type: "marker", id: "seed-clean-spring", kind: "fair-play-seed", zone: "Z02", at: [322, 236.9], note: "a still spring at the road edge in plain sight: glass-still water, thin pale ice rim, black growth stops a pace from the basin" },
    { type: "marker", id: "pilgrim-ruin", kind: "reacting-pilgrim", zone: "Z03", at: [626, 134] },
    { type: "marker", id: "guide-halt", kind: "guide-halt", zone: "Z04", at: [800, 104] },
    { type: "marker", id: "remains-ring", kind: "remains-ring", zone: "Z04", at: [800, 78], radius: 30 },
    { type: "marker", id: "seed-preserved-hand", kind: "fair-play-seed", zone: "Z04", at: [790, 86], note: "one of the dead whose hand shows no decay; reads as peaceful" },
    { type: "marker", id: "E-Z04-edge", kind: "encounter", zone: "Z04", at: [846, 96], count: 1, species: "ghoul", role: "standard", aggro_radius: 14 },
    { type: "marker", id: "body-1", kind: "body", zone: "Z04", at: [812, 70], keepsake: "kp-body-1" },
    { type: "marker", id: "body-2", kind: "body", zone: "Z04", at: [778, 66], keepsake: "kp-body-2" },
    { type: "marker", id: "body-3", kind: "body", zone: "Z04", at: [806, 94], keepsake: "kp-body-3" },
    { type: "marker", id: "boss-arena", kind: "arena", zone: "Z05", at: [960, 76], radius: 30 },
    { type: "marker", id: "boss-dog-aside", kind: "aside", zone: "Z05", at: [986, 94] },
    { type: "marker", id: "torch-z05-arena", kind: "torch", zone: "Z05", at: [930, 70], lit: 1 },
    { type: "marker", id: "scar", kind: "scar", zone: "Z05", at: [906, 76], path: [[912, 44], [908, 60], [906, 76], [907, 92]], note: "scar down the Z05 cliff face, visible from Z03" },
    { type: "marker", id: "deer", kind: "deer", zone: "Z06", at: [512, 82] },
    { type: "marker", id: "knoll-chest", kind: "chest", zone: "Z06", at: [498, 36] },
    ...waymarkSpots.map((p, i) => ({ type: "marker", id: `W${i + 1}`, kind: "waymark", zone: `Z0${i + 1}`, at: beside(p, WAYMARK_SIDE) })),
    ...landmarks({ runAt, onRoad, beside }),
    ...detourFeatures(),
    { type: "marker", id: "bastion-glow", kind: "sky-glow", at: [450, -800] },
  ],
};
for (const f of scene.features) if (f.at && !f.centre) f.centre = f.at;
writeFileSync(new URL("./ch1-low-road.scene.json", import.meta.url), JSON.stringify(scene, null, 1));
console.log(links.map((l) => `${l.from}>${l.to} ${l.kind ?? "main"}`).join(", "), "| exit from", exit.from);
