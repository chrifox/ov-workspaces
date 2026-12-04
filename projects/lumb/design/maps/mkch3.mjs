import { writeFileSync } from "node:fs";

const DEFAULT_STEP = 2;
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
const len = (p) => p.slice(1).reduce((s, q, i) => s + dist(q, p[i]), 0);
const dense = (pts, step = DEFAULT_STEP) => {
  const n = pts.length;
  const at = (i) => pts[Math.max(0, Math.min(n - 1, i))];
  const out = [];
  for (let i = 0; i < n - 1; i++) {
    const [p0, p1, p2, p3] = [at(i - 1), at(i), at(i + 1), at(i + 2)];
    const c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
    const c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
    const k = Math.max(2, Math.ceil(dist(p1, p2) / step));
    for (let j = 0; j < k; j++) {
      const t = j / k;
      const u = 1 - t;
      out.push([0, 1].map((a) => u * u * u * p1[a] + 3 * u * u * t * c1[a] + 3 * u * t * t * c2[a] + t * t * t * p2[a]));
    }
  }
  out.push(pts[n - 1]);
  return out;
};

const STEP = 0.25;
const EXIT_RUN = 28;
const zone = (id, name, elevation, tags, outline, major = false) => ({ id, name, major, elevation, ceiling: 0, tags, outline });
const zones = [
  zone("Z01", "The rim road", 182, ["shrine", "first-daylight", "sees-arches"], [[904, 298], [884, 276], [854, 264], [820, 272], [794, 292], [790, 318], [808, 342], [846, 354], [884, 352], [906, 332]]),
  zone("Z02", "The barred bridge", 184, ["shrine", "gorge", "barred-bridge"], [[758, 316], [746, 276], [716, 248], [672, 238], [628, 244], [594, 266], [580, 306], [588, 346], [616, 376], [664, 388], [712, 380], [746, 352]]),
  zone("Z03", "Safe ground loop", 183, ["shrine", "lookout", "sees-low-road"], [[738, 242], [758, 196], [760, 140], [744, 86], [706, 44], [656, 20], [596, 14], [540, 26], [494, 56], [470, 96], [482, 126], [528, 128], [566, 112], [606, 106], [646, 118], [676, 146], [680, 190], [690, 228], [716, 240]]),
  zone("Z04", "The still valley", 181, ["shrine", "light", "wonder", "stillness"], [[452, 96], [470, 140], [466, 200], [436, 252], [388, 284], [332, 288], [292, 262], [270, 214], [278, 160], [310, 114], [360, 88], [412, 82]], true),
  zone("Z05", "The apprentice", 180, ["shrine", "boss", "person"], [[284, 306], [274, 280], [244, 264], [206, 266], [178, 286], [168, 320], [178, 354], [212, 372], [250, 368], [278, 340]], true),
  zone("Z06", "The failing arch", 178, ["staged-fall", "dark-erosion", "no-shrine"], [[150, 326], [146, 294], [118, 272], [84, 268], [56, 284], [44, 318], [50, 352], [80, 374], [118, 374], [146, 352]]),
];

const main = [[884, 308], [836, 310], [796, 312], [756, 310], [722, 306], [700, 296], [692, 270], [704, 244], [716, 200], [722, 152], [702, 94], [650, 50], [590, 44], [546, 58], [512, 82], [488, 100], [452, 106], [418, 124], [372, 132], [334, 158], [326, 204], [362, 232], [398, 250], [352, 262], [312, 268], [270, 296], [228, 312], [190, 322], [150, 324], [118, 326], [90, 330], [62, 330], [30, 330]];
const shortcut = [[262, 298], [330, 240], [420, 170], [520, 130], [620, 108], [680, 120], [722, 152]];
const oldRoad = [[790, 314], [740, 314], [700, 312], [652, 308], [606, 308], [566, 302], [524, 290]];
const gorge = [[640, 126], [634, 190], [628, 250], [626, 310], [624, 370], [620, 412]];
const plateauStream = [[300, 392], [236, 396], [176, 390], [128, 372], [96, 352], [72, 336], [62, 330]];

const inside = (p, o) => o.reduce((c, q, i) => { const r = o[(i + o.length - 1) % o.length]; return (q[1] > p[1]) !== (r[1] > p[1]) && p[0] < ((r[0] - q[0]) * (p[1] - q[1])) / (r[1] - q[1]) + q[0] ? !c : c; }, false);
const zoneAt = (p) => zones.findIndex((q) => inside(p, q.outline));
const round = (p) => p.map((v) => Math.round(v * 100) / 100);
const crossings = (path) => {
  const out = [];
  let last = -1;
  let lastPoint = null;
  let leftAt = null;
  let from = null;
  dense(path, STEP).forEach((p) => {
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
  const pts = dense(path, STEP);
  const i = pts.length - 1 - [...pts].reverse().findIndex((p) => zoneAt(p) >= 0) + 1;
  const a = pts[i - 1];
  const prev = pts[i - 2];
  const d = dist(a, prev);
  return { from: zones[zoneAt(a)].id, a: round(a), b: round([a[0] + ((a[0] - prev[0]) / d) * EXIT_RUN, a[1] + ((a[1] - prev[1]) / d) * EXIT_RUN]) };
};
const thin = (path) => dense(path).filter((_, i, a) => i % 3 === 0 || i === a.length - 1).map(round);

const order = (id) => zones.findIndex((q) => q.id === id);
const mainLinks = crossings(main).filter((l) => order(l.to) > order(l.from));
const links = mainLinks.map((l) => ({ ...l, width: 6 }));
const chain = mainLinks.map((l) => `${l.from}>${l.to}`).join(" ");
if (chain !== "Z01>Z02 Z02>Z03 Z03>Z04 Z04>Z05 Z05>Z06") throw new Error(`main road links: ${chain}`);
const exit = exitFrom(main);

const enc = (id, zone, at, count, role, creature) => ({ type: "marker", id, kind: "encounter", zone, at, count, role, creature, aggro_radius: 20 });
const mk = (id, kind, zone, at, extra = {}) => ({ type: "marker", id, kind, zone, at, ...extra });
const relief = (path, width, height) => ({ type: "relief", path, width, height });
const scene = {
  version: 1,
  name: "ch3-arches",
  map: { height: 420, z_origin: 420, units: "metres", origin_in_world_map_v1: [250, 300], world_map_m_per_px: 2 },
  defaults: { door_width: 5.0, corridor_height: 5.0, max_ramp_grade: 0.4, max_ramp_length: 120.0 },
  zones,
  links,
  exits: [{ ...exit, width: 8, elevation: 178, label: "Ch 4 The Aquifer (staged fall, one-way)" }],
  features: [
    { type: "stream", path: gorge, width: 8, label: "gorge stream, far below the lip" },
    relief(gorge, 70, -45),
    { type: "stream", path: plateauStream, width: 3, label: "plateau stream sinks at the fall hole" },
    { type: "water", centre: [372, 205], radii: [24, 16], label: "still pool, does not flow" },
    relief([[330, 215], [420, 165]], 190, -8),
    relief([[560, 66], [520, 92]], 44, 5),
    relief([[740, 190], [736, 120]], 36, 4),
    relief([[820, 304], [900, 308]], 50, 3),
    relief([[136, 326], [116, 327]], 60, -14),
    relief([[110, 328], [84, 330]], 50, -34),
    relief([[80, 330], [60, 330]], 36, -60),
    { type: "cliff", path: [[676, 146], [668, 210], [656, 262], [652, 300]] },
    { type: "cliff", path: [[652, 316], [654, 360], [662, 392]] },
    { type: "cliff", path: [[606, 112], [598, 190], [590, 262], [590, 300]] },
    { type: "cliff", path: [[590, 316], [596, 360], [606, 396]] },
    { type: "cliff", path: [[388, 290], [332, 294], [290, 268]] },
    { type: "cliff", path: [[150, 292], [118, 270], [84, 266], [56, 282]] },
    { type: "cliff", path: [[56, 356], [80, 378], [118, 378], [148, 354]] },
    { type: "blocked", from: [606, 308], to: [652, 308] },
    { type: "path", role: "road", path: oldRoad, width: 3 },
    { type: "path", role: "main", path: thin(main), width: 4 },
    { type: "path", role: "shortcut", path: thin(shortcut), width: 2 },
    { type: "shrine", id: "S1", n: 1, zone: "Z01", at: [880, 308] },
    { type: "shrine", id: "S2", n: 2, zone: "Z02", at: [722, 306] },
    { type: "shrine", id: "S3", n: 3, zone: "Z03", at: [722, 152] },
    { type: "shrine", id: "S4", n: 4, zone: "Z04", at: [452, 120] },
    { type: "shrine", id: "S5", n: 5, zone: "Z05", at: [262, 298] },
    { type: "lookout", id: "L-loop", zone: "Z03", at: [744, 160], sees: "the Ch2 cliff and the low road beyond, in the state the guide deed left it" },
    { type: "boss", id: "B-apprentice", zone: "Z05", at: [214, 332], label: "Smith's apprentice, stilled (restore, kill, skip)" },
    mk("spawn", "spawn", "Z01", [890, 308]),
  mk("O3", "obelisk", "Z03", [656, 126], { height: 30, note: "chapter obelisk, a far landmark for bearings that stands above the treeline or cavern roof" }),
    mk("barred-bridge", "landmark", "Z02", [630, 308], { note: "the old pilgrim road ends at the barred bridge; the road was rerouted over safe ground" }),
    mk("arches-view", "landmark", "Z01", [830, 308], { note: "the arches seen across the gorge, as promised in Ch1" }),
    mk("overlook-east", "landmark", "Z03", [742, 200], { note: "overlook on the gorge lip" }),
    mk("overlook-head", "landmark", "Z03", [640, 36], { note: "overlook round the gorge head" }),
    mk("failing-arch", "landmark", "Z06", [130, 300], { note: "the arch spalling and shedding slabs" }),
    enc("E-Z01-hawk", "Z01", [860, 302], 1, "weak", "raptor (hawk), fixed-line dive"),
    enc("E-Z02-hare", "Z02", [742, 300], 1, "weak", "frozen hare, rigid hop pattern"),
    enc("E-Z02-pair", "Z02", [694, 262], 2, "standard", "eroded burrower pair (dark side)"),
    enc("E-Z03-burrower", "Z03", [704, 196], 1, "standard", "eroded burrower"),
    enc("E-Z03-hawk", "Z03", [610, 36], 1, "standard", "raptor (hawk), curving dive"),
    enc("E-Z04-hare", "Z04", [446, 168], 1, "elite", "frozen hare (light elite), passed by standing still"),
    enc("E-Z04-hawk", "Z04", [292, 172], 1, "standard", "stilled hawk, repeating loop"),
    enc("E-Z04-swallows", "Z04", [350, 122], 3, "standard", "frozen swallows, passed by standing still"),
    enc("E-Z05-guard", "Z05", [236, 292], 2, "standard", "stilled hawk pair"),
    mk("npc-counter-pilgrim-2", "npc", "Z03", [548, 46], { note: "Counter-Pilgrim, older; warns about the drop; knows the guide's marks" }),
    mk("seed-still-person", "fair-play-seed", "Z04", [402, 162], { note: "a person standing very still, eyes open, a hand that has not aged: 'Stay. It is safe here.'" }),
    mk("deed-apprentice", "deed", "Z05", [222, 322], { options: ["restore", "kill", "skip", "mercy"] }),
    mk("deed-stillness", "deed", "Z04", [418, 150], { options: ["stay-a-while", "leave"] }),
    mk("fall-start", "fall", "Z06", [136, 324], { note: "staged fall in three drops: collapse, rubble slope, chute; no death risk; one-way" }),
    mk("fall-slope", "fall", "Z06", [96, 328]),
    mk("fall-chute", "fall", "Z06", [70, 330]),
    mk("fall-hole", "fall", "Z06", [62, 330]),
    mk("light-valley", "state-area", "Z04", [372, 185], { radius: 95 }),
    mk("bastion-glow", "sky-glow", null, [540, -360]),
  ],
};
for (const f of scene.features) if (f.at && !f.centre) f.centre = f.at;
for (const f of scene.features) if (f.type === "shrine" && zoneAt(f.at) !== order(f.zone)) throw new Error(`${f.id} outside ${f.zone}`);
for (const f of scene.features) if (f.type === "marker" && f.zone && f.kind !== "sky-glow" && zoneAt(f.at) !== order(f.zone)) throw new Error(`${f.id} outside ${f.zone}`);
writeFileSync(new URL("./ch3-arches.scene.json", import.meta.url), JSON.stringify(scene, null, 1));
console.log(Math.round(len(dense(main.slice(0, -1).concat([exit.a])))) , links.map((l) => `${l.from}>${l.to}`).join(" "), "| exit from", exit.from, "| shortcut", Math.round(len(dense(shortcut))));
