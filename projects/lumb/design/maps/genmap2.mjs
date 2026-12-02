import { writeFileSync } from "node:fs";
import { smooth, blob, length, svgDoc, titleBlock, legend, scaleBar, markerGroups, makeLayout, PLAN_RIGHT } from "./common.mjs";
import { chapters, r1, r6, r7, oldRoad, u4, u5, u5b, branches, shortcuts, shrines, lookouts, bosses, landmarks, sights } from "./world2.mjs";

const M_PER_PX = 2;
const W = 1400;
const SHIFT = 700;
const H = 1110 + SHIFT;
const people = [[750, 540]];

const lenOf = (pts, a, b) => length(pts.slice(a, b + 1)) * M_PER_PX;
const chapterLengths = [lenOf(r1, 0, 15), lenOf(r1, 15, 25), lenOf(r1, 25, 36), length(u4[1]) * M_PER_PX, length(u5) * M_PER_PX, length(r6) * M_PER_PX * 1.04, length(r7) * M_PER_PX * 1.04];
const km = (m) => (m >= 1000 ? (m / 1000).toFixed(1) + " km" : Math.round(m / 10) * 10 + " m");

const layout = makeLayout([14, -720, PLAN_RIGHT - 6, 770]);
shrines.flat().forEach((p) => layout.circle(p, 9));
lookouts.forEach((p) => layout.circle(p, 10));
bosses.forEach((p) => layout.circle(p, 11));
people.forEach((p) => layout.circle(p, 10));
landmarks.forEach((p) => layout.circle(p, 7));
[[384, 646, 414, 666], [736, 534, 776, 565], [573, -528, 589, -492], [506, -622, 600, -596], [146, 300, 238, 354], [716, 52, 756, 82], [420, 670, 430, 682]].forEach((b) => layout.add(b));
layout.circle([275, 415], 14);
layout.circle([476, 619], 24);
layout.circle([548, 732], 11);
[[28, 764, 380, 812]].forEach((b) => layout.add(b));
[r1, r6, r7, oldRoad, ...u4, u5, u5b, ...branches.map((b) => b.d), ...shortcuts].forEach((p) => layout.line(p, "route"));
layout.line([[580, -510], [560, -560], [540, -600]], "route");
sights.forEach((s) => layout.line(layout.bezier(s.d), s.id, 4, 6));

const pills = chapters.map((c) => layout.chapterPill(c.pill[0], c.pill[1], `Ch ${c.id}  ${c.name}`));

const labelDefs = [
  ["Waystation", 356, 698], ["well", 436, 692], ["Hollow, dead ring", 436, 588], ["Guide (boss)", 522, 600], ["Arch knoll", 262, 610],
  ["Adapted settlement", 772, 522], ["Apprentice", 424, 362], ["Fall hole", 284, 440], ["Arches", 244, 330], ["Light valley", 420, 346],
  ["Light shafts and pools", 330, 548], ["Collapse, rising water", 716, 446], ["Smith hub", 700, 100], ["Tithe table", 830, 222], ["Old road: closed to the player, used by living pilgrims", 640, 770],
  ["Ridge: hides the Bastion", 330, 232], ["Bastion wall (far north)", 470, -615], ["Gate", 610, -520], ["Keeper of the Gate", 640, -470], ["River flows west", 44, 716], ["Spring: aquifer outflow", 500, 758],
];
const labels = labelDefs.map(([t, x, y]) => layout.label(t, x, y)).join("\n");
const sightTexts = sights.map((s) => layout.sightLabel(s)).join("\n");

const cliff = (pts) => `<path class="cliffh" d="${smooth(pts)}"/><path class="cliffl" d="${smooth(pts)}"/>`;
const surface = chapters.filter((c) => !c.under);
const under = chapters.filter((c) => c.under);
const outline = (c) => blob(c.c[0], c.c[1], c.rx, c.ry, c.rot, c.id * 97 + 5);

const gridLines = () => {
  let g = "";
  for (let x = 100; x < PLAN_RIGHT; x += 100) g += `<path d="M${x},-720 V780"/>`;
  for (let y = -700; y < 780; y += 100) g += `<path d="M0,${y} H${PLAN_RIGHT}"/>`;
  return g;
};
const contourSet = () => {
  let g = "";
  for (let k = 0; k < 20; k++) {
    const pts = [];
    for (let x = 0; x <= PLAN_RIGHT; x += 110) pts.push([x, 800 - k * 78 - x * 0.22 + 22 * Math.sin(x / 95 + k * 1.3)]);
    g += `<path d="${smooth(pts)}"/>`;
  }
  return g;
};

const ELEV_Y0 = 1000;
const ey = (e) => ELEV_Y0 - e * 0.3;
const SX = (i) => 70 + i * 187.14;
const elevPts = [[SX(0), 0], [SX(1), 5], [SX(2), 180], [SX(3) - 6, 180], [SX(3) + 3, 120], [SX(4), 0], [SX(5), 320], [SX(6), 400], [SX(7), 420]];
const elevPath = elevPts.map((p, i) => `${i ? "L" : "M"}${p[0].toFixed(0)},${ey(p[1])}`).join(" ");

const body = `
<g transform="translate(0,${SHIFT})">
<g filter="url(#rough)">
${surface.map((c) => `<path d="${outline(c)}" fill="${c.fill}" fill-opacity=".92"/>`).join("\n")}
</g>
<g filter="url(#wob)">
<path fill="url(#trees)" d="${blob(310, 685, 265, 70, 0, 41)}"/>
<path fill="url(#trees)" opacity=".8" d="${blob(420, 520, 280, 34, -2, 43)}"/>
<path fill="url(#trees)" d="${blob(640, 690, 80, 50, 10, 44)}"/>
<path fill="url(#trees)" opacity=".7" d="${blob(560, 330, 60, 22, 0, 47)}"/>
<path fill="url(#ter)" opacity=".8" d="${blob(850, 80, 105, 225, 0, 51)}"/>
</g>
<g class="grid">${gridLines()}</g>
<g class="cont">${contourSet()}</g>

<g id="land">
${cliff([[593, 590], [599, 630], [593, 680], [585, 735]])}
${cliff([[790, 520], [792, 600], [788, 650], [772, 700]])}
${cliff([[160, 262], [300, 240], [460, 232], [620, 238], [740, 262]])}
${cliff([[790, 520], [772, 480], [700, 462], [600, 452], [500, 450], [400, 452], [300, 450], [215, 432], [150, 398]])}
<circle cx="585" cy="735" r="9" fill="#2f6aa0" stroke="#d9cdb4" stroke-width="1.5"/>
<path class="bank" d="${smooth([[585, 735], [500, 728], [420, 742], [330, 730], [220, 724], [120, 734], [60, 730]])}"/>
<path class="river" d="${smooth([[585, 735], [500, 728], [420, 742], [330, 730], [220, 724], [120, 734], [60, 730]])}"/>
<ellipse cx="470" cy="368" rx="72" ry="26" fill="#9b7fdc" fill-opacity=".4" stroke="#c3b1f0" stroke-width="2"/>
<path class="stream" d="${smooth([[500, 376], [440, 380], [370, 396], [300, 410], [282, 414]])}"/>
<g fill="#cbbf9e" fill-opacity=".85"><circle cx="478" cy="606" r="3"/><circle cx="470" cy="613" r="3"/><circle cx="463" cy="621" r="3"/><circle cx="459" cy="631" r="3"/><circle cx="486" cy="612" r="3"/><circle cx="492" cy="622" r="3"/><circle cx="495" cy="632" r="3"/></g>
<circle cx="476" cy="619" r="22" fill="none" stroke="#d32f2f" stroke-width="1.5" stroke-dasharray="3 3"/>
<rect class="bld" x="384" y="646" width="30" height="20"/><circle cx="424" cy="676" r="4" fill="#2f6aa0" stroke="#111"/>
<g class="bld"><rect x="736" y="534" width="14" height="10"/><rect x="754" y="540" width="14" height="10"/><rect x="742" y="552" width="14" height="10"/><rect x="762" y="556" width="12" height="9"/></g>
<g fill="none" stroke="#e5d9bf" stroke-width="9" stroke-linecap="round"><path d="M173,332 a32,32 0 0 1 64,0"/><path d="M146,350 a18,18 0 0 1 36,0" stroke-width="6"/></g>
<g stroke="#2a2418" stroke-width="2.5" fill="none"><path d="M770,252 H960"/><path d="M760,196 H950"/><path d="M760,138 H950"/><path d="M760,82 H950"/><path d="M770,22 H950"/><path d="M780,-36 H950"/><path d="M790,-110 H950"/></g>
<g fill="#cdb170" stroke="#6a5a3a" stroke-width="2" transform="translate(210,-669)"><path d="M290,84 L290,66 L298,66 L298,72 L308,72 L308,64 L318,64 L318,70 L328,70 L328,62 L338,62 L338,70 L350,70 L350,64 L360,64 L360,72 L370,72 L370,66 L378,66 L378,84 Z"/></g>
<path d="M470,-650 C500,-690 600,-690 640,-640" fill="none" stroke="#f2d78a" stroke-width="3" stroke-opacity=".5" stroke-dasharray="3 6"/>
<rect x="573" y="-528" width="14" height="34" fill="#111" stroke="#f2d78a" stroke-width="3"/>
<g fill="#5a4a3a" stroke="#111" stroke-width="1.5"><rect x="716" y="52" width="16" height="12"/><rect x="736" y="56" width="16" height="12"/><rect x="724" y="68" width="14" height="10"/></g>
<g fill="#cbbf9e" fill-opacity=".85"><circle cx="840" cy="260" r="3"/><circle cx="850" cy="264" r="3"/><circle cx="862" cy="258" r="3"/><circle cx="872" cy="262" r="3"/></g>
<circle cx="275" cy="415" r="12" fill="#000" stroke="#4fc3f7" stroke-width="3"/>
</g>

<g filter="url(#rough)">
${under.map((c) => `<path d="${outline(c)}" fill="${c.fill}" fill-opacity=".66"/>`).join("\n")}
</g>
<g filter="url(#wob)">
<path fill="url(#rock)" d="${blob(430, 468, 225, 72, 3, 55)}"/>
<path fill="url(#rock)" d="${blob(690, 400, 165, 80, -42, 53)}"/>
</g>
<g>
${under.map((c) => `<path class="under" d="${outline(c)}"/>`).join("\n")}
${surface.map((c) => `<path class="terr" stroke="#f1e8d0" d="${outline(c)}"/>`).join("\n")}
</g>
<g id="cave">
<g fill="#0c1d2e" stroke="#4a8fd0" stroke-width="2"><ellipse cx="445" cy="470" rx="40" ry="13"/><ellipse cx="505" cy="435" rx="42" ry="14"/><ellipse cx="385" cy="426" rx="34" ry="12"/><ellipse cx="380" cy="505" rx="34" ry="12"/></g>
<g fill="#5a6a78" stroke="#111" stroke-width="1"><circle cx="420" cy="456" r="4"/><circle cx="340" cy="470" r="4"/><circle cx="460" cy="505" r="4"/><circle cx="540" cy="480" r="4"/><circle cx="310" cy="440" r="4"/><circle cx="480" cy="455" r="4"/></g>
<g><circle cx="510" cy="432" r="26" fill="url(#shaft)"/><circle cx="410" cy="410" r="22" fill="url(#shaft)"/><circle cx="345" cy="480" r="22" fill="url(#shaft)"/></g>
</g>

<g id="routes">
<path class="wear" d="${smooth(r1)}"/><path class="wear" d="${smooth(r6)}"/><path class="wear" d="${smooth(r7)}"/>
<path class="main" d="${smooth(r1)}"/>
${u4.map((r) => `<path class="mainu" d="${smooth(r)}"/>`).join("\n")}
<path class="mainu" d="${smooth(u5)}"/>
<path class="road" d="${smooth(oldRoad)}"/>
<path class="main" d="${smooth(r6)}"/>
<path class="main" d="${smooth(r7)}"/>
<path class="main" d="${smooth([[580, -510], [560, -560], [540, -600]])}" marker-end="url(#ar)"/>
<path d="M196,314 L214,330 M214,314 L196,330" stroke="#d32f2f" stroke-width="4"/>
${branches.map((b) => `<path class="${b.solid ? "main" : "alt"}" d="${smooth(b.d)}"/>`).join("\n")}
${shortcuts.map((s) => `<path class="short" d="${smooth(s)}"/>`).join("\n")}
</g>

<g id="sights">
${sights.map((s) => `<path id="${s.id}" class="sight" d="${s.d}"/>`).join("\n")}
${sightTexts}
</g>

<g id="places">
${markerGroups({ shrines: [], lookouts, bosses, people, landmarks })}
${labels}
</g>
<g id="shrines">${markerGroups({ shrines })}</g>
<g id="titles">${pills.join("\n")}</g>

${scaleBar({ y: 790, metresPerBar: 100 * M_PER_PX, pxPerBar: 100, note: `1 px = ${M_PER_PX} m` })}
</g>
${titleBlock("Game 1: the ascent", ["The caves lie under the road, so the map is layered:", "surface chapters solid, underground ones drawn", "as a translucent layer with a dashed blue edge.", "The Bastion lies far north, off the map."])}
${legend()}
<g transform="translate(1072,470)">
<text class="lg" font-weight="bold">One world</text>
<text class="sm" y="20">The aquifer starts about 120 m up and falls</text>
<text class="sm" y="36">to valley level. Water runs downhill, so the</text>
<text class="sm" y="52">spring at the cliff foot feeds the river. The</text>
<text class="sm" y="68">Ch1 black does not follow it: the drift draws</text>
<text class="sm" y="84">it upslope to a seep in Ch4. The old road</text>
<text class="sm" y="100">(grey, dashed) is barred at the arches.</text>
<text class="lg" font-weight="bold" y="128">Shrines and shortcuts</text>
<text class="sm" y="140">Four to seven shrines per chapter.</text>
<text class="sm" y="156">A shortcut links a later shrine back to an</text>
<text class="sm" y="172">earlier one in the same chapter only.</text>
<text class="lg" font-weight="bold" y="208">Lookouts</text>
<text class="sm" y="228">Placed mid-chapter to tease. A later chapter</text>
<text class="sm" y="244">shows the same place from a new angle.</text>
</g>

<g id="elev" transform="translate(0,${SHIFT})">
<text x="30" y="842" font-size="16" font-weight="bold" fill="#eee">Elevation along the route (metres above the Low Road, illustrative)</text>
<text x="30" y="860" class="sm">The Climb rises 180 m to the rim. The fall drops about 60 m in three stages, then the caves descend to valley level. The Escape climbs about 320 m and the terraces rise to about 400 m, above the rim.</text>
<line class="ax" x1="70" y1="876" x2="70" y2="1030"/><line class="ax" x1="70" y1="1020" x2="1380" y2="1020"/>
<path class="ax" d="M70,${ey(400)} H1380 M70,${ey(300)} H1380 M70,${ey(200)} H1380 M70,${ey(100)} H1380" stroke-dasharray="2 6"/>
<path d="M70,${ey(0)} H1380" stroke="#f1e8d0" stroke-opacity=".5" stroke-width="1.5"/>
<g class="sm"><text x="24" y="${ey(400) + 4}">400</text><text x="24" y="${ey(300) + 4}">300</text><text x="24" y="${ey(200) + 4}">200</text><text x="24" y="${ey(100) + 4}">100</text><text x="42" y="${ey(0) + 4}">0</text><text x="1290" y="${ey(0) - 5}">Low Road surface</text></g>
<g fill-opacity=".28">${chapters.map((c, i) => `<rect x="${SX(i)}" y="${ey(420)}" width="187.14" height="${420 * 0.3 + 20}" fill="${c.under ? "#3f86c4" : c.fill}"/>`).join("")}</g>
<path d="${elevPath} L1380,1000 L70,1000 Z" fill="#f1e8d0" fill-opacity=".1"/>
<path class="prof" d="${elevPath}"/>
<g class="lb" text-anchor="middle">${chapters.map((c, i) => `<text x="${(SX(i) + 93.5).toFixed(0)}" y="1048">Ch ${c.id}  ${km(chapterLengths[i])}</text>`).join("")}</g>
<text class="lb" x="650" y="${ey(60)}">the fall, about 60 m</text>
<circle class="lm" cx="560" cy="${ey(180)}" r="5"/><text class="lb" x="470" y="${ey(180) - 8}">Arches (+180 m)</text>
<circle class="lm" cx="1005" cy="${ey(320)}" r="5"/><text class="lb" x="920" y="${ey(320) - 8}">Queue foot (+320 m)</text>
<circle class="lm" cx="1330" cy="${ey(420)}" r="5"/><text class="lb" x="1200" y="${ey(420) + 16}">Gate (+420 m)</text>
<path class="sight" d="M130,${ey(4)} C250,${ey(230)} 420,${ey(240)} 552,${ey(178)}"/><text class="sl" x="170" y="${ey(210)}">Ch 1 sees the arches</text>
<path class="sight" d="M1190,${ey(400)} C950,${ey(380)} 700,${ey(300)} 578,${ey(184)}"/><text class="sl" x="760" y="${ey(330) - 4}">Ch 6 sees them again from above</text>
</g>`;

writeFileSync(new URL("./world_map_v2.svg", import.meta.url), svgDoc({ title: "Lumb world_map_v2: overview", w: W, h: H, css: ".road{fill:none;stroke:#9a9a9a;stroke-width:3;stroke-dasharray:3 6;stroke-linecap:round}", body }).replaceAll("world_map_v1", "world_map_v2"));
console.log(chapterLengths.map(km).join(" | "));
console.log(layout.warnings.length ? layout.warnings.join(String.fromCharCode(10)) : "no placement warnings");
