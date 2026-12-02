import { readFileSync, writeFileSync } from "node:fs";
import { smooth, svgDoc, titleBlock, legend, scaleBar, markerGroups, makeLayout, PLAN_RIGHT } from "./common.mjs";

const OX = 30;
const OY = 70;
const W = 1400;
const H = 520;
const scene = JSON.parse(readFileSync(new URL("./ch1-low-road.scene.json", import.meta.url), "utf8"));
const px = (p) => [p[0] + OX, p[1] + OY];
const feats = (t) => scene.features.filter((f) => f.type === t);
const outline = (z) => smooth(z.outline.map(px), true);
const route = (f) => f.path.map(px);

const main = feats("path").find((f) => f.role === "main");
const alt = feats("path").find((f) => f.role === "alt");
const shortcut = feats("path").find((f) => f.role === "shortcut");
const river = feats("stream")[0];
const cliffs = feats("cliff");
const exit = scene.exits[0];
const shrinePts = feats("shrine").sort((a, b) => a.n - b.n).map((f) => px(f.at));
const look = feats("lookout").map((f) => px(f.at));
const boss = feats("boss").map((f) => px(f.at));
const bld = feats("building")[0];
const well = feats("well")[0];
const hollow = feats("hollow")[0];

const layout = makeLayout([14, 24, PLAN_RIGHT - 6, 440]);
shrinePts.forEach((p) => layout.circle(p, 9));
look.forEach((p) => layout.circle(p, 10));
boss.forEach((p) => layout.circle(p, 11));
const [bx, by] = px(bld.centre);
layout.add([bx - bld.size[0] / 2 - 2, by - bld.size[1] / 2 - 2, bx + bld.size[0] / 2 + 2, by + bld.size[1] / 2 + 2]);
layout.circle(px(well.centre), 8);
layout.circle(px(hollow.centre), hollow.radius + 4);
layout.add([20, 420, 380, 480]);
[main, alt, shortcut].forEach((f) => layout.line(route(f), "route"));
const sightD = "M505,106 C460,80 380,56 300,44";
layout.line(layout.bezier(sightD), "p1", 4, 6);

const pills = scene.zones.map((z) => {
  const cx = z.outline.reduce((s, p) => s + p[0], 0) / z.outline.length + OX;
  const cy = z.outline.reduce((s, p) => s + p[1], 0) / z.outline.length + OY;
  return layout.chapterPill(cx, cy - 34, `${z.id}  ${z.name}`);
});
const labels = [
  ...[[bld.label, bx - 30, by - 28], [well.label, px(well.centre)[0] + 10, px(well.centre)[1] + 14], [hollow.label, px(hollow.centre)[0] - 40, px(hollow.centre)[1] + hollow.radius + 20], ["Arch knoll", look[0][0] - 70, look[0][1] + 4], ["Guide (boss)", boss[0][0] - 30, boss[0][1] + 24], [river.label, 60, 70 + 345], ["Cliff, sheer", px(cliffs[1].path[1])[0] + 10, px(cliffs[1].path[1])[1] + 30], ["to Ch 2 The Climb", px(exit.b)[0] + 8, px(exit.b)[1] - 6]].map(([t, x, y]) => layout.label(t, x, y)),
].join("\n");
const sightText = layout.sightLabel({ id: "p1", d: sightD, label: "forward: the arches (Ch 3)", off: 0 });

const gridLines = () => {
  let g = "";
  for (let x = 100; x < 1060; x += 100) g += `<path d="M${x + OX - 30},40 V440"/>`;
  for (let y = 100; y < 440; y += 100) g += `<path d="M0,${y} H1060"/>`;
  return g;
};

const body = `
<g filter="url(#rough)">
${scene.zones.map((z) => `<path d="${outline(z)}" fill="${z.tags.includes("optional") ? "#3c4a35" : "#34432f"}" fill-opacity=".92" transform=""/>`).join("\n")}
</g>
<g filter="url(#wob)"><path fill="url(#trees)" d="${smooth([[-10, 110], [300, 90], [420, -5], [700, 40], [900, -12], [1030, 10], [1030, 250], [800, 250], [640, 270], [400, 240], [200, 250], [-10, 290]].map((p) => [p[0] + OX, p[1] + OY]), true)}"/></g>
<g class="grid">${gridLines()}</g>
${cliffs.map((c) => `<path class="cliffh" d="${smooth(route(c))}"/><path class="cliffl" d="${smooth(route(c))}"/>`).join("")}
<path class="bank" d="${smooth(route(river))}"/><path class="river" d="${smooth(route(river))}" style="stroke-width:${river.width}"/>
<g>${scene.zones.map((z) => `<path class="terr" stroke="#f1e8d0" d="${outline(z)}"/>`).join("\n")}</g>
<g fill="#cbbf9e" fill-opacity=".85">${Array.from({ length: 12 }, (_, i) => { const a = (i / 12) * Math.PI * 2; const [hx, hy] = px(hollow.centre); return `<circle cx="${(hx + Math.cos(a) * 30).toFixed(0)}" cy="${(hy + Math.sin(a) * 30).toFixed(0)}" r="3.5"/>`; }).join("")}</g>
<circle cx="${px(hollow.centre)[0]}" cy="${px(hollow.centre)[1]}" r="${hollow.radius}" fill="none" stroke="#d32f2f" stroke-width="1.5" stroke-dasharray="3 3"/>
<rect class="bld" x="${bx - bld.size[0] / 2}" y="${by - bld.size[1] / 2}" width="${bld.size[0]}" height="${bld.size[1]}"/><circle cx="${px(well.centre)[0]}" cy="${px(well.centre)[1]}" r="4" fill="#2f6aa0" stroke="#111"/>
<path class="wear" d="${smooth(route(main))}"/>
<path class="main" d="${smooth(route(main))}"/>
<path class="alt" d="${smooth(route(alt))}"/>
<path class="short" d="${smooth(route(shortcut))}"/>
<path id="p1" class="sight" d="${sightD}"/>${sightText}
${markerGroups({ lookouts: look, bosses: boss, landmarks: [] })}
${labels}
${markerGroups({ shrines: [shrinePts] })}
<g id="titles">${pills.join("\n")}</g>
${scaleBar({ y: 460, metresPerBar: 100, pxPerBar: 100, note: "1 px = 1 m" })}
${titleBlock("Chapter 1: The Low Road", ["Zones Z01 to Z06 from ch1-low-road.scene.json at 1 px = 1 m.", "Drawn terrain-first: valley floor, river trough, knoll and basin.", "The overview still shows the earlier layout."])}
${legend()}`;

writeFileSync(new URL("./world_map_v1_ch1.svg", import.meta.url), svgDoc({ title: "Lumb world_map_v1: Chapter 1 The Low Road", w: W, h: H, css: "", body }));
console.log(layout.warnings.join("\n") || "no placement warnings");
