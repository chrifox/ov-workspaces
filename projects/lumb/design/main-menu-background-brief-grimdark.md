# Main menu background: art brief (grimdark, as supplied)

Note: this tone departs from VISION.md (lonely wonder, mythic and dreamlike but grounded; light and shadow neither good nor evil). See main-menu-background-brief.md for the vision-aligned version.

## 1. Objective

Create a grounded, atmospheric 2D background illustration for the vertical slice title screen. Because this background will sit behind a live/overlaid character preview and the main menu UI, it must establish our grimdark world tone immediately without competing visually with the foreground character or menu typography.

## 2. Composition and layout constraints

- Asymmetric rule-of-thirds: reserve the right third of the frame as a clean, unobstructed "stage" for the character preview. Ensure the horizon line and ground plane align naturally with a standing/idle character perspective.
- UI safe zone (left third): keep it low-frequency, dark and low-contrast so the game logo and menu buttons ("Continue", "New Game", "Settings") remain legible without heavy UI backing boxes.
- Focal point and depth: place a distant, oppressive environmental landmark (e.g. a ruined citadel, massive monolith, or war-torn horizon) in the centre-left background to draw the eye into the world without cluttering the character's silhouette.

## 3. Mood, lighting and colour palette

- Atmosphere: oppressive, weathered and visceral. Avoid high-fantasy saturation, clean stone, or heroic golden-hour lighting. Everything should feel lived-in, scarred and heavy.
- Palette: desaturated earth tones, cold slate grays, bruised purples and muted ash, punctuated by a single restrained warm or sickly accent light (e.g. distant smoldering ruins, overcast pale moonlight, or a low diegetic fire source).
- Rim light: design the environmental light source to naturally motivate a subtle rim light on the character in the right third, separating their dark armor/silhouette from the background.

## 4. Technical and handoff requirements

- Resolution: native 4K (3840 x 2160 px) minimum, with +10% bleed/safe-area margins to support ultrawide (21:9) without awkward cropping.
- File format: layered .PSD (16-bit) plus flattened .PNG / .TGA.
- Layer separation: Foreground (ground plane/debris), Midground (ruins/structures), Background (skybox/distant landmarks) and Atmosphere/Fog in separate layer groups, so Tech Art/UI can add subtle fog, embers or camera breathing in engine.
- Reference / alignment: [Team Lead: attach 1-2 existing vertical slice environment concept pieces and the exact camera angle/FOV used for the character preview.]
