import { writeFileSync } from "node:fs";
const oldRoad = [[975, 430], [935, 355], [865, 315], [790, 292]];

const OX = 740;
const OY = -170;
const STEP = 0.25;
const EXIT_RUN = 28;
const P = (x, y) => [(x - OX) * 2, (y - OY) * 2];
const zone = (id, name, elevation, tags, outline, major = false) => ({ id, name, major, elevation, ceiling: 0, tags, outline });
const zones = [
  zone("Z01", "Queue foot", 320, ["shrine", "shared-shrine", "arrival"], [[28, 900], [60, 880], [120, 872], [190, 868], [260, 862], [312, 866], [326, 890], [322, 930], [300, 968], [250, 992], [170, 1000], [96, 990], [44, 962], [26, 930]]),
  zone("Z02", "The stilled line", 332, ["shrine", "lore", "sparse-queue"], [[96, 694], [132, 684], [170, 696], [190, 726], [240, 744], [300, 762], [352, 782], [372, 806], [364, 832], [338, 838], [290, 826], [230, 818], [160, 806], [112, 776], [86, 736]]),
  zone("Z03", "Tithe stalls", 344, ["shrine", "tithe", "pay-fight-speak-sneak"], [[112, 622], [132, 580], [184, 552], [262, 544], [336, 546], [392, 560], [412, 592], [402, 626], [362, 650], [290, 656], [210, 654], [150, 648]], true),
  zone("Z04", "Gate of the terraces", 354, ["shrine", "rejoin"], [[250, 504], [262, 480], [300, 466], [346, 468], [372, 484], [376, 504], [350, 510], [300, 508]]),
  zone("Z05", "Lower terrace (hub)", 366, ["shrine", "hub", "vendors"], [[96, 420], [110, 388], [96, 352], [130, 326], [200, 314], [280, 310], [338, 322], [360, 350], [352, 392], [320, 420], [260, 436], [200, 442], [140, 438]], true),
  zone("Z06", "The forge", 378, ["shrine", "boss", "person", "duel"], [[190, 270], [170, 246], [176, 214], [214, 190], [270, 182], [330, 188], [366, 210], [372, 242], [352, 268], [300, 278], [240, 278]], true),
  zone("Z07", "High terrace (lookout)", 398, ["shrine", "lookout", "sees-wall-and-glow"], [[100, 130], [110, 90], [150, 56], [220, 40], [290, 40], [340, 56], [360, 90], [350, 126], [300, 150], [230, 158], [160, 152]]),
];

const main = [[100, 924], [200, 908], [285, 884], [322, 858], [346, 826], [300, 800], [236, 784], [176, 758], [140, 726], [130, 692], [142, 650], [190, 616], [252, 592], [324, 568], [334, 526], [332, 492], [280, 488], [236, 474], [198, 446], [196, 420], [250, 396], [310, 368], [326, 330], [322, 296], [300, 262], [250, 244], [196, 236], [160, 214], [148, 190], [146, 160], [150, 136], [170, 122], [240, 100], [300, 80], [322, 52], [326, 34]];
const routeFight = [[142, 650], [200, 636], [290, 636], [356, 622], [384, 592], [358, 556], [334, 526]];
const routeSpeak = [[142, 650], [168, 600], [220, 574], [290, 566], [326, 548], [334, 526]];
const routeSneak = [[142, 650], [128, 610], [152, 574], [200, 560], [262, 556], [320, 552], [334, 526]];
const shortcut = [[214, 262], [190, 300], [170, 360], [190, 420], [230, 470], [262, 490]];
const road = oldRoad.slice(-4).map((p) => P(p[0], p[1]));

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
const links = mainLinks.map((l) => ({ ...l, width: 6 }));
const chain = mainLinks.map((l) => `${l.from}>${l.to}`).join(" ");
if (chain !== "Z01>Z02 Z02>Z03 Z03>Z04 Z04>Z05 Z05>Z06 Z06>Z07") throw new Error(`main road links: ${chain}`);
const exit = exitFrom(main);

const relief = (path, width, height) => ({ type: "relief", path, width, height });
const wall = (path) => ({ type: "cliff", path });
const hut = (centre, size, label) => ({ type: "building", kind: "ruin", centre, size, yaw: 0, open: ["s"], ...(label ? { label } : {}) });
const enc = (id, zoneId, at, count, role, creature, extra = {}) => ({ type: "marker", id, kind: "encounter", zone: zoneId, at, count, role, creature, aggro_radius: 20, ...extra });
const mk = (id, kind, zoneId, at, extra = {}) => ({ type: "marker", id, kind, zone: zoneId, at, ...extra });

const scene = {
  version: 1,
  name: "ch6-tithe-terraces",
  map: { height: 0, z_origin: 0, units: "metres", origin_in_world_map_v1: [OX, OY], world_map_m_per_px: 2 },
  defaults: { door_width: 5.0, corridor_height: 5.0, max_ramp_grade: 0.4, max_ramp_length: 120.0 },
  zones,
  links,
  exits: [{ ...exit, width: 8, elevation: 400, label: "Ch 7 The Bastion Gate" }],
  features: [
    relief([[50, 900], [60, 640], [60, 300], [70, 100]], 60, 8),
    relief([[420, 860], [430, 560], [420, 300]], 60, 10),
    relief([[200, 868], [200, 690]], 40, 3),
    relief([[200, 490], [330, 480]], 40, -2.5),
    relief([[230, 100], [320, 90]], 70, 5),
    wall([[96, 856], [200, 852], [290, 850]]),
    wall([[176, 664], [260, 664], [340, 664], [408, 648]]),
    wall([[104, 560], [150, 534], [230, 530], [300, 532]]),
    wall([[366, 534], [400, 546]]),
    wall([[280, 454], [340, 450], [400, 454]]),
    wall([[96, 304], [180, 300], [270, 298]]),
    wall([[230, 174], [300, 168], [380, 172]]),
    wall([[130, 52], [200, 36], [270, 32]]),
    { type: "path", role: "road", path: road, width: 3 },
    { type: "path", role: "main", path: main, width: 4 },
    { type: "path", role: "alt", path: routeFight, width: 2.5 },
    { type: "path", role: "alt", path: routeSpeak, width: 2.5 },
    { type: "path", role: "alt", path: routeSneak, width: 2.5 },
    { type: "path", role: "shortcut", path: shortcut, width: 2 },
    hut([268, 590], [18, 10, 3], "Tithe table and stalls"),
    hut([226, 604], [9, 6, 3], "Stall"),
    hut([312, 606], [9, 6, 3], "Stall"),
    hut([300, 560], [9, 6, 3], "Clerk"),
    { type: "building", kind: "ruin", centre: [320, 488], size: [30, 8, 6], yaw: 0, open: ["s", "n"], label: "Gate" },
    hut([130, 396], [14, 10, 4], "Terrace huts"),
    hut([160, 368], [14, 10, 4], "Hut"),
    hut([300, 352], [14, 10, 4], "Hut"),
    hut([258, 340], [12, 8, 3], "Vendors"),
    hut([228, 420], [10, 7, 3], "Hut"),
    { type: "building", kind: "ruin", centre: [270, 232], size: [24, 16, 5], yaw: 0, open: ["s"], label: "Forge" },
    { type: "lookout", id: "L-high-terrace", zone: "Z07", at: [300, 72], sees: "the Bastion wall and glow far north; the arches seen again from above" },
    { type: "boss", id: "B-smith", zone: "Z06", at: [262, 246], label: "The smith (duel: offered, or forced if the apprentice was killed)" },
    { type: "shrine", id: "S1", n: 1, zone: "Z01", at: [118, 920] },
    { type: "shrine", id: "S2", n: 2, zone: "Z02", at: [240, 770] },
    { type: "shrine", id: "S3", n: 3, zone: "Z03", at: [212, 624] },
    { type: "shrine", id: "S4", n: 4, zone: "Z04", at: [296, 492] },
    { type: "shrine", id: "S5", n: 5, zone: "Z05", at: [220, 394] },
    { type: "shrine", id: "S6", n: 6, zone: "Z06", at: [214, 244] },
    { type: "shrine", id: "S7", n: 7, zone: "Z07", at: [196, 112] },
    mk("spawn", "spawn", "Z01", [90, 926]),
  mk("O6", "obelisk", "Z07", [224, 90], { height: 30, note: "chapter obelisk, a far landmark for bearings that stands above the treeline or cavern roof" }),
    enc("E-Z01-crow", "Z01", [236, 930], 1, "weak", "carrion crow"),
    enc("E-Z02-rats", "Z02", [196, 760], 2, "weak", "rot-fed rats (dark)"),
    enc("E-Z02-doves", "Z02", [310, 790], 1, "standard", "dove held in a loop (light)"),
    enc("E-Z03-guards", "Z03", [350, 600], 4, "group", "tithe guards, only on the fight route", { route: "fight" }),
    enc("E-Z05-mastiff", "Z05", [262, 392], 1, "standard", "tithe mastiff, looped patrol", { patrol: [[220, 410], [290, 384], [250, 350], [220, 410]] }),
    enc("E-Z05-pair", "Z05", [170, 340], 2, "standard", "terrace dog pair"),
    enc("E-Z07-doves", "Z07", [240, 80], 2, "standard", "doves held in a loop (light)"),
    mk("tithe-table", "deed", "Z03", [268, 596], { options: ["pay", "fight", "speak", "sneak"], note: "the city keeps a keepsake and the memory tied to it" }),
    mk("npc-clerk", "npc", "Z03", [272, 582], { note: "the tithe clerk" }),
    mk("npc-counter-pilgrim-4", "npc", "Z02", [150, 736], { note: "Counter-Pilgrim, near the front, older and quiet; tells the truth about the road if spoken to" }),
    mk("stilled-ch2-pilgrim", "lore", "Z02", [280, 782], { note: "the still pilgrim from the Ch2 lookout, among the stilled" }),
    mk("queue-living", "lore", "Z02", [220, 770], { count: 3, note: "a few scattered living pilgrims among the stilled; the plague has thinned the living" }),
    mk("npc-named-family", "npc", "Z05", [140, 380], { note: "the Ch2 settlement family, thinner, if the settlement was restored" }),
    mk("hammer", "keepsake", "Z06", [236, 252], { note: "the apprentice's hammer" }),
    mk("deed-smith", "deed", "Z06", [262, 238], { options: ["restore", "kill", "skip", "mercy"] }),
    mk("terrace-water", "lore", "Z05", [300, 380], { note: "terrace water source: still to be written" }),
    mk("bastion-glow", "sky-glow", null, P(800, -420)),
  ],
};
for (const f of scene.features) if (f.at && !f.centre) f.centre = f.at;
for (const f of scene.features) if (f.at && f.zone && zoneAt(f.at) !== order(f.zone)) throw new Error(`${f.id} not in ${f.zone}`);
const pts = [...zones.flatMap((z) => z.outline), ...main, ...road, ...shortcut];
scene.map.height = Math.ceil(Math.max(...pts.map((p) => p[1])) + 60);
scene.map.z_origin = scene.map.height;
writeFileSync(new URL("./ch6-tithe-terraces.scene.json", import.meta.url), JSON.stringify(scene, null, 1));
console.log(links.map((l) => `${l.from}>${l.to} ${Math.round(Math.hypot(l.b[0] - l.a[0], l.b[1] - l.a[1]))}m`).join(", "), "| exit from", exit.from);
console.log("main length", Math.round(main.slice(1).reduce((s, q, i) => s + Math.hypot(q[0] - main[i][0], q[1] - main[i][1]), 0)), "shortcut", Math.round(shortcut.slice(1).reduce((s, q, i) => s + Math.hypot(q[0] - shortcut[i][0], q[1] - shortcut[i][1]), 0)));
