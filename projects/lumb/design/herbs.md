# Herbs, potions and brewing

Status: current as of 2026-12-09

## What is decided and built

- Ch1 has pickup-only herbs with no effect: no healing, no stat change, no use action, no brewing, no camp (M-025, shipped v0.6.18; T-669). Herb patches sit in Z02 and Z03, placed 3 m beside the first markers of each zone (the map has no herb markers). Scruff stops and looks at each patch once when nearby, then resumes following. Each player can pick up a patch once; the herb count is stored per player, derived from `herb-<id>` deeds so it saves with them. A nettle prop is wired into the patch.
- A picked herb is a material item in the bag and is listed under the inventory's Materials tab with the other material items (D-236).
- Yarrow, moss, fish skin, willow bark and nettle are material items with no stack limit (T-1184). Ids: `herb_yarrow`, `herb_sphagnum` (moss), `herb_fish_skin`, `herb_willow_bark`, `herb_nettle`. Gameplay counts and spends them through `IPouch` on the player (`Assets/Game/Remedies`). Using them and finding the four new ones in the world are not built.
- Bilberry, funnel chanterelle and fly agaric stand in Ch1 as scenery (T-1200): no prompt, no glow, no collider, not items.
- Shrine rests already restore everything, so a potion has nothing to fix in a demo with a main path of about 18.5 min. Ch1 has no flasks and no loot treadmill; essence comes only from Draws, first kills and a starter grant (D-159).

## Draft: wounds, Mend, remedies, scars and the Draw (author's rules, 2026-12-28; not built)

These rules come from the author. "To confirm" marks a point that is only proposed. Until this is built, `combat.md` section 6, `attunement-rules.md` section 6 and `coop-story-plan-final.md` sections 6 and 6b describe the game as it is.

### Healing and gathering

- The game must be playable without remedies. They make survival easier and must never feel tedious or mandatory.
- Full healing happens at a cairn. A rest closes every wound.
- Gathered items go in the Inventory with no stack limit. Each patch can be picked once and never regrows, and a rest refills nothing, so the world sets the supply.
- The season is early autumn.

| Item | Job | Used |
|---|---|---|
| Yarrow | Dresses a cut, which then leaves no scar at a rest | One press, then 3 to 4 s kneeling |
| Moss | Dresses a bruise (bruises never scar) | One press, then 3 to 4 s kneeling |
| Fish skin | Dresses a burn, which then leaves no scar at a rest | One press, then 3 to 4 s kneeling |
| Willow bark | Halves limb penalties for 20 to 25 s; one dose per cairn rest; wounds still count and still scar | One press, then 1 to 1.5 s |
| Nettle | Prevents one scar from an undressed cut or burn | At a cairn only, never on the wheel |

- Fish skin first appears in Chapter 4, the first chapter where an enemy burns the player. Chapter 1 has none.
- Honey is cut. Bilberry, funnel chanterelle and fly agaric are scenery that cannot be picked, kept for a later brewing update.

### Controls

- Holding LT opens a wheel of the owned consumables with their counts. Pointing at one with the right stick selects it straight away, with no button press, and never uses it. An item that cannot be used now is dimmed with a short reason. Time keeps running, and each co-op player has their own wheel.
- D-pad up uses the selected item. One press starts it. Any damage cancels it, even without a stagger, and so does B. An item is spent only on completion.
- A dressed limb works again, and dressed wounds no longer stop sprinting or cause a limp. A hit on a body part takes off its oldest dressing, and each further hit takes off the next; that wound hurts and can scar again. A dressed wound still counts toward the wound limit (3 at first).
- When two wounds suit the selected remedy, it treats the newest undressed one.

| Button | Alone | With LT held |
|---|---|---|
| X | Attack; hold near a Draw target to Absorb | Sheathe or draw |
| Y | Mend; hold near a Draw target to Restore | Free |
| B | Dodge | Free |
| A | Jump | Free |
| RT | Block and parry; with a bow, hold to draw and let go to fire | |
| D-pad up | Use the selected consumable | |
| D-pad down | Free | Light or snuff the torch |
| LB | Lock on | |
| RB | Interact | |

- To confirm: near a Draw target a quick press of X still attacks, when the button is let go, so a downed ghoul never stops the player fighting others.
- Both sticks, their clicks and d-pad left and right stay as they are.
- The "look for the way" hold is removed from the game. The journal goal line and the light over the goal stay.
- Keyboard: hold Q for the wheel and point with the mouse, R uses the selected item. Every other key stays.

### Mend

- The player wakes with 0 uses. The first cairn rest grants the first. After that it is one use between rests or respawns; the passive tree can raise the maximum. The cooldown stays.
- Mend closes a cut or burn and always leaves a permanent scar, unless a partner takes the wound. The wound arrives undressed on the partner.
- If an offer ends with nothing mended, the use is refunded.

### Scars

- Permanent, with no cap and no effect on strength or stamina. They are the visual record of the run.
- The wounds of the wake never scar.
- Nettle is always a choice. At a cairn the player picks which undressed cuts and burns to spend it on, or none; it is never spent by itself.
- Order at a cairn: the nettle choice, the remaining undressed cuts and burns become scars, then the wounds close and Mend refills. Neither a rest nor a Restore removes a scar.
- On death, undressed cuts and burns become scars too, alongside the death scar, so dying never beats resting.
- Six body zones: head, torso, each arm, each leg. The newest 4 ordinary scars in a zone are clear and older ones fade into the skin. Fading is only how they look: every scar stays in the record.
- Death scars never fade, and do not count toward the 4.
- NPCs react to particular scars, such as a scarred face, a burned arm or a death scar, never to a total.

### Restore and Absorb

- **Restore:** releases the corruption and heals the target. It gives back one Mend use, up to the maximum. It no longer clears a scar.
- **Absorb:** kills the target. If the player has any wound, dressed and bruised ones included, it closes them all without a scar and gives no power. If unhurt, it gives corruption power.
- Each Absorb adds a dark vein that never fades and looks different from a scar. NPCs react to it.
- Healing and the Mend refund come only from major corrupted targets, never from ordinary ghouls or death pockets.

### Places in Chapter 1

Optional areas only where they are built.

| Item | Count | Places |
|---|---|---|
| Yarrow | 6 | Z01 road verge between the wake and cairn S1 (the first one a player meets); Z01 by waymark W1; Z03 waystation yard wall; Z03 ruin; Z05 dry ground before cairn S5; Z06 arch knoll |
| Moss | 4 | Z02 rocks at the clean spring; Z02a cut-bank cave mouth; Z04 stones of the dead ring; the fall cave by its pool |
| Willow bark | 4 | Riverside willows: Z01 wake bank; Z02 by the ford; Z02 below the spring; Z07c marsh edge |
| Nettle | 6 | The four existing patches in Z02 and Z03, kept under their ids; Z03 ruin ditch; Z07b war camp |

### Before building

- Scar zones need new rendering: the body draws 9 strokes at most today, death scars included.
- Only Tana's mid-fight choice pays out today. The three mini-bosses are not set up as Draw targets.
- Docs to revise when built: `combat.md`, `attunement-rules.md`, `coop-story-plan-final.md`, `creatures.md` section 6.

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
