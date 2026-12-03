# Audit report

Date: 2026-11-19 · Theme: **Smartos 2.0.0** · Author: `shambrain`

This report covers the 2.0.0 rebuild that replaced Bioluminescent 1.0.0. Claims
are labelled **VERIFIED** (measured or commanded in this workspace), **INFERRED**
(reasoned from evidence but not directly measured) or **UNKNOWN** (no evidence).

## 1. Starting state

| Item | Evidence | Status |
|---|---|---|
| Two existing skins, Harmony+ and Daft Punk | `Harmony+/`, `DaftPunk-Millennium/`, `HarmonyPlus-Plugin/` present; folder mtimes 2026-11-02 and 2026-10-31, unchanged during this work | VERIFIED |
| Bioluminescent 1.0.0 installed and active | Millennium config key `themes.conditions.Bioluminescent`; installed folder in `.../millennium/themes/` | VERIFIED |
| Full rollback snapshot | `_archive/2026-11-19/pre-smartos/` contains the old theme folder, `tools-bioluminescent/` and `config.json` | VERIFIED |
| Wallpaper Engine source preserved | `_source/project.json` `bd6b91cd…`, `index.html` `3af29f09…`, `medusas3d.js` `63c9462b…`; `tools/validate_theme.py` re-hashes all three on every run | VERIFIED |

## 2. What changed in 2.0.0, and why

### 2.1 The 3D scene was removed entirely

The 1.0.0 build injected a WebGL 2 canvas behind Steam's UI, with a per-frame
render loop, animated geometry, pointer-reactive light and a particle field. That
was the most expensive thing the theme did and the first suspect for reported
stutter while scrolling.

2.0.0 deletes the whole layer: no `js/` directory, no `TargetJs`, no canvas, no
scene option sheet, no scene token and no art asset request. The validator walks
every shipped stylesheet and fails on a `canvas`/`video` selector, a scene token,
a `--keyframes` block or any of the removed asset paths.

**VERIFIED in the live client:** `document.querySelectorAll('canvas').length` is
`0` on the main Steam target, and `document.fonts.check('16px Tektur')` is `true`
while the Library renders. The replacement is one static multi-stop background
painted on `body.DesktopUI` (section 1 of `libraryroot.custom.css`).

**INFERRED:** removing a per-frame composited full-window layer removes its
continuous paint and GPU work. No frame-time benchmark was captured before and
after, so no FPS number is claimed.

### 2.2 Full rename

| Surface | Before | After |
|---|---|---|
| Theme folder and manifest name | `Bioluminescent` | `Smartos` |
| CSS custom properties | `--bio-*` | `--smart-*` (526 replacements) |
| Install tooling | `_tools/bioluminescent/` | `_tools/smartos/` |
| Installed path | `.../themes/Bioluminescent` | `.../themes/Smartos` |
| Config key | `themes.conditions.Bioluminescent` | `themes.conditions.Smartos` |
| Release archive | `Bioluminescent-1.0.0.zip` | `Smartos-2.0.0.zip` |

**VERIFIED:** no `--bio-` token and no `Bioluminescent` name survives in shipped
CSS; the validator asserts this on every run. The old release archive and the
unused `current.svg` motif were moved to `_archive/2026-11-19/references/`.

### 2.3 Material system rebuilt

Every material is now **one fixed-height sheen over one uniform palette tint**.
The 1.0.0 sheet ramped a dark gradient down the full element height, which reads
correctly on a 200 px panel and incorrectly on a 1400 px shelf: the top of the
shelf stays translucent and the panel looks like a bright slab.

- Six materials share the same construction and differ in sheen, lobe geometry,
  blur, rim and halo: `Obsidian`, `Frost`, `Nacre`, `Prism`, `Mercury`, `Dense`.
- Each material file ends its `--smart-glass-bg` in a flat colour layer. The
  validator checks this for the base sheet and all six materials.
- `Nacre` and `Prism` use **fixed pixel** spectral lobes, not percentages, so the
  signature cannot stretch down a tall shelf.
- `Dense` sets `--smart-glass-filter: none`; `Frost` keeps the strongest blur.
- Palette sheets own hue and ink; material sheets own glass and frame; neither is
  allowed to declare the other's tokens. **VERIFIED** by 3 × 6 × 2 combinatorial
  token checks in the validator.

**Live before/after (VERIFIED):** the first live 2.0.0 build rendered the "My
games" shelf as a bright lavender slab. Measuring the paint chain showed both
`.ShowcaseOuter` and its child `.Showcase` carried the translucent fill, and the
fill ramped with height. After clearing the inner surface and flattening the
fill, the same shelf measured `rgba(21, 27, 88, 0.82)` at the top and bottom, and
the inner `.Showcase` measured `background-image: none`.

### 2.4 Window frame and controls

The frame is Steam's own DOM, painted from material tokens. **VERIFIED live:**
the `.TopBar` carries `var(--smart-frame-bg)`, the `.WindowControls` container is
a `999px` capsule, the account block is a separate capsule, and every window
button keeps its own hit area. The validator fails if the frame block introduces
`position: fixed` (a fake titlebar) or `display: none` (a hidden control).

**Defect fixed:** the 1.0.0 "luminous orb" painted a radial gradient on
`.SteamButton` and set `svg.Logo { opacity: 0 }`. On the live client it covered
the wordmark. The button is now transparent, the hover paint belongs to the
theme, and the live logo measures `opacity: 1`.

### 2.5 Arrangement and density

- The library footer is an **inset capsule** inside Steam's 51 px
  `.BottomBarContainer` (container padding `0 14px 10px`, bar radius `14px`).
  It stays in flow, so it cannot cover a shelf or the scrollbar; the validator
  rejects `position: fixed` on it.
- The library sort control is a `.DialogDropDown` button, not a native `<select>`.
  It previously escaped the shared field recipe and rendered as a white pill; it
  now uses the same surface and ink tokens as every other field.
- `Density` is real: four declared variables are consumed by four rules
  (`.SuperNavMenu .MenuButton`, `.GameListEntryContainer`,
  `.LibraryHome .Showcase`, `.ShowcaseHeader`). **VERIFIED live:**

| Measurement | Comfortable | Compact |
|---|---|---|
| Navigation pill height | 41 px | 35 px |
| Game row vertical padding | 5 px | 2 px |
| Section-heading margin | 12 px | 6 px |

### 2.6 Type

Tektur ships locally (12,148 bytes, variable woff2, SIL OFL 1.1 text beside it).
**VERIFIED live:** `fontLoaded: true`, the section heading computes
`Tektur, "Motiva Sans", "Segoe UI", sans-serif`, and body copy stays on
`"Motiva Sans"`. The validator rejects any remote font service and any `url()`
in `themes/`, which is not URL-rooted.

## 3. Defects found and fixed during 2.0.0 live testing

| # | Symptom | Cause | Fix | Evidence |
|---|---|---|---|---|
| 1 | Tall shelf rendered as a bright lavender slab | Nested `.ShowcaseOuter > .Showcase` both painted the translucent fill, and the fill ramped with element height | Inner surface cleared; every material's fill flattened to a fixed sheen plus one tint | Live: inner `background-image: none`; shelf top and bottom sampled the same colour |
| 2 | Steam logo covered | `.SteamButton` radial gradient painted behind the glyph and wordmark; `svg.Logo` set to `opacity: 0` | Button transparent, logo untouched, hover paint retained | Live: `logoOpacity: 1` |
| 3 | Sort control was a white pill | `.DialogDropDown` is a button, not a native select, so the shared field rule missed it | Explicit field styling scoped to `.LibraryHome` | Live DOM before/after; validator asserts the selector |
| 4 | `Density` changed nothing | Four variables were declared but never read by a rule | One consuming rule per variable | Live: 41/5/12 px vs 35/2/6 px |
| 5 | Nacre and Prism read too close to Obsidian | Fixed lobes were low-alpha at the top of a shelf | Lobes raised to 0.20/0.14 (Nacre) and 0.24/0.19 (Prism), still fixed-size | Live screenshots; see validation report |
| 6 | Friends list showed no window water | `.friendlistListContainer` painted an opaque charcoal radial gradient `!important` above the themed root | Container cleared to transparent | Live: list `rgba(0, 0, 0, 0)`, water visible |
| 7 | Friends/Group Chat section bands unthemed | Steam's `#434953` slab; 11 px label measured ~3.3:1 | Bands repainted from palette tokens; active tab accent fill + inset rim | Live computed paint; `smartos-friends-fixed.png` |
| 8 | Chat history flat charcoal | `.chatWindow` / `.chatDialogs` opaque gradients | Both cleared | Live: both `rgba(0, 0, 0, 0)`; `smartos-chat-fixed2.png` |
| 9 | Chat action icons grey on accent | SVG `path` fill `#898989` (~2.6:1); CSS `color` had no effect | `fill`/`color` set to `--smart-ink`; grey strip cleared | Live: fill `rgb(245, 245, 247)` |
| 10 | Menu panel Steam grey | `.contextMenuContents` painted `rgb(61, 68, 80)` over the themed panel | Contents layer cleared | Live: contents transparent; `smartos-steam-menu-fixed.png` |
| 11 | "What's New" heading stayed on Motiva | `.HeaderPageControls .Name` is a second shelf-heading variant; it measured Motiva 16 px / 400 while `.ShowcaseHeader` was Tektur 600 | Added to the display-font selector list | Live computed font after restart |
| 12 | Notification cards were Steam grey slabs | `.StandardTemplateDesktop` painted `rgb(50, 54, 64)` and `.PinnedTemplateDesktop` / `.AllNotificationsButton` painted `rgb(61, 68, 80)` inside a themed panel | All repainted from palette tokens; unread and pinned distinguished by tint and an inset rim, not hue | Live: card `rgba(89, 80, 157, 0.24)`, pinned `0.16`, button `rgba(21, 27, 88, 0.68)`; `smartos-notifications-fixed.png` |
| 13 | Settings window was fully vanilla | Steam paints `#2a2d34` page list and `#171d25` content over the water, plus a grey radial wash | Page list tinted with a token divider, content and transition cleared, active item accent + inset rim, title bar ink-muted | Live: column `rgba(38, 45, 138, 0.22)`, content transparent, active `rgba(89, 80, 157, 0.28)`; `smartos-settings-themed.png` |
| 14 | Big Picture sheet was dead | `bigpicture.custom.css` targeted the older `.gamepadui_*` names; the live build uses `BasicUI`, `BasicHome`, `BackgroundGlass`, `DrawBackground`, `GreyBackground`, `BasicFooter` | Rewritten against the measured classes | Live: `.BasicUI` `rgb(0, 2, 28)` + radial, `.BasicHome` `none`, glass `rgba(2, 4, 26, 0.25)`; `smartos-bigpicture-fixed.png` |
| 15 | Quick Access, main menu and toasts kept native colour | These are `browserviewpopup` targets; their measured stylesheet list contains no Millennium sheet, not even `.*` | Correct selectors retained for hosts that inject; limitation documented instead of claimed | Live: three targets listed only `library.css`, `sp.css`, `gamerecording.css` |

## 4. Native Windows materials — measured, not assumed

Recorded 2026-11-15 on Windows 10 22H2 (10.0.19045), **not re-run for 2.0.0**;
the windowing model did not change.

- `DwmGetWindowAttribute(DWMWA_SYSTEMBACKDROP_TYPE)` → `0x80070057`
  (`E_INVALIDARG`).
- `SetWindowCompositionAttribute` with `ACCENT_ENABLE_ACRYLICBLURBEHIND`
  (tint `#00021c`, 80%) and `ACCENT_ENABLE_BLURBEHIND` return `1`, but desktop
  before/after captures are byte-identical and the changed bounding box is
  `None`: **0 pixels changed**, because Steam's CEF surface is opaque.
- Window class `SDL_app`, style `0x95CF0000` (WS_POPUP), `layered=False`.

Consequence: the theme implements CSS translucency only and says so in
`README.md`, `docs/DESIGN_RESEARCH.md` and `skin.json`. No Mica, Acrylic or
desktop-see-through claim is made anywhere. **VERIFIED.**

## 5. Licence and provenance boundary

- `_source/project.json`, `_source/index.html` and `_source/medusas3d.js` are
  byte-identical to the supplied archive and are listed in
  `_source/SHA256SUMS.txt`. `_source/` is excluded from the install whitelist and
  from the package whitelist, and the packager fails if any of the three names
  appears in the archive.
- `medusas3d.js` contains Three.js r175 (MIT) **plus** the wallpaper author's
  application code, for which no redistribution permission exists. 2.0.0 ships
  no derivative, no minified copy and no excerpt of it. **VERIFIED** by file
  inventory: the theme contains no `.js` file at all.
- No wallpaper author name, donation link or workshop URL is reproduced.
- Tektur is SIL OFL 1.1 and unmodified; the licence text ships beside the font.
- Theme code and artwork are source-available only; no `LICENSE` file is
  included. **VERIFIED** (file inventory).

## 6. Preservation

| Requirement | Evidence | Status |
|---|---|---|
| Harmony+ kept as a separate skin | Folder and its plugin folder untouched; mtime unchanged | VERIFIED |
| Daft Punk kept as a separate skin | Folder untouched; mtime unchanged | VERIFIED |
| Existing Millennium settings preserved | `install.py` loads `config.json`, writes only `themes.activeTheme` and `themes.conditions.Smartos`; all other keys are carried through unchanged | VERIFIED by implementation and by the migrated config |
| Source assets preserved | `_source/` hashes; reference files moved to `_archive/2026-11-19/references/` | VERIFIED |
| Rollback available | `_archive/2026-11-19/pre-smartos/` snapshot and the retired installed folder | VERIFIED |

## 7. Risks

1. **Steam DOM drift.** Generated class hashes change between client builds. The
   theme matches stable tokens and attribute selectors, but a future redesign can
   still break a surface. This is the highest ongoing maintenance risk.
2. **`backdrop-filter` cost.** Blur is limited to named large surfaces. On a slow
   GPU, `Dense` removes it entirely; this is the supported mitigation, not a
   measured frame-time guarantee.
3. **Single tested display configuration.** 2164 × 873 CSS px at DPR 1.59 only.
   Layout at other scales is **UNKNOWN** live.
4. **Font availability.** The bundled woff2 is local, but font rendering differs
   by display scaling; only one scale was inspected.
5. **Docs drift.** Counts (17 patches, 3 conditions, 687 checks) are asserted by
   the validator where possible; prose counts can go stale if files change
   without a doc update.
6. **`activeTheme` can be clobbered on restart.** One install → start cycle left
   `themes.activeTheme` at `HarmonyPlus` although the installer had written
   `Smartos`; Millennium rewrote its config while exiting. Write the value with
   Steam fully closed and verify it after the client starts (the README install
   section now says this).
7. **Popup surfaces outside the patch system.** Quick Access, the Big Picture main
   menu and notification toasts are `browserviewpopup` targets with no Millennium
   CSS, so they cannot be themed by this or any theme sheet in 3.6.3.

## 8. Evidence index

- `Smartos/tools/validate_theme.py` — 687 static checks.
- `_archive/2026-11-19/screenshots/` — live captures, contact sheets, `sweep.json`.
- `_archive/2026-11-19/sweep.py` — restarts Steam per condition and records measurements.
- `_archive/2026-11-19/pre-smartos/` — rollback snapshot.
- `_archive/2026-11-19/references/` — retired artifacts and their provenance.
- `docs/VALIDATION_REPORT.md` — exact commands, measurements and NOT RUN list.
