# Expert 14: Media and content previews

## What exists (reuse)
- Image serving: `concept.go conceptFile` and `refs.go refFile` both do `http.ServeFile` with nosniff, `CSP: sandbox`, a Content-Type taken from an extension map (`imageExts`), plus `safeImageName` / `filepath.Base` traversal checks. ServeFile gives Range, If-Modified-Since and ETag-less 304 for free. This is the safe-serving pattern; clone it, do not invent a new one.
- `refKind(name)` already classifies image / text / other. `textExts` covers md, json, toml, cs, go, ts, py. Extend this into the one shared kind table.
- `ImageViewer` (components/ImageViewer): modal, keyboard nav, focus trap, takes `ViewerImage {url, caption}[]`. Reuse as the "open full size" action from any image leaf. No zoom/pan in it; fine.
- Audio: `audio.go` is only a metadata board (`cues`, `acquired`, `credit`). It does NOT serve audio bytes. Audio files in lumb are not reachable by any endpoint today. Concept board is likewise a JSON index; images are named files in `design/`.

## The core problem: no generic file endpoint
Everything is served through purpose-built endpoints. Zoom needs one: `GET /api/p/{project}/file?path=<rel>` and `GET /api/p/{project}/thumb?path=<rel>&w=256`.
Safety rules (non-negotiable, copy the existing posture):
1. Resolve `filepath.Join(root, filepath.FromSlash(rel))`, then `filepath.EvalSymlinks` and verify prefix of the EvalSymlinks'd root (Windows: case-fold compare, reject `\\?\`, ADS `:`, reserved device names - `reservedDeviceName` exists). Prefer only paths that appear in the `git ls-files` / codemap listing (allowlist set), which kills traversal and `.git`/secrets by construction. Also deny `.env`, `*.pem`, `.git/**`.
2. Always `nosniff` + `CSP: sandbox`. Never serve html/svg inline with its own type from here: svg as `image/svg+xml` is safe only inside `<img>` plus the sandbox CSP; serve html/js as text/plain.
3. Content-Type from an allowlist map by extension; unknown becomes `application/octet-stream` + `Content-Disposition: attachment`.
4. Bound text previews: read max 256 KiB, return JSON `{text, truncated}`; never stream a 200 MB log into React.

## Per type: feasibility without new deps
| Type | Preview at zoom | Stdlib/browser only? |
|---|---|---|
| png/jpg/gif/webp | `<img loading="lazy">` of thumb; full via ImageViewer | Yes |
| Thumbnails | Go `image`, `image/png`, `image/jpeg`, `image/gif` decode in stdlib. Resize = hand-written box/nearest filter (~40 lines) on `image.RGBA`; NO webp decode (needs `golang.org/x/image`, a dep). | PNG/JPEG/GIF yes; WebP no |
| Large concept art (4-8 MP PNG) | Decoding 8 MP costs ~100-200 ms and ~32 MB RAM; cache result to `<workspace>/cache/thumbs/<sha1(path+mtime+size+w)>.jpg`, encode JPEG q80, serve with long Cache-Control + ETag. Limit concurrency to 2 via a channel semaphore. | Yes |
| Alternative: skip server thumbs | Browser downscales full images; at 300 images x 3 MB that is ~1 GB of decode memory. Server thumbs are worth it above ~50 images. | - |
| Audio (wav/mp3/ogg) | `<audio controls preload="none">` over `/file` (Range works via ServeFile). Waveform: decode in browser with `AudioContext.decodeAudioData`, downsample to ~200 peaks, draw on canvas - only when the leaf is focused and the user presses play/expand. No server decode (stdlib has no mp3/ogg; wav is parseable in ~30 lines if wanted for a server peak cache). | Yes, browser |
| Suno music tracks (3-4 MB mp3) | Same; peaks cached in IndexedDB or skipped. Do not auto-decode on zoom. | Yes |
| 3D (.fbx/.glb/.gltf) | Thumbnail: no stdlib way to render. Options: (a) icon + metadata only (size, extension), zero dep; (b) pre-rendered PNG thumbnails produced by the existing unity-tools/Blender pipeline and found by naming convention `Foo.fbx` -> `Foo.thumb.png`; (c) live viewer = three.js (~600 KB min) plus GLTFLoader and FBXLoader: NEW DEPENDENCY, needs approval; loaded with `React.lazy` only on the deepest zoom of a model, one WebGL context at a time (browsers cap ~16). FBX binary needs fflate bundled by FBXLoader. Recommend (a) now, (b) opportunistically, (c) as a separate opt-in later. Also `<model-viewer>` web component handles glb only (a dep too). | (a),(b) yes; (c) one dep |
| Maps / world map images | Large PNG (maybe 4096^2). Needs deep-zoom: tile pyramid generated in Go (crop + resize, stdlib) into cache dir `z/x/y.jpg` 256 px tiles, rendered with CSS transforms or canvas. Without tiles, a single `<img>` with transform scale is fine up to ~8k px; beyond that, tiles. Tilemaps (Unity .tmx/.asset): not renderable; show as JSON/metadata. | Yes, but tile pyramid is real work; defer |
| Markdown | Fetch as text; render. A minimal renderer (headings, lists, code, links, bold) is ~80 lines and escapes by default (React text nodes, never `dangerouslySetInnerHTML`). A full CommonMark lib (marked/markdown-it) is a dep. VISION/STATUS/novel-notes are plain enough that minimal suffices. At low zoom show only first heading + first paragraph. | Yes |
| JSON / scenes / .unity YAML / .prefab | Text, truncated, monospace, optional collapsible tree for JSON (~60 lines). Unity .unity/.prefab are YAML with `!u!` tags: show summary only (count of `--- !u!` documents, GameObject names via regex). Never parse in full. | Yes |
| Code | Excerpt from `git show`/file read around the symbol line range (codemap already has symbols). No syntax highlighter (dep); monospace is fine. | Yes |
| .cs.meta, .meta, .blend, .psd, .tga | Hide .meta by default (noise, ~1 per asset in Unity). .tga/.psd/.blend: icon only (stdlib cannot decode; tga could be hand-parsed, not worth it). | - |

## Lazy loading at zoom depth
- Define content tiers by zoom: tier 0 (overview) = name + kind icon, zero requests. Tier 1 = thumbnail or first-line excerpt. Tier 2 = full viewer/player/text. Only tier-1 requests fire for items inside the viewport AND above a minimum on-screen size (e.g. >120 px wide), via `IntersectionObserver` with `rootMargin: 200px`; cancel with AbortController when it leaves.
- Budget: max ~6 concurrent thumb requests, hard cap ~150 live `<img>` nodes; recycle on scroll. react-query keys `['thumb', project, path, mtime]`, `staleTime: Infinity`.
- If rendered in pixi: images become textures (GPU memory 4 bytes/px; a 256^2 thumb = 256 KB; 500 of them = 128 MB, fine). Full-res textures must never be created for a grid. DOM `<img>` with CSS transform handles this more simply and keeps a11y; media is the strongest argument for HTML/DOM layer over canvas for leaf content.
- Audio and 3D never load until explicit user action (click). Autoplay and WebGL on hover are traps.

## Metadata endpoint (cheap, high value)
`GET /api/p/{p}/media-index` returns per path `{kind, size, mtime, w, h}`. Image dimensions via `image.DecodeConfig` (reads header only, microseconds, stdlib). That powers correct aspect-ratio placeholders (no layout shift) and tells the zoom layer which items are "visual". Cache keyed by mtime.

## Windows/cross-platform gotchas
- Backslashes: API paths always forward-slash, convert with `filepath.FromSlash` server-side.
- Unity repos are huge (lumb Assets may hold thousands of .meta, FBX, textures): enumerate via the git-ls-files list once, memoise by HEAD sha plus dirty status; never walk the tree per request.
- Git LFS pointers: a "png" may be a 130-byte pointer text file; `DecodeConfig` failure must degrade to icon, not 500.
- Concurrent writers (Blender export mid-write): decode errors are normal; return 404/placeholder, do not cache failures for more than seconds.

## Recommendations
1. Build one safe `/file` + `/thumb` pair on the allowlist of tracked paths, with an on-disk JPEG thumb cache; reuse the `conceptFile` header posture and ImageViewer.
2. Ship in tiers: image, audio (native `<audio>` + lazy canvas waveform), markdown (mini renderer), JSON/text excerpt first; 3D as icon or prebuilt thumbnail; three.js only as a separately approved lazy chunk.
3. Render leaf media in the DOM layer on top of whatever draws the spatial layout; gate everything by zoom tier and IntersectionObserver.

## Risks
- Memory and request storms in Unity repos from naive "render thumbnail for everything".
- Path-safety bug on Windows (symlinks, ADS, case) leaks arbitrary local files, even on localhost (a malicious page can hit 127.0.0.1:4242 via CSRF/DNS rebinding: check Host/Origin header on `/file`).
