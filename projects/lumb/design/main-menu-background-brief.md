# Main menu background: art brief (vision-aligned)

## Objective

A grounded, atmospheric 2D background for the vertical slice title screen. It sits behind a live character preview and the menu UI. It must set the world tone (lonely wonder, mythic and dreamlike but grounded) at a glance without competing with the character or the menu text.

## Composition

- Asymmetric thirds. The right third is a clean, unobstructed stage for the character preview. The ground plane and horizon match a standing idle character's perspective.
- Left third is the UI safe zone: dark, low-frequency, low-contrast. The logo and the Continue / New Game / Settings list must read without backing boxes. UI text is bone-white (#E6E1D3) with a muted amber focus accent (#D9A441), so keep this zone darker than #15171B in value and free of fine detail.
- Focal point in the centre-left, distant: a monolith or restoration shrine standing in the Shade Aquifer cavern, framed by the cavern opening. It should read as scale and awe, not as a threat. It must not cross into the right third or touch the character silhouette.

## Mood and lighting

- Lonely wonder. Lighting does the heavy lifting: a single strong light shaft, or a pool of pale light on still water, cuts through the dark.
- Light and shadow are neither good nor evil. Do not paint the dark as menacing or the light as holy. The dark imbalance is black film on surfaces, drifting tendrils and slow black smoke, shown as strange and quiet.
- Semi-realistic stylised materials, not photoreal. No lanterns, no dying-light imagery.
- Palette (undecided project-wide, so propose within this): muted, near-black blue-slate and cold stone, black film accents, clear water in muted tones. One restrained accent: a pale cool or faint warm shaft. Avoid heroic golden-hour light and clean saturated fantasy colour.
- Rim light: the shaft or water glow is placed to the right and behind or above the character stage, so it motivates a subtle rim light on the character's shoulders and head to separate their silhouette from the background.

## Technical handoff

- Native 3840x2160 minimum, plus a 10% bleed on each side for 21:9 crops. Keep all key content inside the 16:9 safe area.
- Layered 16-bit PSD plus a flattened PNG or TGA.
- Layer groups: Foreground (ground plane, rocks, debris), Midground (cavern walls, structures, black film growth), Background (cavern depth, distant monolith or shrine), Atmosphere (fog cards, light shafts, smoke) so Tech Art can add fog drift, tendril movement or camera breathing in engine.
- Reference: attach existing vertical slice environment concepts and the exact camera angle and FOV of the character preview. [Team lead to attach.]
