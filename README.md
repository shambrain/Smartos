# Smartos

A material-first Millennium theme for the Steam desktop client. Six CSS glass
materials and three palettes sit on one static depth field; the real Steam window
chrome is painted instead of imitated; a compact layout reduces the empty space
users complain about without hiding or shrinking any control.

There is **no canvas, no animated background and no JavaScript**. The theme is
paint and spacing only. It loads no remote assets and requests nothing over the
network.

- **Author:** `shambrain`
- **Framework:** [SteamClientHomebrew Millennium](https://github.com/SteamClientHomebrew/Millennium)
- **Version:** 2.0.0
- **Status:** 687 static checks pass; the Library surface and every option value were
  loaded in a live Steam client. See
  [`docs/VALIDATION_REPORT.md`](docs/VALIDATION_REPORT.md) for what was measured
  and what is still **NOT RUN**.

---

## What it does

| Area | Behaviour |
|---|---|
| Materials | Six token-only readings of the same surface system: `Obsidian` (smoked glass), `Frost` (bright Vista specular), `Nacre` (mother-of-pearl lobes), `Prism` (refracted cut glass), `Mercury` (liquid metal), `Dense` (no blur, near-opaque). Every material is a fixed-height sheen plus one uniform tint, so a 40 px bar and a 1400 px shelf read as the same material. |
| Palettes | `Violet abyss` (the original reference), `Graphite` (neutral near-black with a silver rim), `Cobalt amber` (deep cobalt plus one warm signal colour). Palettes own hue tokens only; materials own glass and frame tokens. All 3 × 6 combinations are legal. |
| Density | `Comfortable` (default) and `Compact`. Compact reduces navigation padding, game-row padding, shelf spacing and section-heading margins through four variables that real rules consume. No control is removed and no hit target shrinks below its icon. |
| Window frame | Steam draws its chrome inside CEF. The theme paints the real `.TopBar`, menu strip, drag area and `.WindowControls`; drag, double-click maximise, snap and every window button keep working because only paint properties change. Window buttons sit in one capsule, the account block in another. The Steam logo and wordmark are never covered. |
| Arrangement | The footer is an inset floating capsule inside Steam's own bottom strip rather than a full-width slab. The Library sort control is themed as a field instead of Steam's white pill. Shelves are painted once, so nested containers cannot double their alpha. |
| Depth field | One static multi-stop background on the real desktop element. No canvas, no `@keyframes`, no `background-attachment: fixed`, no filter on the field. |
| Type | Tektur (SIL OFL 1.1) ships locally as a 12 KB variable woff2 and carries navigation labels and section headings. Body copy stays on Steam's Motiva Sans, with Segoe UI in the fallback stack. |
| Accessibility | Every palette's four ink tiers are measured against its own shell in the validator (4.5:1 for body tiers, 3:1 for the faint tier). One consistent `:focus-visible` ring, themed scrollbars, and a `prefers-reduced-motion` block. |

## Requirements

- Windows Steam desktop client with Millennium installed.
- No JavaScript injection, no WebGL, no GPU feature and no network access.
- Tested against Millennium **3.6.3**, Steam CEF **Chromium 126**, Windows 10
  22H2 (10.0.19045), 2164 × 873 CSS px at device-pixel-ratio 1.59.

## Install

1. Close Steam.
2. Copy the `Smartos` folder into
   `<Steam install>/millennium/themes/Smartos` so that `skin.json` sits directly
   inside that folder.
3. Start Steam, open Millennium settings → Themes, select **Smartos**.
4. Pick a palette, material and density in the theme's settings tabs
   (`Appearance`, `Layout`).

If Millennium has reverted `themes.activeTheme` after a restart (observed once in
testing, see the audit report), close Steam, set the key back to `Smartos` in
`<Steam install>/millennium/config/config.json`, then start Steam again. The
installer writes the key while Steam is closed; Millennium can overwrite it while
exiting.

Do **not** copy `_source/` into Steam. It holds the unmodified Wallpaper Engine
source archive and is study material only.

### Upgrading from Bioluminescent 1.0.0

The character of the theme changed: the 3D scene is gone and the condition names
are new. From this repository, run:

```powershell
python _tools\smartos\install.py --retire-old
```

That installs Smartos, moves the old installed folder to
`_archive/2026-11-19/installed-Bioluminescent`, and migrates Millennium's stored
condition key. Materials map as follows; the old `Bioluminescence`,
`Ambient motion` and `Atmosphere` conditions are dropped because nothing renders
them any more.

| Old material | New material |
|---|---|
| `Abyss glass` | `Obsidian` |
| `Aero glass` | `Frost` |
| `Caustic` | `Prism` |
| `Nacre` | `Nacre` |
| `Dense` | `Dense` |

A manual install cannot migrate the config; choose the three options once in
Millennium settings. Your Harmony+ and Daft Punk themes and their presets are not
touched either way.

## Rollback

- Switch to another theme (for example `Harmony+` or `Daft Punk`) in Millennium
  settings, **or**
- delete `<Steam install>/millennium/themes/Smartos` and restart Steam.

For a full revert to the pre-2.0.0 state, replace `Smartos/` with
`_archive/2026-11-19/pre-smartos/Bioluminescent/`, restore
`_archive/2026-11-19/pre-smartos/config.json`, and move
`_archive/2026-11-19/installed-Bioluminescent` back to
`<Steam install>/millennium/themes/Bioluminescent`. No Steam file outside the
Millennium themes folder was modified.

## Options

| Condition | Values | Effect |
|---|---|---|
| `Palette` | `Violet abyss` (default) / `Graphite` / `Cobalt amber` | Hue and ink tokens: shell gradients, accent, rim, glow and the four text tiers. |
| `Material` | `Obsidian` (default) / `Frost` / `Nacre` / `Prism` / `Mercury` / `Dense` | Glass fill, blur, rim, top sheen, halo and the frame band's paint. `Dense` sets `backdrop-filter: none`; `Frost` keeps the strongest blur. |
| `Density` | `Comfortable` (default) / `Compact` | Vertical rhythm only: navigation padding, row padding, shelf gap, heading margin. |

Every value loads a real local stylesheet from `options/`. The validator proves
that palettes never set glass tokens and materials never set palette or density
tokens, so the three conditions compose instead of overwriting each other.

## Window frame and native materials

- The visible frame is Steam's own DOM inside CEF, not a native caption. Smartos
  styles it instead of drawing a fixed fake titlebar, so drag/snap/hit behaviour
  is untouched. No control is hidden, reordered or made unreachable.
- **Native Windows Mica/Acrylic are not available to a Millennium theme on this
  machine, and the theme does not claim them.** Measured on Windows 10 22H2
  (10.0.19045): `DwmGetWindowAttribute(DWMWA_SYSTEMBACKDROP_TYPE)` returns
  `0x80070057` (E_INVALIDARG); `SetWindowCompositionAttribute` with
  `ACCENT_ENABLE_ACRYLICBLURBEHIND` (tint `#00021c` at 80%) and
  `ACCENT_ENABLE_BLURBEHIND` return 1 but change **0 pixels**, because Steam's
  CEF surface is opaque. The window is `SDL_app`, style `0x95CF0000` (WS_POPUP),
  `layered=False`, so desktop see-through is also out of reach. Those
  measurements were taken for 1.0.0 and were not re-run for 2.0.0; the windowing
  model did not change.
- What the theme delivers is **CSS glass inside an opaque window**: layered
  tints, rims and specular highlights, with `backdrop-filter` on the few large
  surfaces named in `libraryroot.custom.css`. `Dense` removes it entirely.

## Structure

```
Smartos/
├── skin.json                     17 CSS-only patches, 3 conditions, local preview art
├── libraryroot.custom.css        main shell, depth field, Library, menus, dialogs
├── friends.custom.css            Friends list and detached chat
├── bigpicture.custom.css         Big Picture / Quick Access / MainMenu
├── webkit.css                    Store and Community browser views (conservative)
├── themes/smartos-base.css       palette defaults, glass/frame/type/density tokens
├── options/                      3 palettes + 6 materials + 2 densities (knobs only)
├── assets/                       2 preview SVGs, the Tektur woff2 and its OFL licence
├── docs/                         design research, source mapping, audit, validation
├── tools/validate_theme.py       687 static checks
└── _source/                      unmodified originals + SHA-256 manifest (never installed)
```

The theme installs as **27 files**. `_source/`, reference images, the archival
ZIPs and the test tooling under `_tools/` are not part of the theme and are not
copied into Steam.

## Credits and provenance

- The theme's CSS and preview artwork are original work written for this project.
- **Tektur** is © 2023 The Tektur Project Authors, licensed under the SIL Open
  Font License 1.1. The latin variable subset ships at
  `assets/fonts/Tektur-latin-var.woff2` and the licence text at
  `assets/fonts/OFL-Tektur.txt`; the font is not modified.
- The supplied Wallpaper Engine wallpaper was read as source material only. Its
  `project.json`, `index.html` and `medusas3d.js` are preserved byte-identical in
  `_source/` with a SHA-256 manifest, and are **not** shipped or installed. The
  theme contains no derivative of `medusas3d.js`, because no redistribution
  permission exists for the wallpaper author's application code.
- No Wallpaper Engine author name, donation link or workshop URL is reproduced in
  the theme or this repository.

## Known limitations

- **Native window materials are not available.** The glass is CSS, not DWM. See
  the measurements above.
- The scene is gone by design. This release has no animated background, no
  pointer-reactive light and no ambient motion; `prefers-reduced-motion` therefore
  changes nothing visible beyond removing the short hover transitions.
- Steam's generated class hashes change between builds. The theme matches stable
  tokens (`.Showcase`, `.TopBar`, `.DialogDropDown`, attribute selectors) rather
  than hashes, but a future Steam redesign can still break a selector.
- Big Picture, Settings, the notifications menu, the Friends list, detached chat,
  the Steam root menu and Store/Community browsing **were** visually verified in
  this release (see the validation report). Quick Access, the Big Picture main
  menu and notification toasts could not be: they are Chromium
  `browserviewpopup` targets that receive no Millennium CSS in v3.6.3, so they keep
  Steam's own dark palette. The stylesheet still carries correct selectors for
  hosts that do inject there.
- Only one display configuration was tested: 2164 × 873 CSS px at DPR 1.59.
  Other resolutions, multi-monitor setups and other Windows versions are NOT RUN.
- Theme CSS is not hot-reloaded by Millennium; restart Steam after changing files.

## Licence

The theme code and artwork in this repository are provided by `shambrain`. No
licence file is included yet because ownership of the derived material is still
being settled; treat the repository as source-available until a `LICENSE` file is
added. The bundled font keeps its own SIL OFL 1.1 licence.
