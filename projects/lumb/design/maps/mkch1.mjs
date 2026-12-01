import { writeFileSync } from "node:fs";
const toM = (p) => [Math.round((p[0] - 80) * 2), Math.round((p[1] - 580) * 2)];
const poly = (cx, cy, rx, ry, seed) => {
  let s = seed;
  const r = () => ((s = (s * 16807) % 2147483647) / 2147483647);
  return Array.from({ length: 10 }, (_, i) => {
    const t = (i / 10) * Math.PI * 2;
    const k = 0.88 + r() * 0.24;
    return [Math.round(cx + Math.cos(t) * rx * k), Math.round(cy + Math.sin(t) * ry * k)];
  });
};
const zone = (id, name, c, rx, ry, elevation, tags, major = false) => ({ id, name, major, elevation, ceiling: 0, tags, outline: poly(c[0], c[1], rx, ry, id.charCodeAt(2) * 31 + 7) });
const z = [
  zone("Z01", "Road start", toM([122, 690]), 90, 62, 0, ["shrine", "teach-move"]),
  zone("Z02", "Riverbend", toM([250, 684]), 110, 66, 1, ["shrine", "first-fight"]),
  zone("Z03", "Waystation yard", toM([398, 664]), 130, 78, 3, ["shrine", "combat-space", "dark-overtaken"], true),
  zone("Z04", "Hollow and lantern trail", toM([476, 630]), 110, 70, 6, ["guide-traces", "dead-ring"], true),
  zone("Z05", "Cliff edge (guide boss)", toM([548, 616]), 96, 66, 9, ["boss", "shrine", "restore-or-kill"], true),
  zone("Z06", "Arch knoll (optional)", toM([330, 624]), 80, 52, 5, ["optional", "lookout", "sees-arches"]),
];
const P = (a) => a.map(toM);
const scene = {
  version: 1,
  name: "ch1-low-road",
  map: { height: 360, z_origin: 360, units: "metres", origin_in_world_map_v1: [80, 580], world_map_m_per_px: 2 },
  defaults: { door_width: 5.0, corridor_height: 5.0, max_ramp_grade: 0.4, max_ramp_length: 60.0 },
  zones: z,
  links: [
    { from: "Z01", to: "Z02", a: toM([172, 684]), b: toM([196, 684]), width: 6 },
    { from: "Z02", to: "Z03", a: toM([300, 678]), b: toM([340, 670]), width: 6 },
    { from: "Z03", to: "Z04", a: toM([450, 650]), b: toM([460, 640]), width: 6 },
    { from: "Z04", to: "Z05", a: toM([510, 630]), b: toM([520, 626]), width: 6 },
    { from: "Z02", to: "Z06", a: toM([290, 664]), b: toM([300, 646]), width: 4, kind: "optional" },
    { from: "Z06", to: "Z03", a: toM([360, 640]), b: toM([380, 650]), width: 4, kind: "optional" },
  ],
  exits: [{ from: "Z05", a: toM([590, 596]), b: toM([590, 612]), width: 8, elevation: 9, label: "Ch 2 The Climb" }],
  features: [
    { type: "stream", path: P([[548, 732], [500, 728], [420, 742], [330, 730], [220, 724], [120, 734], [60, 730]]), width: 22, label: "river, flows west from the aquifer spring" },
    { type: "cliff", path: P([[556, 590], [562, 630], [556, 680], [548, 735]]) },
    { type: "path", role: "main", path: P([[122, 690], [190, 672], [250, 684], [320, 676], [398, 664], [470, 642], [527, 626], [592, 606]]), width: 4 },
    { type: "path", role: "alt", path: P([[250, 684], [290, 650], [330, 624], [372, 632], [398, 664]]), width: 2.5 },
    { type: "path", role: "shortcut", path: P([[527, 626], [505, 682], [450, 700], [398, 664]]), width: 2 },
    { type: "building", kind: "house", centre: toM([399, 656]), size: [60, 40, 5], yaw: 0, label: "Waystation" },
    { type: "well", centre: toM([424, 676]), radius: 3, label: "well" },
    { type: "hollow", centre: toM([476, 619]), radius: 44, label: "Hollow, dead ring" },
    { type: "shrine", id: "S1", n: 1, zone: "Z01", at: toM([122, 690]) },
    { type: "shrine", id: "S2", n: 2, zone: "Z02", at: toM([250, 684]) },
    { type: "shrine", id: "S3", n: 3, zone: "Z03", at: toM([398, 664]) },
    { type: "shrine", id: "S4", n: 4, zone: "Z06", at: toM([372, 632]) },
    { type: "shrine", id: "S5", n: 5, zone: "Z05", at: toM([527, 626]) },
    { type: "lookout", id: "L-arches", zone: "Z06", at: toM([330, 624]), sees: "Ch 3 arches, 520 m north-north-west" },
    { type: "boss", id: "B-guide", zone: "Z05", at: toM([566, 610]), label: "Guide (boss, restore or kill)" },
  ],
};
writeFileSync(new URL("./ch1-low-road.scene.json", import.meta.url), JSON.stringify(scene, null, 1));
