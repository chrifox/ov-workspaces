import { writeFileSync } from "node:fs";

const EXIT_RUN = 24;
const round = (v) => Math.round(v * 100) / 100;
const mk = (id, kind, zone, at, extra = {}) => ({ type: "marker", id, kind, zone, at, ...extra });
const enc = (id, zone, at, extra) => mk(id, "encounter", zone, at, { aggro_radius: 14, ...extra });
const zone = (id, name, elevation, ceiling, tags, outline, major = false) => ({ id, name, major, elevation, ceiling, tags, outline });

const snap = (p, outline) => {
  let best = null;
  outline.forEach((q, i) => {
    const r = outline[(i + 1) % outline.length];
    const dx = r[0] - q[0];
    const dy = r[1] - q[1];
    const u = Math.max(0, Math.min(1, ((p[0] - q[0]) * dx + (p[1] - q[1]) * dy) / (dx * dx + dy * dy)));
    const c = [q[0] + dx * u, q[1] + dy * u];
    if (!best || Math.hypot(c[0] - p[0], c[1] - p[1]) < Math.hypot(best[0] - p[0], best[1] - p[1])) best = c;
  });
  return best.map(round);
};
const centre = (z) => [round(z.outline.reduce((s, p) => s + p[0], 0) / z.outline.length), round(z.outline.reduce((s, p) => s + p[1], 0) / z.outline.length)];
const SCALE_KEEP = new Set(["size", "dir", "yaw", "width"]);
const scaleAll = (value, k, key) => {
  if (Array.isArray(value)) {
    if (SCALE_KEEP.has(key)) return value;
    if (value.length === 2 && value.every((v) => typeof v === "number")) return value.map((v) => Math.round(v * k * 10) / 10);
    return value.map((v) => scaleAll(v, k, key));
  }
  if (value && typeof value === "object") return Object.fromEntries(Object.entries(value).map(([name, v]) => [name, scaleAll(v, k, name)]));
  return value;
};
const flatten = (z, p, toward, half) => {
  const at = z.outline.findIndex((q) => Math.hypot(q[0] - p[0], q[1] - p[1]) < 0.1);
  if (at < 0) return;
  const length = Math.hypot(toward[0] - p[0], toward[1] - p[1]);
  const side = [(-(toward[1] - p[1]) / length) * half, ((toward[0] - p[0]) / length) * half];
  const ends = [[round(p[0] + side[0]), round(p[1] + side[1])], [round(p[0] - side[0]), round(p[1] - side[1])]];
  const before = z.outline[(at + z.outline.length - 1) % z.outline.length];
  if (Math.hypot(ends[1][0] - before[0], ends[1][1] - before[1]) < Math.hypot(ends[0][0] - before[0], ends[0][1] - before[1])) ends.reverse();
  z.outline.splice(at, 1, ...ends);
};
const build = (name, height, zones, linkSpecs, exitSpec, features, route, scale = 1) => {
  const byId = Object.fromEntries(zones.map((z) => [z.id, z]));
  const centres = Object.fromEntries(zones.map((z) => [z.id, centre(z)]));
  const half = 3 / scale;
  for (const [from, to, a, b] of linkSpecs) {
    flatten(byId[from], a, b, half);
    flatten(byId[to], b, a, half);
  }
  flatten(byId[exitSpec.from], exitSpec.at, [exitSpec.at[0] + exitSpec.dir[0], exitSpec.at[1] + exitSpec.dir[1]], half);
  const links = linkSpecs.map(([from, to, a, b, extra = {}]) => ({ from, to, a: snap(a, byId[from].outline), b: snap(b, byId[to].outline), width: 4, ...extra }));
  const a = snap(exitSpec.at, byId[exitSpec.from].outline);
  const exit = { from: exitSpec.from, a, b: [round(a[0] + exitSpec.dir[0] * EXIT_RUN), round(a[1] + exitSpec.dir[1] * EXIT_RUN)], width: 4, elevation: byId[exitSpec.from].elevation, label: exitSpec.label };
  let scene = { version: 1, name, map: { height, z_origin: height, units: "metres" }, defaults: { door_width: 4, corridor_height: 3.5, max_ramp_grade: 0.4, max_ramp_length: 40 }, zones, links, exits: [exit], features: [{ type: "path", role: "main", path: route.map((id) => centres[id]), width: 3 }, ...features] };
  for (const f of scene.features) if (f.at && !f.centre) f.centre = f.at;
  if (scale !== 1) {
    scene = scaleAll(scene, scale);
    scene.map.height = Math.floor(height * scale) + 8;
    scene.map.z_origin = scene.map.height;
  }
  writeFileSync(new URL(`./${name}.scene.json`, import.meta.url), JSON.stringify(scene, null, 1));
};

build("ch1-cellar", 130,
  [
    zone("C01", "Shaft landing", 0, 5, ["entry", "ladder"], [[12, 94], [18, 88], [26, 90], [30, 98], [26, 106], [18, 108], [12, 102]]),
    zone("C02", "Sick ward", 0, 3.8, ["shrine-none", "lore", "nailed-doors"], [[40, 88], [56, 84], [70, 84], [84, 88], [88, 98], [84, 110], [70, 114], [54, 114], [42, 110], [38, 98]]),
    zone("C03", "Orderly's room", 0, 4.5, ["boss", "kneel", "dark"], [[104, 88], [116, 82], [130, 84], [140, 94], [140, 106], [130, 116], [116, 118], [104, 110], [100, 98]], true),
    zone("C04", "Cold store", 0, 3.2, ["rest", "exit"], [[104, 40], [116, 34], [130, 38], [136, 48], [130, 58], [116, 62], [104, 56], [100, 48]]),
    zone("C05", "Cell row", 0, 3, ["optional", "lore", "illusory-wall"], [[44, 56], [60, 52], [76, 56], [82, 66], [74, 72], [58, 72], [46, 68]]),
  ],
  [
    ["C01", "C02", [30, 98], [38, 98]],
    ["C02", "C03", [88, 98], [100, 98]],
    ["C03", "C04", [116, 82], [116, 62], { kind: "crawl" }],
    ["C02", "C05", [58, 84], [58, 72], { kind: "squeeze", width: 2.5 }],
  ],
  { from: "C04", at: [100, 48], dir: [-1, 0], label: "To Z03 hollow-way" },
  [
    { type: "climb", from: [18, 90], to: [18, 100] },
    mk("ladder-top", "ladder", "C01", [18, 90], { note: "from the collapsed yard floor or the well shaft" }),
    mk("nailed-door-1", "glimpse", "C02", [44, 92], { prop: "nailed-door", note: "nails dated, driven from outside" }),
    mk("nailed-door-2", "glimpse", "C02", [66, 86], { prop: "nailed-door" }),
    mk("rota-board", "glimpse", "C02", [82, 104], { prop: "rota-board", note: "names scratched out year by year" }),
    mk("ward-find", "cache", "C02", [50, 110], { note: "per-player cache" }),
    mk("ledger", "lore", "C03", [128, 108], { prop: "orderlys-ledger", note: "last entries stop mid-routine; one page cut out" }),
    enc("E-C03-orderly", "C03", [118, 100], { count: 1, species: "ghoul", role: "mini-boss", kneel: 1, aggro_radius: 12, note: "the orderly: a corrupted person, kneeling Draw target; dark room, torch can be snuffed" }),
    mk("torch-orderly", "torch", "C03", [124, 94], { shootable: 1, lit: 1 }),
    mk("cell-lore", "lore", "C05", [60, 64], { prop: "two-hand-tally", note: "tally by one hand that stops, a second hand that continues" }),
    mk("illusory-wall-1", "illusory-wall", "C05", [60, 53], { opens: "shortcut or lore room only; hinted by a cracked wall" }),
    { type: "shrine", id: "SC1", n: 1, zone: "C04", at: [116, 48] },
    mk("keepsake-cellar", "keepsake", "C04", [128, 46], {}),
    mk("cellar-cover", "glimpse", "C03", [110, 94], { prop: "crate-cover" }),
  ], ["C01", "C02", "C03", "C04"]);

build("ch1-mine", 170,
  [
    zone("M01", "Adit mouth", 0, 4, ["entry"], [[10, 130], [22, 122], [36, 124], [44, 134], [40, 146], [26, 150], [14, 144]]),
    zone("M02", "Ore gallery", 0, 4, ["carts"], [[60, 126], [80, 118], [110, 118], [140, 122], [160, 130], [156, 144], [130, 150], [100, 152], [74, 150], [62, 142]]),
    zone("M03", "Burial adit", 0, 3.5, ["optional", "lore", "burial-pits"], [[100, 80], [116, 72], [136, 74], [146, 86], [140, 100], [122, 106], [104, 100]]),
    zone("M04", "Web gallery", 0, 5, ["webs", "spiders"], [[176, 116], [190, 106], [210, 108], [222, 120], [220, 136], [204, 144], [186, 140]]),
    zone("M05", "Deep end", 0, 9, ["ledge", "ceiling-drop", "climb"], [[236, 84], [250, 76], [270, 80], [280, 92], [276, 108], [258, 116], [242, 110]], true),
    zone("M06", "Lift chamber", 2, 5, ["rest", "gate", "exit"], [[250, 40], [262, 32], [280, 34], [290, 46], [284, 60], [266, 66], [252, 58]]),
  ],
  [
    ["M01", "M02", [44, 134], [60, 134]],
    ["M02", "M03", [116, 118], [116, 106], { kind: "optional", width: 3 }],
    ["M02", "M04", [160, 134], [176, 128]],
    ["M04", "M05", [222, 120], [236, 100]],
    ["M05", "M06", [262, 80], [262, 66], { kind: "crawl" }],
  ],
  { from: "M06", at: [252, 50], dir: [-1, 0], label: "To Z04 rim path" },
  [
    { type: "climb", from: [244, 112], to: [250, 98] },
    mk("ledge-m05", "ledge", "M05", [250, 100], { note: "one ledge climb to the lift chamber crawl" }),
    mk("ore-carts", "glimpse", "M02", [96, 134], { prop: "ore-carts" }),
    mk("shipment-tally", "lore", "M02", [138, 124], { prop: "shipment-tally-to-the-city", note: "who profited" }),
    enc("E-M03-ghouls", "M03", [124, 94], { count: 2, species: "ghoul", role: "standard", note: "among the burial pits, where the bodies are" }),
    mk("burial-pits", "lore", "M03", [124, 90], { prop: "adit-burial-pits", note: "the adits later became pits" }),
    enc("E-M04-spiders", "M04", [204, 124], { count: 2, species: "spider", role: "standard", note: "webbed doorway into the gallery" }),
    mk("web-door", "glimpse", "M04", [178, 124], { prop: "webbed-doorway" }),
    enc("E-M05-steward", "M05", [258, 96], { count: 1, species: "ghoul", role: "mini-boss", kneel: 1, aggro_radius: 12, note: "the mine steward, a corrupted person who kept the shipment tally; kneeling Draw target; the ore tally book hangs at his belt" }),
    mk("mine-weapon", "chest", "M05", [270, 104], { note: "one unique weapon variant, larger essence cache" }),
    mk("lift-bar", "gate", "M06", [254, 48], { note: "lift the bar from inside; opens the gate onto the Z04 rim path" }),
    { type: "shrine", id: "SM1", n: 1, zone: "M06", at: [272, 50] },
  ], ["M01", "M02", "M04", "M05", "M06"], 0.4);
console.log("ok");
