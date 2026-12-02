# Main menu background: art brief (vision-aligned)

> Status 2026-12-02: the focal point below (a Shade Aquifer monolith) is stale. Use the Bastion's warm glow as the distant focal point on the horizon, a pilgrim silhouette on the right third, no light imbalance shown, and no lanterns. NEW ART needed against this update; the rest of the brief stands.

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

---

## Alternate tone: grimdark, as supplied

Kept for comparison. It departs from VISION.md (lonely wonder, mythic and dreamlike but grounded; light and shadow neither good nor evil), so the section above is the brief to use.

### 1. Objective

Create a grounded, atmospheric 2D background illustration for the vertical slice title screen. Because this background will sit behind a live/overlaid character preview and the main menu UI, it must establish our grimdark world tone immediately without competing visually with the foreground character or menu typography.

### 2. Composition and layout constraints

- Asymmetric rule-of-thirds: reserve the right third of the frame as a clean, unobstructed "stage" for the character preview. Ensure the horizon line and ground plane align naturally with a standing/idle character perspective.
- UI safe zone (left third): keep it low-frequency, dark and low-contrast so the game logo and menu buttons ("Continue", "New Game", "Settings") remain legible without heavy UI backing boxes.
- Focal point and depth: place a distant, oppressive environmental landmark (e.g. a ruined citadel, massive monolith, or war-torn horizon) in the centre-left background to draw the eye into the world without cluttering the character's silhouette.

### 3. Mood, lighting and colour palette

- Atmosphere: oppressive, weathered and visceral. Avoid high-fantasy saturation, clean stone, or heroic golden-hour lighting. Everything should feel lived-in, scarred and heavy.
- Palette: desaturated earth tones, cold slate grays, bruised purples and muted ash, punctuated by a single restrained warm or sickly accent light (e.g. distant smoldering ruins, overcast pale moonlight, or a low diegetic fire source).
- Rim light: design the environmental light source to naturally motivate a subtle rim light on the character in the right third, separating their dark armor/silhouette from the background.

### 4. Technical and handoff requirements

- Resolution: native 4K (3840 x 2160 px) minimum, with +10% bleed/safe-area margins to support ultrawide (21:9) without awkward cropping.
- File format: layered .PSD (16-bit) plus flattened .PNG / .TGA.
- Layer separation: Foreground (ground plane/debris), Midground (ruins/structures), Background (skybox/distant landmarks) and Atmosphere/Fog in separate layer groups, so Tech Art/UI can add subtle fog, embers or camera breathing in engine.
- Reference / alignment: [Team Lead: attach 1-2 existing vertical slice environment concept pieces and the exact camera angle/FOV used for the character preview.]
