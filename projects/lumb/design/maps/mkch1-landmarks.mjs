const mark = (kind, id, zone, at, rest = {}) => ({ type: "marker", id, kind, zone, at, ...rest });
const landmark = (id, zone, at, model, rest) => mark("landmark", id, zone, at, { model, ...rest });
const cue = (id, zone, at, cueName, rest) => mark("detour-cue", id, zone, at, { cue: cueName, ...rest });
const vista = (id, zone, at, yaw) => mark("vista", id, zone, at, { yaw });

const bearing = (eye, look) => Math.round(((Math.atan2(look[0] - eye[0], eye[1] - look[1]) * 180) / Math.PI + 360) % 360);
const heading = (a, b) => Math.round((Math.atan2(b[1] - a[1], b[0] - a[0]) * 180) / Math.PI);

export const landmarks = ({ runAt }) => {
  const door = runAt(38);
  const fordFrom = [304, 246];
  const fordTo = [310, 266];
  const hollowFrom = [158, 214];
  const hollowTo = [156, 204];
  return [
    landmark("lm-z00-hearth-lantern", "Z01", [door[0] + 2.5, door[1] - 2.5], "hearth-lantern"),
    landmark("lm-z01-erratic", "Z01", [97, 211], "erratic", { size: [3.8, 3.2, 3.6], yaw: 20 }),
    landmark("lm-z01-cairn", "Z01", [123, 237.5], "tall-cairn"),
    landmark("lm-z01-wall", "Z01", [172, 250], "drystone-wall", { size: [40, 0.7, 1.1], yaw: -8 }),
    cue("cue-z01-hollow-track", "Z01", [157, 209], "trodden-track", { yaw: heading(hollowFrom, hollowTo), length: 11 }),
    cue("cue-z01-hollow-fence", "Z01", [150.5, 205.5], "broken-fence", { yaw: 75, length: 8 }),
    cue("cue-z01-hollow-tree", "Z01", [160.5, 203], "pale-tree"),
    cue("cue-z01-ledge", "Z01", [142.5, 193], "ledge", { yaw: 90 }),
    cue("cue-z02-ford", "Z02", [308, 262], "ford-stones", { yaw: heading(fordFrom, fordTo), length: 13 }),
    cue("cue-z02-far-bank", "Z02", [312, 275], "trodden-track", { yaw: heading([311, 268], [315, 281]), length: 12 }),
    landmark("lm-z03-ruin", "Z03", [640, 142], "ruin-house", { size: [14, 9, 4.5], note: "on the ruin terrace, over the ruin footprint" }),
    landmark("lm-z03-ruin-vine", "Z03", [647, 148], "vine-mass", { size: [4, 4, 3.4] }),
    landmark("lm-z03-well", "Z03", [688, 200], "well"),
    landmark("lm-z03-well-lantern", "Z03", [691, 200], "cage-lantern"),
    landmark("lm-z03-well-vine", "Z03", [686, 203], "vine-mass", { size: [3.4, 3.4, 2.8] }),
    landmark("lm-z03-lip-wall", "Z03", [640, 162], "drystone-wall", { size: [46, 0.7, 1.1], yaw: 0 }),
    cue("cue-z03-roof-ledge", "Z03", [628, 120], "ledge", { yaw: 180 }),
    vista("vista-z03-scar", "Z03", [628, 118], bearing([628, 118], [906, 76])),
    vista("vista-z02-far-bank", "Z02", [314, 278], bearing([314, 278], [322, 237])),
    landmark("lm-z06-arch", "Z06", [482, 40], "arch", { yaw: bearing([482, 86], [470, 60]) }),
    landmark("lm-z06-tor-1", "Z06", [484, 58], "erratic", { size: [3, 2.6, 2.8], yaw: 35 }),
    landmark("lm-z06-tor-2", "Z06", [487, 64], "erratic", { size: [2.6, 2.4, 3.2], yaw: 110 }),
    landmark("lm-z06-tor-3", "Z06", [480, 68], "erratic", { size: [2.2, 2.2, 2.4], yaw: 200 }),
    vista("vista-z00", "Z01", [18, 226], bearing([18, 226], [33, 229.5])),
    vista("vista-z01", "Z01", [118, 230], bearing([118, 230], [175, 227])),
    vista("vista-z02", "Z02", [300, 234], bearing([300, 234], [372, 250])),
    vista("vista-z03", "Z03", [600, 210], bearing([600, 210], [640, 160])),
    vista("vista-z04", "Z04", [788, 108], bearing([788, 108], [822, 78])),
    vista("vista-z05", "Z05", [930, 92], bearing([930, 92], [952, 62])),
    vista("vista-z06", "Z06", [482, 86], bearing([482, 86], [470, 60])),
  ];
};
