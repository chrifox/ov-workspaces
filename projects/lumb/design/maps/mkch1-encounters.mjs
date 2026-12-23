const group = (id, zone, at, count, species, note) => ({ type: "marker", id, kind: "encounter", zone, at, count, species, role: "standard", aggro_radius: 16, note });

export const roadsideEncounters = () => [
  group("E-Z04-west", "Z04", [764, 114], 1, "spider", "a lone spider in the dead brush before the waymark, well clear of the remains ring"),
  group("E-Z04-ridge", "Z04", [838, 66], 1, "ghoul", "a ghoul among the bones east of the ring"),
  group("E-Z04-east", "Z04", [845, 52], 2, "spider", "spider pair on the east rim above the ring"),
  group("E-Z04-north", "Z04", [826, 44], 2, "ghoul", "ghoul pair where the dead were laid on the north side of the ring"),
  group("E-Z05-gate", "Z05", [936, 126], 2, "ghoul", "ghoul pair below the fifth cairn on the approach to the arena"),
  group("E-Z05-slope", "Z05", [950, 112], 1, "spider", "lone spider on the slope below the arena"),
  group("E-Z05-west", "Z05", [925, 52], 2, "ghoul", "ghoul pair north of the scar, off the arena"),
  group("E-Z05-rise", "Z05", [990, 118], 1, "ghoul", "lone ghoul south-east of the arena"),
  group("E-Z05-flank", "Z05", [975, 128], 2, "ghoul", "ghoul pair on the south flank of the arena approach"),
  group("E-Z06-knoll", "Z06", [480, 80], 1, "spider", "gnawed bones and silk on the tor stones below the knoll; the guard that makes the knoll chest earned"),
];
