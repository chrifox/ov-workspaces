import { writeFileSync } from "node:fs";
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
const len = (p) => p.slice(1).reduce((s, q, i) => s + dist(q, p[i]), 0);
const round = (p) => p.map((v) => Math.round(v * 100) / 100);
const enc = (id, zone, at, count, role, creature, extra = {}) => ({ type: "marker", id, kind: "encounter", zone, at, count, role, creature, aggro_radius: 20, ...extra });
const mk = (id, kind, zone, at, extra = {}) => ({ type: "marker", id, kind, zone, at, ...extra });

const SCALE = 0.65;
const ORIGIN = [255, 395];
const EXIT_RUN = 28;
const S = (p) => round([p[0] * SCALE, p[1] * SCALE]);
const SS = (pts) => pts.map(S);
const zone = (id, name, elevation, ceiling, tags, outline, major = false) => ({ id, name, major, elevation, ceiling, tags, outline: SS(outline) });

const zones = [
  zone("Z01", "Landing pool", 118, 32, ["shrine", "fall-landing", "water"], [[20, 108], [34, 82], [62, 68], [96, 72], [122, 90], [130, 120], [124, 150], [104, 172], [72, 180], [42, 170], [24, 142]]),
  zone("Z02", "Wet gallery (middle)", 96, 20, ["shrine", "wading", "main"], [[170, 112], [196, 98], [232, 96], [262, 104], [292, 96], [322, 100], [346, 112], [350, 134], [330, 150], [296, 154], [262, 146], [230, 152], [196, 150], [172, 138]]),
  zone("Z02A", "High gallery", 100, 20, ["parallel", "dry", "ledge"], [[172, 44], [200, 24], [240, 18], [280, 26], [318, 20], [352, 34], [360, 56], [336, 68], [298, 62], [262, 70], [226, 64], [192, 66]]),
  zone("Z02C", "Low sump gallery", 90, 14, ["parallel", "flooded", "swim"], [[176, 206], [204, 188], [240, 184], [278, 194], [316, 186], [348, 198], [354, 222], [324, 238], [286, 232], [250, 240], [212, 236], [184, 230]]),
  zone("Z03", "Ferryman's crossing", 72, 18, ["shrine", "still-water", "person", "light-pocket"], [[408, 118], [418, 92], [446, 78], [480, 84], [504, 104], [508, 134], [492, 160], [460, 172], [428, 164], [410, 142]], true),
  zone("Z04", "Drowned cathedral", 46, 40, ["shrine", "lookout", "shaft-light"], [[566, 130], [582, 96], [620, 70], [672, 62], [722, 80], [752, 120], [760, 170], [742, 218], [700, 246], [646, 254], [598, 236], [572, 196]], true),
  zone("Z05", "Sump gate", 18, 14, ["shrine", "sump", "rising-signs"], [[540, 330], [560, 308], [600, 298], [648, 304], [684, 322], [690, 350], [664, 372], [620, 380], [576, 374], [548, 356]]),
  zone("Z06", "The upwelling", 3, 18, ["no-shrine", "exit"], [[372, 350], [388, 322], [424, 308], [462, 314], [488, 336], [486, 366], [458, 386], [418, 392], [386, 380]]),
];
const byId = Object.fromEntries(zones.map((z) => [z.id, z]));

const snap = (p, outline) => {
  let best = null;
  outline.forEach((q, i) => {
    const r = outline[(i + 1) % outline.length];
    const dx = r[0] - q[0];
    const dy = r[1] - q[1];
    const t = Math.max(0, Math.min(1, ((p[0] - q[0]) * dx + (p[1] - q[1]) * dy) / (dx * dx + dy * dy)));
    const c = [q[0] + dx * t, q[1] + dy * t];
    if (!best || dist(c, p) < dist(best, p)) best = c;
  });
  return round(best);
};
const link = (from, to, a, b, extra = {}) => ({ from, to, a: snap(S(a), byId[from].outline), b: snap(S(b), byId[to].outline), width: 6, ...extra });
const optional = { width: 4, kind: "optional" };
const links = [
  link("Z01", "Z02", [130, 120], [170, 125]),
  link("Z02", "Z03", [350, 124], [408, 130]),
  link("Z03", "Z04", [508, 134], [566, 150]),
  link("Z04", "Z05", [673, 250], [666, 313]),
  link("Z05", "Z06", [544, 343], [487, 350]),
  link("Z01", "Z02A", [122, 90], [172, 44], optional),
  link("Z01", "Z02C", [124, 150], [176, 208], optional),
  link("Z02A", "Z03", [360, 56], [412, 100], optional),
  link("Z02C", "Z03", [354, 222], [424, 164], optional),
];
const chain = links.slice(0, 5).map((l) => `${l.from}>${l.to}`).join(" ");
if (chain !== "Z01>Z02 Z02>Z03 Z03>Z04 Z04>Z05 Z05>Z06") throw new Error(chain);

const exitA = snap(S([372, 350]), byId.Z06.outline);
const exit = { from: "Z06", a: exitA, b: round([exitA[0] - EXIT_RUN, exitA[1]]), width: 8, elevation: 3, label: "Ch 5 The Escape (the surge begins)" };

const main = SS([[45, 118], [80, 135], [128, 124], [172, 126], [210, 122], [250, 124], [290, 120], [330, 128], [350, 126], [408, 128], [440, 120], [480, 128], [506, 134], [568, 150], [610, 128], [660, 106], [724, 132], [738, 170], [700, 228], [673, 250], [666, 313], [640, 318], [600, 324], [560, 340], [544, 343], [487, 350], [470, 330], [430, 318], [392, 336], [374, 350]]);
const galA = SS([[110, 84], [140, 66], [176, 46], [215, 40], [258, 36], [300, 44], [345, 46], [380, 66], [412, 100], [430, 106]]);
const galC = SS([[112, 160], [145, 186], [180, 208], [216, 210], [260, 214], [300, 216], [345, 212], [385, 192], [420, 166], [440, 150]]);
const shortcut = SS([[574, 336], [500, 300], [400, 272], [300, 280], [200, 272], [128, 232], [96, 184]]);

const water = (zoneId, centre, radii, surfaceBelow, depth) => ({ type: "water", zone: zoneId, centre: S(centre), radii: radii.map((r) => round([r * SCALE])[0]), surface_below: surfaceBelow, depth });
const shaft = (zoneId, centre, radius, height) => ({ type: "shaft", zone: zoneId, centre: S(centre), radius: round([radius * SCALE])[0], height });
const pillar = (diameter, points) => ({ type: "pillar", diameter, points: SS(points) });
const span = (type, from, to) => ({ type, from: S(from), to: S(to) });
const at = (p) => S(p);

const features = [
  { type: "path", role: "main", path: main, width: 4 },
  { type: "path", role: "alt", path: galA, width: 3 },
  { type: "path", role: "alt", path: galC, width: 3 },
  { type: "path", role: "shortcut", path: shortcut, width: 2 },
  { type: "stream", path: SS([[165, 128], [210, 124], [260, 128], [320, 124], [350, 128]]), width: 4, label: "wading channel, knee deep" },
  { type: "stream", path: [S([374, 352]), S([340, 356]), S([300, 372])], width: 3, label: "outflow toward the valley spring" },
  water("Z01", [68, 122], [26, 20], 1.5, 5),
  water("Z02", [205, 126], [22, 12], 1, 1.5),
  water("Z02", [300, 128], [40, 14], 1, 1.5),
  water("Z02A", [300, 48], [14, 8], 0.5, 1),
  water("Z02C", [215, 210], [38, 18], 0.5, 6),
  water("Z02C", [300, 214], [44, 18], 0.5, 6),
  water("Z03", [466, 122], [28, 22], 0.5, 4),
  water("Z04", [660, 160], [60, 44], 1, 8),
  water("Z05", [640, 345], [34, 22], 0.5, 6),
  water("Z06", [430, 350], [36, 26], 0.5, 5),
  shaft("Z01", [52, 108], 6, 32),
  shaft("Z02", [232, 124], 4, 20),
  shaft("Z04", [640, 100], 8, 40),
  shaft("Z04", [708, 190], 6, 40),
  shaft("Z04", [610, 205], 5, 40),
  shaft("Z06", [430, 350], 7, 18),
  pillar(3, [[40, 150], [110, 160]]),
  pillar(4, [[240, 40], [290, 44]]),
  pillar(5, [[610, 98], [690, 84], [740, 140], [716, 228], [612, 222], [590, 190]]),
  pillar(4, [[608, 310], [560, 360]]),
  span("ledge", [200, 64], [330, 66]),
  span("ledge", [640, 80], [700, 80]),
  span("climb", [245, 64], [245, 96]),
  span("climb", [740, 100], [770, 60]),
  span("blocked", [460, 172], [460, 200]),
  span("blocked", [200, 186], [200, 150]),
  { type: "pov", id: "pov-landing", from: at([110, 128]), to: at([40, 100]) },
  { type: "pov", id: "pov-ferry", from: at([420, 128]), to: at([470, 120]) },
  { type: "pov", id: "pov-cathedral", from: at([590, 150]), to: at([680, 92]) },
  { type: "shortcut", role: "shortcut", path: shortcut },
  { type: "lookout", id: "L-cathedral", zone: "Z04", at: at([670, 84]), sees: "the shafts of light up to the Arches" },
  { type: "boss", id: "B-ferryman", zone: "Z03", at: at([452, 126]), label: "Ferryman (restore, kill, skip, keep the loop)" },
  { type: "shrine", id: "S1", n: 1, zone: "Z01", at: at([98, 98]) },
  { type: "shrine", id: "S2", n: 2, zone: "Z02", at: at([232, 138]) },
  { type: "shrine", id: "S3", n: 3, zone: "Z02C", at: at([260, 226]) },
  { type: "shrine", id: "S4", n: 4, zone: "Z03", at: at([424, 148]) },
  { type: "shrine", id: "S5", n: 5, zone: "Z04", at: at([590, 160]) },
  { type: "shrine", id: "S6", n: 6, zone: "Z05", at: at([574, 332]) },
  mk("spawn", "spawn", "Z01", at([44, 118])),
  mk("O4", "obelisk", "Z04", [433, 94], { height: 30, note: "chapter obelisk, a far landmark for bearings that stands above the treeline or cavern roof" }),
  enc("E-Z01-eel", "Z01", at([92, 132]), 1, "weak", "cave eel, water-edge lunge"),
  enc("E-Z02-bats", "Z02", at([262, 124]), 2, "standard", "blind bat pair"),
  enc("E-Z02A-eel", "Z02A", at([300, 50]), 1, "standard", "cave eel"),
  enc("E-Z02C-eel", "Z02C", at([260, 214]), 2, "standard", "cave eel pair (swimming)"),
  enc("E-Z03-light", "Z03", at([474, 138]), 1, "standard", "still fish (light), repeating"),
  enc("E-Z04-bats", "Z04", at([650, 112]), 2, "standard", "bats frozen mid-flutter, staggered attack"),
  enc("E-Z04-elite", "Z04", at([660, 172]), 1, "elite", "swarming eel mass (dark elite, mutates once)"),
  enc("E-Z05-hound", "Z05", at([620, 316]), 1, "standard", "drift hound"),
  mk("seep-ch1-black", "seep", "Z02", at([320, 112]), { note: "where the Ch1 black surfaces, if the guide was restored: dark seep drawn upslope by the drift" }),
  mk("deed-ferryman", "deed", "Z03", at([436, 128]), { options: ["restore", "kill", "skip", "keep-loop", "mercy"] }),
  mk("toy", "keepsake", "Z03", at([498, 148]), { note: "the child's toy on the far bank; take, leave, or return it to a shrine" }),
  mk("sign-counter-pilgrim", "lore", "Z02", at([336, 134]), { note: "the Counter-Pilgrim's last sign: a marked stone and a note; they walk on ahead" }),
  mk("flood-start", "flood-line", "Z05", at([660, 338]), { note: "water level reference for the Ch5 surge" }),
];
for (const f of features) if (f.at && !f.centre) f.centre = f.at;

const all = zones.flatMap((z) => z.outline).concat(features.filter((f) => f.path).flatMap((f) => f.path));
const maxY = Math.max(...all.map((p) => p[1]));
const scene = {
  version: 1,
  name: "ch4-aquifer",
  map: { height: Math.ceil(maxY + 60), z_origin: Math.ceil(maxY + 60), units: "metres", origin_in_world_map_v1: ORIGIN, world_map_m_per_px: 2 },
  defaults: { door_width: 5.0, corridor_height: 5.0, max_ramp_grade: 1.2, max_ramp_length: 160.0 },
  zones,
  links,
  exits: [exit],
  features,
};
writeFileSync(new URL("./ch4-aquifer.scene.json", import.meta.url), JSON.stringify(scene, null, 1));
console.log(`main ${Math.round(len(main))} m, shortcut ${Math.round(len(shortcut))} m`);
