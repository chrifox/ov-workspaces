# Terminology and style

Player-facing text is read from keys through `Loc.Get` (Assets/Game/Localisation). The en table is `EnTable`; the glossary and banned words are `Glossary`. Tests enforce this page.

## Terms

| Term | Use |
| --- | --- |
| corruption | The sickness the bargain moved onto the wilds. Lower case in prose. |
| the Shade | What corruption does to people and land. "the Shade", capital S. |
| the Still | The light variant of corruption: the stopped, held state. "the Still", capital S. |
| the Clear | Balance (D-188). "the Clear", capital C. |
| Draw, Restore, Absorb, Leave | The four Draw verbs. Capitalised when named as an action. |
| Lumb | The place and the people. Always capitalised in prose. |

## Banned

- "the dark" (D-185, D-188): use the Shade or the Still.
- "rot" as a whole word, any case (D-204): use corruption. Code identifiers (Ch1LeafRot) are not player text and stay.
- Lower-case "the shade" and "lumb" in prose.

## Labels

- Buttons and prompts are verb-only: the first word is a verb from `Glossary.Verbs` ("Rest", "Equip", "Leave"). No nouns such as "Alignment".
- Keys are stable ids: `area.name.part` (for example `road.card.7`). Never reuse a key for different copy.
- No raw string literals passed to label setters in new code; add a key. The raw-literal allowlist in Localisation tests may only shrink.

## Pseudo-locale

`Loc.Locale = Loc.Pseudo` accents letters, adds 40% length and wraps text in brackets. Every screen must fit under it.

## Labels in code

All new labels come from `TextFactory.Create` (TextMeshPro; Marcellus SC, then fallback fonts). Do not add `UnityEngine.UI.Text`.
