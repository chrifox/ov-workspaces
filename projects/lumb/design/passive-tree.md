# Passive tree

Replaces the five attributes and the restoration tree (D-158). Design only; code follows later.

## Decided

1. Point source: essence only, one pool. No XP and no levels, and no level display. Power comes from essence-bought nodes and from the gear the player chooses (gear design tbd).
2. The five attributes stay as stats; small nodes add to them. Arms are laid out per attribute plus Mending, with bridge nodes between neighbouring arms so builds can be hybrids. The XP bar (bottom of the screen) is removed.
3. Keystones are all sealed in the demo; one buyable is a stretch goal.
4. Respec in the demo: free, per node, at any shrine; a refund may not orphan owned nodes. Full game keeps obelisk-only with a fee after the first boss.
5. Essence payouts: Draw Restore 20, Absorb 12, mandatory kill 3 (first kill of each enemy only), 10 starter grant at the first shrine; per-rest cap stays.
6. Saves: old saves are not supported (D-160): no migration; a pre-v9 save starts a fresh game.
7. Co-op: per-player tree and essence; hold time and threshold use each player's own tree; the shared boss restore window uses the higher Patient Mender value of the two players.
8. Tree tab (T-758, author playtest 2026-12-11; amends D-159 point 8, no hold to buy):
   - Nodes are circles: small, notable and keystone differ by size; a sealed keystone carries an x.
   - States: owned is a solid amber disc; pending is a teal disc with a dark centre dot; affordable is a hollow amber ring; reachable but too dear is a hollow grey ring; out of reach is small and dim; sealed is small and red. The focused node has a white ring. Links between owned nodes are amber, links to a pending node teal.
   - Preview: the fixed detail panel shows the focused node (name, kind and arm, effect, state and cost, before and after stat values counted on top of the other pending nodes). Stick, d-pad, arrows or WASD move focus along links; hovering a node with the mouse focuses it too.
   - Add and remove: A, Enter, Space or a left click adds a point to the focused node as a pending choice; the same input on a pending node removes it. A node can be added when it links to an owned or pending node and the essence left after pending spend covers its cost. A pending node cannot be removed while another pending node depends on it. Nothing is spent yet.
   - Apply: the Apply button in the detail panel (click, Y or F) locks in all pending nodes; only then is essence spent and the game saved. The button is disabled while nothing is pending. Essence top right reads what is left after pending spend plus the pending count and cost.
   - Leaving the tab or closing the menu without Apply discards pending choices.
   - Refund (decided 4) stays immediate on owned nodes at a shrine: X on keyboard and pad. It is refused while a pending node depends on that node.
   - Co-op: each player's tree reads only that player's pad or keyboard; the mouse belongs to the keyboard player.

## Open (in order, recommended default first)

2. Cap and carry-over: fixed total node count, about 40 for Game 1; keep the per-rest essence cap.
3. Node types: small (stat), notable (named effect), keystone (trade-off). No ability-granting nodes (D-051 keeps abilities on weapons).
4. Layout: one start node, five regions named after the old attributes, plus a Restoration region.
5. Attribute mapping: each old point becomes a small node with the same per-point value; fill the empty stats (melee damage, armor, move speed, dodge cooldown).
6. Restoration fold-in: Steady Hands, Gentle Eye, Patient Mender become ranked notables in their own region; pick one cost scheme.
7. Clear's payoff: Restoration region open to everyone, never gated by attunement.
8. Weapon ties: no classes, no weapon requirements (drops VISION's "weapon requirements").
9. Respec: at the obelisk, per node, free before the first boss, then an essence fee.
10. Gear: gives derived stats directly, not attribute bonuses.
11. Co-op: per-player tree and essence.
12. UI: one Tree tab replacing Skills and Attributes; spend at a shrine; stick moves along links, A adds or removes a pending point, Apply locks in (decided 8), X refunds at the obelisk.
13. Saves: no migration (D-160).

## Docs to update when final

VISION.md line 38, decisions.md (supersede), design/attunement-rules.md lines 38 and 86-88, concept_art/board.json ui shots, milestones.toml line 23, specs/SPEC-012.md, feedback.md line 180, design/concept.md, design/ch6-tithe-terraces.md, memory lumb-ui-concept-decisions.
