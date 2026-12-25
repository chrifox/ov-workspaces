# Herbs, potions and brewing

Status: current as of 2026-12-09

## What is decided and built

- Ch1 has pickup-only herbs with no effect: no healing, no stat change, no use action, no brewing, no camp (M-025, shipped v0.6.18; T-669). Herb patches sit in Z02 and Z03, placed 3 m beside the first markers of each zone (the map has no herb markers). Scruff stops and looks at each patch once when nearby, then resumes following. Each player can pick up a patch once; the herb count is stored per player, derived from `herb-<id>` deeds so it saves with them. A nettle prop is wired into the patch.
- A picked herb is a material item in the bag and is listed under the inventory's Materials tab with the other material items (D-233).
- Shrine rests already restore everything, so a potion has nothing to fix in a demo with a main path of about 18.5 min. Ch1 has no flasks and no loot treadmill; essence comes only from Draws, first kills and a starter grant (D-159).

## Later, not decided

- Brewing at the shrines S1 to S5 where the player already rests, with no separate camp until a story hub wants one (recommended by designer and developer).
- What herbs are for: mild situational effects with a price, never raw healing; offering one at a body as a Remembrance deed. This must be reconciled with `creatures.md` section 6 (healing is not a plant or a flask; no gathering or crafting loops).

## Plants (botanist; real Swedish/Nordic, ranked by 10 m readability)

| Plant | Real use | Game stretch | Safety |
|---|---|---|---|
| Fly agaric (röd flugsvamp, Amanita muscaria) | muscimol, delirium; folk use | "Dream Cap": visions, berserk draught with a heavy cost | TOXIC. Never "boil to fix". Panther cap (panterflugsvamp, Amanita pantherina) lookalike is deadlier |
| Foxglove (fingerborgsblomma, Digitalis purpurea) | digitoxin, heart drug, fatal overdose | steady-heart tonic, deadly overdosed | TOXIC. Never a tea. Leaves mistaken for comfrey |
| Destroying angel (vit flugsvamp, Amanita virosa) | amatoxins, liver failure | slow "rot" hazard | LETHAL. No cure, no safe lookalike shown |
| Meadowsweet (älggräs, Filipendula ulmaria), Z02 springs | salicylates, tea for fever and aches | pain and fever draught | grows beside water hemlock (sprängört, Cicuta virosa; deadly); never teach ID by umbels |
| Rosehip (nypon, Rosa majalis or R. canina), road and ruin hedges | vitamin C, soup, tea | scurvy cure: stamina | hairs inside itch; low risk |
| Nettle (nässla, Urtica dioica), Z03 ruins | greens, iron, fibre, dye, sting for rheumatism | blood tonic, poultice | harmless cooked |
| Bilberry (blåbär, Vaccinium myrtillus), spruce floor | dried berries against diarrhoea, purple dye | minor heal over time, night sight | herb Paris (ormbär, Paris quadrifolia) and baneberry (svart trolldruva, Actaea spicata) are toxic lookalikes |
| Bracken (skogsbräken, Pteridium aquilinum) | thatch, potash | spore sickness hazard | carcinogenic, never food |
| Old man's beard (skägglav, Usnea spp.) | antibacterial wound dressing | clean-wound pad | not for swallowing |
| Tinder fungus (fnöskticka, Fomes fomentarius) | amadou tinder, staunching bleeding | dry spark, relight a torch | not food |
| Henbane (bolmört, Hyoscyamus niger), ruins | hyoscyamine, sedative, witch ointment | sleep or hallucination poison | TOXIC, never medicine |

Hard rules: all in-game names are English (the Swedish name is research only); toxic plants carry a clear "poison" tag; never show a lookalike swap as harmless; stretched effects get in-world names; foxglove and destroying angel are flagged lethal; Scruff points at patches but the player never "eats from the wild".

## Brewing sketch for later (alchemist)

- Verbs to build first: steep (infusion), boil (decoction), bind (poultice), smoke (shared at the fire). Defer tincture, salve, dye.
- At a shrine after resting: hold interact on a pot, each player drops one herb, a steep ring fills in about 8 s, release in the bright zone for full potency, early is half, late is a bitter overbrew (the buff halves and the debuff stays). Toxins overbrew into self-poison.
- One brew per player per rest; drink before leaving camp; no carried flasks.
- Every remedy has a price. Example starting numbers: bilberry and rosehip tea +30% stamina regen 3 min then -20% for 1 min; nettle decoction 40% health over 20 s out of combat, -10% max health until rest; yarrow (rölleka, Achillea millefolium) poultice clears bleed and heals 25, needs 4 s of kneeling exposed; juniper (en, Juniperus communis) smoke cuts enemy detection 40% in 12 m but marks you to listening enemies; henbane salve weapon coating, costs 5 health per application.
- Recipes use plain health, bleed and poison; reconcile with Mend and attunement (`attunement-rules.md`) if brewing is built.

## Build cost (developer)

- Reuse: IActorScopedInteractable for per-player pickups, KeepsakeLog as the per-player pouch template, collected set in SaveGame for gone nodes, CharacterMenu.RequestShrine and MenuKit for a Brew tab, HealthModel and StaminaModel for instant effects, ItemNotices for toasts.
- Missing: status-effect framework, consumable concept, quick-use input binding, brew UI, buff HUD icon.
- Minimal (3 herbs, 2 instant potions, pouch, bare brew list at shrine): 3 tickets of about 400 to 500 lines. Full (6 timed effects, co-op input, HUD, VFX and SFX): 7 to 9 tickets.
- Risks: brew UI with two players on gamepad, status effects with pause and save rules, save version bump from 8 to 9.
- Do not persist active effects; clear them on rest.

## Open

- Where brewing lives later: at the shrines (recommended) or a camp hub.
- What herbs are for (see above).
