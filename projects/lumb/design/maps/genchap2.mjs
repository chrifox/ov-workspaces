import { readFileSync, writeFileSync } from "node:fs";
import { smooth, svgDoc, titleBlock, legend, scaleBar, markerGroups, makeLayout, PLAN_RIGHT, COLUMN_X } from "./common.mjs";

const CHAPTERS = {
  "ch2-climb": ["Chapter 2: The Climb", "Z01 to Z06; the settlement is an optional branch. 1 px = 1 m."],
  "ch3-arches": ["Chapter 3: The Arches", "Safe-ground loop round the gorge; the barred bridge is off the route."],
  "ch4-aquifer": ["Chapter 4: The Aquifer", "Three galleries that rejoin at the ferryman's crossing."],
  "ch5-escape": ["Chapter 5: The Escape", "Two fault stairs that rejoin; the chase climbs about 320 m."],
  "ch6-tithe-terraces": ["Chapter 6: The Tithe and the Terraces", "Queue (Z01 to Z04), then the terraces (Z05 to Z07)."],
  "ch7-bastion-gate": ["Chapter 7: The Bastion Gate", "The gate district only; the city lies beyond the arch, off this map."],
};

const slug = process.argv[2];
const [title, note] = CHAPTERS[slug];
const scene = JSON.parse(readFileSync(new URL(`./${slug}.scene.json`, import.meta.url), "utf8"));
const feats = (t) => scene.features.filter((f) => f.type === t);
const all = scene.zones.flatMap((z) => z.outline).concat(scene.features.filter((f) => f.path).flatMap((f) => f.path));
const minX = Math.min(...all.map((p) => p[0]));
const minY = Math.min(...all.map((p) => p[1]));
const maxX = Math.max(...all.map((p) => p[0]));
const maxY = Math.max(...all.map((p) => p[1]));
const OX = 70 - minX;
const OY = 90 - minY;
const px = (p) => [p[0] + OX, p[1] + OY];
const W = 1400;
const H = Math.max(660 + scene.zones.length * 18 + 40, Math.round(maxY + OY + 150));
const isCave = scene.zones.some((z) => z.ceiling > 0);
const outline = (z) => smooth(z.outline.map(px), true);
const route = (f) => f.path.map(px);
const zoneById = Object.fromEntries(scene.zones.map((z) => [z.id, z]));
const fillOf = (z) => (z.ceiling > 0 ? "#1d2b3a" : z.tags.includes("optional") ? "#3c4a35" : z.tags.includes("light") ? "#4e476b" : "#34432f");

const layout = makeLayout([14, 24, PLAN_RIGHT - 6, H - 20]);
const shrines = feats("shrine").sort((a, b) => a.n - b.n);
const lookouts = feats("lookout").map((f) => px(f.at));
const bosses = feats("boss").map((f) => px(f.at));
const markers = feats("marker");
const people = markers.filter((m) => m.kind === "npc").map((m) => px(m.at));
shrines.forEach((f) => layout.circle(px(f.at), 9));
[...lookouts, ...bosses].forEach((p) => layout.circle(p, 11));
people.forEach((p) => layout.circle(p, 9));
const encs = markers.filter((m) => m.kind === "encounter" && m.count > 0);
encs.forEach((m) => layout.circle(px(m.at), 8));
feats("path").forEach((f) => layout.line(route(f), "route"));
feats("building").forEach((b) => { const [x, y] = px(b.centre); layout.add([x - b.size[0] / 2 - 2, y - b.size[1] / 2 - 2, x + b.size[0] / 2 + 2, y + b.size[1] / 2 + 2]); });
layout.add([20, H - 120, 380, H - 60]);
layout.add([COLUMN_X, 0, 1400, 10]);

const pills = scene.zones.map((z) => {
  const cx = z.outline.reduce((s, p) => s + p[0], 0) / z.outline.length + OX;
  const cy = z.outline.reduce((s, p) => s + p[1], 0) / z.outline.length + OY;
  return layout.chapterPill(cx, cy - 30, `${z.id}  ${z.name}`);
});
const labels = feats("building").map((b) => { const [x, y] = px(b.centre); return layout.label(b.label, x - 20, y - b.size[1] / 2 - 6); }).join("\n");
const exit = scene.exits[0];
const exitLabel = layout.label(`to ${exit.label}`, px(exit.b)[0] + 6, px(exit.b)[1] - 6);
const bossLabels = feats("boss").map((b) => layout.label(b.label, px(b.at)[0] + 12, px(b.at)[1] + 4)).join("\n");

const gridLines = () => {
  let g = "";
  for (let x = Math.ceil(minX / 100) * 100; x < maxX + 60; x += 100) g += `<path d="M${x + OX},30 V${H - 90}"/>`;
  for (let y = Math.ceil(minY / 100) * 100; y < maxY + 60; y += 100) g += `<path d="M0,${y + OY} H${PLAN_RIGHT}"/>`;
  return g;
};
const pathClass = (f) => (f.role === "main" ? (isCave ? "mainu" : "main") : f.role === "shortcut" ? "short" : f.role === "road" ? "road" : isCave ? "mainu" : "alt");
const encMark = (m) => { const [x, y] = px(m.at); const big = m.count >= 3 ? 9 : 7; return `<circle cx="${x}" cy="${y}" r="${big}" fill="#8b1a1a" fill-opacity=".8" stroke="#ffb4a8" stroke-width="1.4"/><text class="sn" style="fill:#fff" x="${x}" y="${y + 3}">${m.count}</text>`; };
const small = (m) => {
  const [x, y] = px(m.at);
  if (m.kind === "deed") return `<path d="M${x},${y - 8} L${x + 8},${y} L${x},${y + 8} L${x - 8},${y} Z" fill="#c78bd8" stroke="#111" stroke-width="1.4"/>`;
  if (m.kind === "fair-play-seed") return `<path d="M${x},${y - 8} L${x + 2.5},${y - 2.5} L${x + 8},${y - 2.5} L${x + 3.5},${y + 1.5} L${x + 5},${y + 8} L${x},${y + 4} L${x - 5},${y + 8} L${x - 3.5},${y + 1.5} L${x - 8},${y - 2.5} L${x - 2.5},${y - 2.5} Z" fill="#f6e08a" stroke="#111" stroke-width="1"/>`;
  if (["lore", "keepsake", "seep", "flood-line", "landmark", "oh-view", "state-area", "fall", "arena"].includes(m.kind)) return m.kind === "arena" || m.kind === "state-area" ? `<circle cx="${x}" cy="${y}" r="${m.radius ?? 20}" fill="none" stroke="#d32f2f" stroke-width="1.3" stroke-dasharray="3 3"/>` : `<rect x="${x - 5}" y="${y - 5}" width="10" height="10" fill="#9ec9c0" stroke="#111" stroke-width="1.2"/>`;
  return "";
};

const body = `
<g filter="url(#rough)">
${scene.zones.map((z) => `<path d="${outline(z)}" fill="${fillOf(z)}" fill-opacity=".92"/>`).join("\n")}
</g>
${isCave ? "" : `<g filter="url(#wob)">${scene.zones.map((z) => `<path fill="url(#trees)" opacity=".5" d="${outline(z)}"/>`).join("")}</g>`}
<g class="grid">${gridLines()}</g>
${feats("cliff").map((c) => `<path class="cliffh" d="${smooth(route(c))}"/><path class="cliffl" d="${smooth(route(c))}"/>`).join("")}
${feats("stream").map((s) => `<path class="bank" d="${smooth(route(s))}"/><path class="river" d="${smooth(route(s))}" style="stroke-width:${s.width}"/>`).join("")}
${feats("water").map((w) => `<ellipse cx="${px(w.centre)[0]}" cy="${px(w.centre)[1]}" rx="${w.radii[0]}" ry="${w.radii[1]}" fill="#0c1d2e" stroke="#4a8fd0" stroke-width="2"/>`).join("")}
${feats("shaft").map((s) => `<circle cx="${px(s.centre)[0]}" cy="${px(s.centre)[1]}" r="${s.radius * 3}" fill="url(#shaft)"/>`).join("")}
<g>${scene.zones.map((z) => `<path class="${isCave ? "under" : "terr"}" stroke="#f1e8d0" d="${outline(z)}"/>`).join("\n")}</g>
${feats("building").map((b) => `<rect class="bld" x="${px(b.centre)[0] - b.size[0] / 2}" y="${px(b.centre)[1] - b.size[1] / 2}" width="${b.size[0]}" height="${b.size[1]}"/>`).join("")}
${feats("path").filter((f) => f.role === "main").map((f) => `<path class="wear" d="${smooth(route(f))}"/>`).join("")}
${feats("path").map((f) => `<path class="${pathClass(f)}" d="${smooth(route(f))}"/>`).join("\n")}
${feats("blocked").map((b) => { const [a, c] = [px(b.from), px(b.to)]; const m = [(a[0] + c[0]) / 2, (a[1] + c[1]) / 2]; return `<path d="M${a[0]},${a[1]} L${c[0]},${c[1]}" stroke="#d32f2f" stroke-width="4" stroke-dasharray="6 4"/><path d="M${m[0] - 8},${m[1] - 8} L${m[0] + 8},${m[1] + 8} M${m[0] + 8},${m[1] - 8} L${m[0] - 8},${m[1] + 8}" stroke="#d32f2f" stroke-width="4"/>`; }).join("")}
${feats("climb").map((c) => `<path d="M${px(c.from)[0]},${px(c.from)[1]} L${px(c.to)[0]},${px(c.to)[1]}" stroke="#4fc3f7" stroke-width="3" stroke-dasharray="2 5" stroke-linecap="round"/>`).join("")}
${markers.map(small).join("")}
${markers.filter((m) => m.kind === "spawn").map((m) => `<path d="M${px(m.at)[0] - 7},${px(m.at)[1] + 6} L${px(m.at)[0]},${px(m.at)[1] - 8} L${px(m.at)[0] + 7},${px(m.at)[1] + 6} Z" fill="#fff" stroke="#111" stroke-width="1.4"/>`).join("")}
${encs.map(encMark).join("")}
${markerGroups({ lookouts, bosses, people, landmarks: [] })}
${labels}
${bossLabels}
${exitLabel}
${markerGroups({ shrines: [shrines.map((f) => px(f.at))] })}
<g id="titles">${pills.join("\n")}</g>
${scaleBar({ y: H - 80, metresPerBar: 100, pxPerBar: 100, note: "1 px = 1 m" })}
${titleBlock(title, [note, `From ${slug}.scene.json (validated with unity-tools scene validate).`, "Zone elevation is metres above the Ch1 road.", "Shrine, boss and encounter positions are authoritative here;", "the overview map is schematic."])}
${legend()}
<g transform="translate(${COLUMN_X},460)">
<circle cx="10" cy="0" r="8" fill="#8b1a1a" fill-opacity=".8" stroke="#ffb4a8" stroke-width="1.4"/><text class="lg" x="30" y="5">Encounter (number = enemies, fixed spawn)</text>
<path d="M10,22 L18,30 L10,38 L2,30 Z" fill="#c78bd8" stroke="#111" stroke-width="1.4"/><text class="lg" x="30" y="35">Deed or choice point</text>
<path d="M10,52 L12.5,57.5 L18,57.5 L13.5,61.5 L15,68 L10,64 L5,68 L6.5,61.5 L2,57.5 L7.5,57.5 Z" fill="#f6e08a" stroke="#111"/><text class="lg" x="30" y="65">Fair-play seed</text>
<rect x="5" y="80" width="10" height="10" fill="#9ec9c0" stroke="#111"/><text class="lg" x="30" y="89">Lore, keepsake or landmark</text>
<path d="M2,112 L10,98 L18,112 Z" fill="#fff" stroke="#111"/><text class="lg" x="30" y="109">Player spawn</text>
<path d="M0,128 L20,128" stroke="#4fc3f7" stroke-width="3" stroke-dasharray="2 5"/><text class="lg" x="30" y="133">Climb, stairs or ladder</text>
<path d="M0,150 L20,150" stroke="#9a9a9a" stroke-width="3" stroke-dasharray="3 6"/><text class="lg" x="30" y="155">Old road (closed to the player)</text>
<text class="lg" font-weight="bold" y="200">Zone elevation (m above the Ch1 road)</text>
${scene.zones.map((z, i) => `<text class="sm" y="${222 + i * 18}">${z.id}  ${z.name}: +${z.elevation} m${z.ceiling > 0 ? `, ceiling ${z.ceiling} m` : ""}</text>`).join(String.fromCharCode(10))}
</g>`;

const css = ".road{fill:none;stroke:#9a9a9a;stroke-width:3;stroke-dasharray:3 6;stroke-linecap:round}";
writeFileSync(new URL(`./world_map_v2_${slug.split("-")[0]}.svg`, import.meta.url), svgDoc({ title: `Lumb world_map_v2: ${title}`, w: W, h: H, css, body }).replaceAll("world_map_v1", "world_map_v2"));
console.log(slug, `${W}x${H}`, layout.warnings.join("; ") || "no placement warnings");
