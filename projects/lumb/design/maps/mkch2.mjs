import { writeFileSync } from "node:fs";

const STEP = 0.25;
const EXIT_RUN = 28;
const zone = (id, name, elevation, tags, outline, major = false) => ({ id, name, major, elevation, ceiling: 0, tags, outline });
const zones = [
  zone("Z01", "Cliff foot ledge", 12, ["shrine", "lookout", "deed-payoff"], [[16, 340], [26, 324], [52, 318], [88, 320], [112, 314], [132, 322], [142, 336], [138, 350], [116, 360], [84, 364], [48, 362], [24, 356]]),
  zone("Z02", "Lower switchbacks", 55, ["shrine", "climb"], [[186, 314], [206, 320], [246, 318], [290, 320], [322, 316], [344, 306], [350, 290], [348, 268], [346, 250], [330, 244], [296, 246], [258, 244], [222, 246], [196, 246], [176, 252], [168, 270], [172, 290], [182, 304]]),
  zone("Z03", "Ledge settlement", 96, ["optional", "shrine", "adapted-settlement", "elder"], [[262, 164], [258, 148], [236, 140], [198, 136], [160, 140], [130, 148], [118, 164], [126, 184], [154, 198], [198, 202], [236, 200], [256, 186]], true),
  zone("Z04", "Chimney stair", 100, ["shrine", "vertical", "ambush"], [[292, 190], [298, 174], [320, 166], [336, 162], [336, 138], [338, 116], [350, 108], [362, 116], [364, 138], [364, 162], [380, 168], [394, 180], [396, 194], [380, 200], [346, 202], [314, 201]]),
  zone("Z05", "Resting shrine (lookout)", 152, ["shrine", "lookout", "fair-play-seed"], [[284, 100], [280, 80], [262, 64], [232, 56], [198, 60], [170, 70], [160, 88], [170, 104], [202, 112], [242, 110], [270, 112]]),
  zone("Z06", "The nest (Herd-Mother)", 180, ["boss", "creature-guardian"], [[176, 22], [190, 30], [214, 32], [244, 34], [276, 32], [304, 28], [330, 18], [336, 0], [322, -18], [296, -30], [262, -36], [226, -34], [196, -26], [178, -10]], true),
];

const main = [[34, 338], [62, 334], [96, 338], [126, 334], [158, 320], [190, 307], [240, 308], [290, 307], [326, 304], [340, 292], [334, 280], [300, 282], [250, 283], [212, 282], [194, 272], [196, 262], [214, 258], [260, 258], [300, 257], [326, 254], [338, 238], [342, 210], [344, 188], [349, 164], [350, 140], [346, 120], [336, 108], [312, 98], [284, 92], [258, 86], [232, 80], [206, 82], [204, 62], [210, 40], [208, 22], [206, 6], [212, -10], [228, -26], [232, -36], [233, -48]];
const alt = [[342, 190], [316, 188], [290, 184], [262, 176], [232, 170], [204, 168], [170, 166], [140, 162]];
const wall1 = [[168, 295], [214, 294], [260, 296], [318, 294]];
const wall2 = [[348, 270], [310, 271], [264, 269], [226, 270]];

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
const length = (path) => path.slice(1).reduce((s, q, i) => s + Math.hypot(q[0] - path[i][0], q[1] - path[i][1]), 0);

const order = (id) => zones.findIndex((q) => q.id === id);
const mainLinks = crossings(main).filter((l) => order(l.to) > order(l.from));
const links = [
  ...mainLinks.map((l) => ({ ...l, width: 6 })),
  ...crossings(alt).map((l) => ({ ...l, width: 4, kind: "optional" })),
];
const chain = mainLinks.map((l) => `${l.from}>${l.to}`).join(" ");
if (chain !== "Z01>Z02 Z02>Z04 Z04>Z05 Z05>Z06") throw new Error(`main road links: ${chain}`);
const exit = exitFrom(main);

const enc = (id, zoneId, at, count, role, creature, extra = {}) => ({ type: "marker", id, kind: "encounter", zone: zoneId, at, count, role, creature, aggro_radius: 20, ...extra });
const relief = (path, width, height) => ({ type: "relief", path, width, height });
const cliff = (path) => ({ type: "cliff", path });
const scene = {
  version: 1,
  name: "ch2-climb",
  map: { height: 424, z_origin: 424, units: "metres", origin_in_world_map_v1: [580, 440], world_map_m_per_px: 2 },
  defaults: { door_width: 5.0, corridor_height: 5.0, max_ramp_grade: 1.2, max_ramp_length: 160.0 },
  zones,
  links,
  exits: [{ ...exit, width: 8, elevation: 180, label: "Ch 3 The Arches (rim road)" }],
  features: [
    relief([[10, 392], [150, 388], [200, 352]], 50, -14),
    relief([[196, 338], [336, 334]], 36, -12),
    relief([[140, 224], [290, 224]], 36, 14),
    relief([[170, 122], [270, 122]], 22, 14),
    relief([[196, 44], [290, 44]], 20, 10),
    relief([[322, 112], [322, 164]], 20, 22),
    relief([[378, 112], [378, 164]], 20, 22),
    relief(wall1, 12, 6),
    relief(wall2, 12, 6),
    cliff([[18, 328], [40, 320], [52, 318], [88, 320], [112, 314], [132, 320], [141, 332]]),
    cliff([[176, 252], [196, 246], [222, 246], [258, 244], [296, 246], [318, 245]]),
    cliff(wall1),
    cliff(wall2),
    cliff([[336, 162], [336, 138], [338, 116]]),
    cliff([[364, 162], [364, 138], [362, 116]]),
    cliff([[130, 148], [160, 140], [198, 136], [236, 140], [258, 148]]),
    cliff([[170, 70], [198, 60], [232, 56], [262, 64], [280, 80]]),
    cliff([[222, 33], [276, 32], [318, 23]]),
    { type: "stream", path: [[170, 200], [176, 256], [160, 322], [150, 366], [158, 420]], width: 3, label: "cliff-foot spring runs down to the valley" },
    { type: "path", role: "main", path: main, width: 4 },
    { type: "path", role: "alt", path: alt, width: 2.5 },
    { type: "path", role: "shortcut", path: [[248, 82], [262, 124], [270, 172], [250, 214], [220, 258]], width: 2 },
    { type: "building", kind: "ruin", centre: [200, 150], size: [26, 18, 4], yaw: 0, open: ["s"], label: "Elder's hall" },
    { type: "building", kind: "ruin", centre: [160, 150], size: [16, 12, 3], yaw: 0, open: ["s"], label: "Huts" },
    { type: "building", kind: "ruin", centre: [236, 152], size: [16, 12, 3], yaw: 0, open: ["s"], label: "Huts" },
    { type: "building", kind: "ruin", centre: [190, 188], size: [20, 12, 3], yaw: 0, open: ["n"], label: "Fungus store" },
    { type: "shrine", id: "S1", n: 1, zone: "Z01", at: [64, 336] },
    { type: "shrine", id: "S2", n: 2, zone: "Z02", at: [220, 258] },
    { type: "shrine", id: "S3", n: 3, zone: "Z03", at: [252, 174] },
    { type: "shrine", id: "S4", n: 4, zone: "Z04", at: [318, 184] },
    { type: "shrine", id: "S5", n: 5, zone: "Z05", at: [248, 82] },
    { type: "lookout", id: "L-switchback", zone: "Z01", at: [120, 330], sees: "the whole low road below, in the state the guide deed left it" },
    { type: "lookout", id: "L-rest", zone: "Z05", at: [188, 90], sees: "the valley at night" },
    { type: "boss", id: "B-herd-mother", zone: "Z06", at: [262, -2], label: "Herd-Mother (restore, kill, skip)" },
    { type: "climb", from: [350, 140], to: [346, 118] },
    { type: "marker", id: "spawn", kind: "spawn", zone: "Z01", at: [34, 338] },
    { type: "marker", id: "O2", kind: "obelisk", zone: "Z05", at: [208, 96], height: 30, note: "chapter obelisk, a far landmark for bearings that stands above the treeline or cavern roof" },
    enc("E-Z01-goat", "Z01", [96, 340], 1, "weak", "cliff goat"),
    enc("E-Z02-goat", "Z02", [250, 308], 1, "standard", "cliff goat"),
    enc("E-Z02-pair", "Z02", [334, 282], 2, "weak", "cliff goat and cur"),
    enc("E-Z02-wolf", "Z02", [284, 257], 1, "standard", "ledge wolf"),
    enc("E-Z03-none", "Z03", [156, 166], 0, "none", "no combat: the settlement", { aggro_radius: 0 }),
    enc("E-Z04-drop", "Z04", [350, 128], 1, "elite", "ledge wolf (drop ambush)", { patrol: null }),
    enc("E-Z04-goat", "Z04", [372, 186], 1, "standard", "cliff goat"),
    enc("E-Z05-pair", "Z05", [268, 90], 2, "standard", "cliff goat and ledge wolf"),
    enc("E-Z06-brood", "Z06", [262, -2], 3, "brood", "brood-chicks (Herd-Mother adds)"),
    { type: "marker", id: "deed-settlement", kind: "deed", zone: "Z03", at: [156, 166], options: ["restore", "leave", "skip"], note: "the elder; restoring ends the harvest and hurts a named family" },
    { type: "marker", id: "npc-elder", kind: "npc", zone: "Z03", at: [190, 170] },
    { type: "marker", id: "npc-counter-pilgrim-1", kind: "npc", zone: "Z03", at: [226, 176], note: "first Counter-Pilgrim, at the fire" },
    { type: "marker", id: "seed-still-pilgrim", kind: "fair-play-seed", zone: "Z05", at: [226, 94], note: "a pilgrim sitting very still, answers only 'rest here'" },
    { type: "marker", id: "child-name-lintel", kind: "lore", zone: "Z03", at: [138, 160], note: "the child's name, revealed here in a lullaby or lintel carving" },
    { type: "marker", id: "arena-herd", kind: "arena", zone: "Z06", at: [262, -2], radius: 24 },
    { type: "marker", id: "bastion-glow", kind: "sky-glow", at: [140, -1480] },
  ],
};
for (const f of scene.features) if (f.at && !f.centre) f.centre = f.at;
writeFileSync(new URL("./ch2-climb.scene.json", import.meta.url), JSON.stringify(scene, null, 1));
console.log(Math.round(length(main)), "m |", links.map((l) => `${l.from}>${l.to} ${l.kind ?? "main"} ${Math.round(length([l.a, l.b]))}m`).join(", "), "| exit from", exit.from);
