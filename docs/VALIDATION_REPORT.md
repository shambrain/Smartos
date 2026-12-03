# Validation report

Date: 2026-11-19 · Theme: **Smartos 2.0.0** · Author: `shambrain`

Every result below was produced in this workspace. **Static checks are separated
from live Steam/CEF checks.** Anything that was not run is listed as **NOT RUN**;
nothing is reported as passing without a command or measurement behind it.

## 1. Static validation

```powershell
python Smartos\tools\validate_theme.py
```

**VERIFIED — exit code 0:**

```
checks: 687 total, 687 passed, 0 failed, 0 warnings

RESULT: PASS (static checks only - live Steam/CEF behaviour is NOT tested by this script)
```

What the 687 checks prove:

| Area | Checks |
|---|---|
| Manifest | `skin.json` parses; name `Smartos`, author `shambrain`, version `2.0.0`; local preview art parses as XML; exactly one patch strategy. |
| Patches | 17 patches; every regex compiles; every target exists; every patch is CSS-only; no `TargetJs`; no `.js` file and no `js/` directory anywhere in the theme. |
| Conditions | Exactly 3 (`Palette`, `Material`, `Density`); exact value sets; defaults present; every value sheet exists. |
| Composition | Palettes declare all hue/ink tokens and no glass/density tokens; materials declare all glass/frame tokens and no palette/density tokens; all 6 materials end their glass fill in a flat layer; `Dense` removes blur; `Frost` keeps a real blur. |
| Density | Four variables declared and each consumed by a rule; both sheets set all four; every Compact value is smaller than Comfortable. |
| Frame | `.TopBar`, `.WindowControls`, `.windowControlButton`, `.closeButton` styled; frame paints from material tokens; no `position: fixed` fake titlebar; no `display: none` on a control; Steam logo not hidden; window controls in a capsule; footer is an in-flow capsule; nested showcase painted once. |
| No scene | No `canvas`/`video` selector, no scene token, no `@keyframes`, no removed asset path, no legacy `--bio-` token or `Bioluminescent` name in shipped CSS. |
| Assets | The only `url()` in the shipped theme is the bundled font; every `url()` resolves; no remote or protocol-relative request; no `@import`; SVGs parse and contain no script, event handler or remote reference. |
| Type | Bundled woff2 and OFL text exist; `@font-face` lives in the URL-rooted sheet; `font-display: swap`; fallback stack includes Motiva Sans and Segoe UI. |
| Contrast | For every palette, the four ink tiers are computed against that palette's `--smart-bg-deep`; body tiers require ≥ 4.5:1, faint ≥ 3:1. All pass. |
| Preservation | `_source/` SHA-256 manifest matches all three originals; no shipped sheet or manifest references `_source`. |
| Inventory | Exactly 1 base sheet, 11 option sheets and 2 preview SVGs; every shipped stylesheet is referenced; `docs/SOURCE_MAPPING.md` has 99 rows numbered 1–99 and covers every source property. |

Limits: this script does not start Steam, does not measure paint time, and cannot
prove that a Steam selector still matches the live DOM. That is what section 3 is
for.

## 2. Package validation

```powershell
python _tools\smartos\package.py
```

**VERIFIED — pipeline re-run after the final documentation edits:**

```
package: dist/Smartos-2.0.0.zip
  files  : 27
  extract: 27 files, 1 url() references resolved
  verify : all 27 files byte-identical after extraction

RESULT: PASS
```

The packager:

1. packages an explicit whitelist (6 root files + `themes/` + `options/` +
   `assets/` + `docs/` + `tools/`), never `_source/`, reference images or ZIPs;
2. extracts the archive to a fresh temporary folder and re-checks every manifest
   target and every relative `url()`;
3. fails on `medusas3d.js`, `index.html`, `project.json`, images, archives or
   other banned binaries;
4. compares SHA-256 for every file before and after extraction.

The exact byte size and SHA-256 are printed by the final build and quoted in the
delivery message, because embedding them here would change the archive that
contains this file. A separate delivery check compared the archive, the
`Smartos/` source tree and the installed folder entry by entry: 27 / 27 files,
no missing, no extras, no content mismatch.

## 2.1 Repeat-install safety — VERIFIED

`install.py` merges the old preset key with `setdefault`, so a second run keeps
whatever the user has since chosen in Millennium's settings. It now reports a
migration only when it actually applies values, and otherwise prints
`old key : themes.conditions.Bioluminescent kept; Smartos values win`.

## 3. Live Steam/CEF checks

Environment: Windows 10 22H2 (10.0.19045), Millennium **3.6.3**, Steam CEF
**Chromium 126**, 2164 × 873 CSS px at device-pixel-ratio 1.59 (screenshots are
3441 × 1389). Steam was fully restarted for every condition; the theme's CSS is
not hot-reloaded.

### 3.1 Activation and default state — VERIFIED

Installed with `python _tools\smartos\install.py --retire-old`, then
`Palette = Violet abyss`, `Material = Obsidian`, `Density = Comfortable`.

| Measurement | Value |
|---|---|
| Canvas elements in the main target | `0` |
| Steam logo opacity | `1` |
| Tektur available | `document.fonts.check('16px Tektur')` → `true` |
| Section-heading font | `Tektur, "Motiva Sans", "Segoe UI", sans-serif` |
| Material filter | `blur(10px) saturate(120%)` (Obsidian) |
| Palette base | `#00021c` (Violet abyss) |
| Navigation pill height | 41 px |
| Game-row vertical padding | 5 px |
| Section-heading margin-bottom | 12 px |
| Footer radius | 14 px |
| Footer container padding | `0px 14px 10px` |
| Inner `.Showcase` background | `none` |
| Sort control background / ink | `rgba(2, 4, 10, 0.45)` / `rgb(245, 245, 247)` |

Evidence: `_archive/2026-11-19/screenshots/smartos-final-default.png`.

### 3.2 Every condition loads end to end — VERIFIED

Each row below was applied through Millennium's own config and a full Steam
restart, then measured in the live client.

| # | Palette | Material | Density | Filter measured | Row / nav / heading | Canvas |
|---:|---|---|---|---|---|---|
| 1 | Violet abyss | Obsidian | Comfortable | `blur(10px) saturate(120%)` | 5 px / 41 px / 12 px | 0 |
| 2 | Violet abyss | Frost | Comfortable | `blur(18px) saturate(150%) brightness(1.03)` | 5 / 41 / 12 | 0 |
| 3 | Violet abyss | Nacre | Comfortable | `blur(15px) saturate(160%) hue-rotate(-4deg)` | 5 / 41 / 12 | 0 |
| 4 | Violet abyss | Prism | Comfortable | `blur(10px) saturate(145%)` | 5 / 41 / 12 | 0 |
| 5 | Violet abyss | Mercury | Comfortable | `blur(12px) saturate(105%) contrast(1.06)` | 5 / 41 / 12 | 0 |
| 6 | Violet abyss | Dense | Comfortable | `none` | 5 / 41 / 12 | 0 |
| 7 | Graphite | Obsidian | Comfortable | `blur(10px) saturate(120%)` | 5 / 41 / 12 | 0 |
| 8 | Cobalt amber | Obsidian | Comfortable | `blur(10px) saturate(120%)` | 5 / 41 / 12 | 0 |
| 9 | Violet abyss | Obsidian | Compact | `blur(10px) saturate(120%)` | 2 / 35 / 6 | 0 |

Palette bases measured `#00021c` (Violet abyss), `#08090b` (Graphite) and
`#030d22` (Cobalt amber), matching the palette sheets. Evidence:
`_archive/2026-11-19/screenshots/sweep.json` plus one PNG per row.

**Scope of the live matrix:** all six materials were tested against Violet abyss;
Graphite and Cobalt amber were tested with Obsidian; Compact was tested with
Obsidian/Violet. The remaining cross-combinations are proven statically (token
independence), **not** loaded live.

### 3.3 Material signatures — VERIFIED visually

- `Nacre`: fixed cyan/pink lobes visible along the top edge of a tall shelf; the
  body stays uniform. Re-tested after raising the lobe alphas to 0.20/0.14.
- `Prism`: fixed blue/violet lobes plus the 2 px cut-glass hatch, and a conic
  sweep in the top bar. Re-tested after raising the lobes to 0.24/0.19.
- `Dense`: blur measured `none`; panels near-opaque.
- `Frost`: strongest measured blur; brightest top sweep.
- `Mercury`: machined sweep with no hue of its own.
- Every material: tall shelf top and bottom share one flat colour layer; the
  nested `.Showcase` measures `background-image: none`, so alpha cannot double.

Contact sheets: `_archive/2026-11-19/screenshots/contact-materials.png` and
`contact-palettes-density.png`.

### 3.4 Defects found during validation and fixed

| Defect | Evidence | Fix |
|---|---|---|
| Tall shelf painted as a bright slab | Live screenshot + computed paint chain | Inner showcase cleared; all material fills flattened |
| Steam logo covered | Live screenshot; `svg.Logo` opacity 0 | Logo restored; button transparent, hover paint retained |
| Sort control was a white Steam pill | Live computed style | `.LibraryHome .DialogDropDown` themed |
| `Density` was inert | Live: identical geometry in both modes | Four consuming rules; measured 41/35, 5/2, 12/6 |
| Nacre/Prism too close to Obsidian | Contact sheet review | Fixed spectral lobes strengthened |
| Upgrade left a removed asset installed | Installed tree still had `assets/motifs/current.svg` | `install.py` now prunes files absent from the source (and reports them) |
| Friends list hid the window water | Steam's `.friendlistListContainer` paints an opaque `rgb(33, 35, 41)` radial gradient `!important` over `.popup_chat_frame` | Container cleared to `transparent` |
| Friends/Group Chat bands were unthemed grey | `.friendTab`, `.friendsListSectionTitle`, `.chatSectionTitle` measured `rgb(67, 73, 83)` with an 11 px label at ~3.3:1 | Bands repainted from `--smart-tint-rgb`; active tab gets accent fill plus an inset rim; label inherits `--smart-ink` |
| Chat history was flat charcoal | `.chatWindow` and `.chatDialogs` carry opaque Steam gradients above the themed root | Both cleared; `.popup_chat_frame` supplies the paint |
| Chat action icons were grey on accent | SVG `path` fill measured `#898989` (~2.6:1) on the accent buttons; `color` did not affect it | `fill`/`color` set to `var(--smart-ink)`; grey `.chatEntryActions` strip cleared |
| Menu panel was Steam grey | `.contextMenuContents` painted `rgb(61, 68, 80)` over the themed `.contextMenu` | `.contextMenuContents` and `.menuContents` cleared |
| "What's New" shelf heading stayed Motiva | Live: `.HeaderPageControls .Name` measured Motiva Sans 16 px / 400 while every `.ShowcaseHeader` measured Tektur 600 | Selector added to the display-font list |

### 3.5 Final shipped-build smoke test — VERIFIED

After the last install, Steam was started on the exact files in
`dist/Smartos-2.0.0.zip` and the Library measured again: `canvas: 0`,
`logoOpacity: 1`, `fontLoaded: true`, heading font
`Tektur, "Motiva Sans", "Segoe UI", sans-serif`, filter
`blur(10px) saturate(120%)`, palette `#00021c`, row / nav / heading
`5 px / 41 px / 12 px` (row padding / nav pill height / heading margin-bottom), footer radius `14 px` with padding
`0px 14px 10px`, inner `.Showcase` `none`, sort background
`rgba(2, 4, 10, 0.45)`. Screenshot: `smartos-shipped-final.png`.

Only secondary surfaces changed between the 9-row matrix and this build (the
friends/chat/menu fixes in 3.4, then the notifications, Settings and Big Picture
work in 3.6–3.7). No option sheet (`options/*.css`) and none of the measured
tokens (`--smart-glass-filter`, palette bases, density values) was touched, so
every value in the matrix still describes the shipped build. Source, installed
folder and archive are compared byte for byte by
`_archive/2026-11-19/verify_delivery.py` (see section 2).

### 3.6 Friends, chat and menus — VERIFIED visually

Each surface below was opened in the running client after the fixes in 3.4, with
the default condition (Violet abyss / Obsidian / Comfortable), measured with
`cdp_probe.py eval` and captured.

| Surface | Measured | Screenshot |
|---|---|---|
| Friends list | `.friendlistListContainer` `rgba(0, 0, 0, 0)` / `none`; window root `#00021c` plus the radial water; `.friendTab` `rgba(89, 80, 157, 0.28)` with inset rim; section labels `rgb(154, 154, 171)` on `rgba(38, 45, 138, 0.35)` | `smartos-friends-fixed.png` |
| Detached chat | `.chatWindow` and `.chatDialogs` `rgba(0, 0, 0, 0)`; history water visible; action-icon `path` fill `rgb(245, 245, 247)`; entry field `rgba(38, 45, 138, 0.34)` | `smartos-chat-fixed2.png` |
| Steam root menu | `.contextMenu` `rgba(4, 6, 14, 0.94)`; `.contextMenuContents` `rgba(0, 0, 0, 0)`; menu ink `rgb(207, 207, 219)` | `smartos-steam-menu-fixed.png` |
| Account menu | `.contextMenu` `rgba(4, 6, 14, 0.94)`; contents transparent; item ink `rgb(207, 207, 219)`, 33 px rows | `smartos-account-menu.png` |
| Notifications menu | `.StandardTemplateDesktop` `rgba(89, 80, 157, 0.24)`; `.PinnedTemplateDesktop` `rgba(89, 80, 157, 0.16)`; `.AllNotificationsButton` `rgba(21, 27, 88, 0.68)` with ink `rgb(245, 245, 247)`; header border `rgba(178, 178, 199, 0.14)` | `smartos-notifications-fixed.png` |

### 3.7 Settings, Store, Community and Big Picture — VERIFIED visually

| Surface | Measured | Screenshot |
|---|---|---|
| Settings window | Body/water `rgb(0, 2, 28)`; page-list column `rgba(38, 45, 138, 0.22)` with a `rgba(178, 178, 199, 0.14)` divider; `.DialogContent` and `.DialogContentTransition` transparent; title `rgb(245, 245, 247)`; active page item `rgba(89, 80, 157, 0.28)` with an inset rim; `.SettingsTitleBar` ink `rgb(154, 154, 171)` | `smartos-settings-themed.png` |
| Store (`Welcome to Steam` target) | `rgb(0, 2, 28)` body, ink `rgb(207, 207, 219)`, 10,099 characters rendered, 5,630 px scroll height | `smartos-store-content.png` |
| Community (`Steam Community` target) | `rgb(0, 2, 28)` body, ink `rgb(207, 207, 219)`, 5,211 characters rendered, 10,644 px scroll height | `smartos-community.png` |
| Big Picture | `.BasicUI` `rgb(0, 2, 28)` plus the violet radial water; `.BasicHome` `background-image: none` (Steam's opaque near-black radial removed); `.BackgroundGlass` / `.DrawBackground` `rgba(2, 4, 26, 0.25)`; `.GreyBackground` `rgba(6, 9, 38, 0.9)`; `.BasicFooter` `rgba(6, 9, 38, 0.92)`; violet 3 px focus ring on the selected capsule | `smartos-bigpicture-fixed.png` |

**Big Picture selector rewrite.** The 2.0.0 sheet still targeted the older
`.gamepadui_*` names and was dead in this client. It now targets the live stable
classes (`BasicUI`, `BasicHome`, `BackgroundGlass`, `DrawBackground`,
`GreyBackground`, `BasicFooter`, `gpfocus` / `FocusRingRoot`), verified by computed
style after install.

**Quick Access, main menu and notification toasts are not themeable in this
host.** All three are Chromium `browserviewpopup` targets. Measured stylesheet
lists contain only Steam's own `library.css`, `sp.css`, `gamerecording.css` (and
`virtualkeyboard.css` for toasts): no Millennium sheet at all, not even the
`.*` base. Their correct selectors remain in `bigpicture.custom.css` for hosts
that do inject there, but Millennium 3.6.3 cannot apply them. This is a framework
limitation, recorded rather than claimed as themed.

**Condition config can be clobbered on restart.** After one `install.py
--no-restart` → `runtime.ps1 start` cycle, `themes.activeTheme` had reverted to
`HarmonyPlus` even though `install.py` printed `activeTheme -> Smartos`. Writing
`activeTheme` while Steam was fully closed and starting immediately after held
`Smartos`. Verify `themes.activeTheme` after any restart (see README).

## 4. NOT RUN

The following are **not** verified and must not be read as passing:

1. Quick Access, the Big Picture main menu and notification toast popups. These
   are `browserviewpopup` targets that receive no Millennium CSS in 3.6.3
   (measured in 3.7), so they keep Steam's native dark palette. The selectors for
   them exist but could not be exercised.
2. The checkout / payment flow. Store and Community browsing **were** verified
   (3.7); the purchase funnel was not opened.
3. Keyboard-only traversal, focus order and screen-reader announcements.
4. Windows scaling other than 100% (125%, 150%), other resolutions, HDR,
   multi-monitor and mixed-DPI setups.
5. Windows 11 or any Windows build other than 10 22H2 19045.
6. `prefers-reduced-motion: reduce` was not re-tested live in 2.0.0. There is no
   ambient animation left; only eight short hover transitions exist, and the
   media query collapses them statically.
7. Frame-time / FPS measurement. No performance number is claimed. `Dense` is a
   cost-reduction option, not a benchmarked guarantee.
8. The full 18-combination live matrix. Only the 9 rows in section 3.2 were
   loaded.
9. A clean-machine install (only this machine was used), and any Steam client
   build other than the one recorded above.
10. `--retire-old` was run once, successfully; a second run with the folder
    already retired was not exercised.
11. Big Picture with a physical controller. It was entered with the mouse and
    keyboard, the focus ring was measured, and Quick Access was opened with
    Ctrl+2; gamepad navigation itself was not exercised.

## 5. How to reproduce

```powershell
# static
python Smartos\tools\validate_theme.py

# package + extracted-archive verification
python _tools\smartos\package.py

# close Steam, install, migrate the old key, retire the old folder
powershell -ExecutionPolicy Bypass -File _tools\runtime.ps1 -Action stop
python _tools\smartos\install.py --retire-old

# choose a condition while Steam is closed
python _tools\smartos\set_option.py Material Nacre
python _tools\smartos\set_option.py Palette "Violet abyss"
python _tools\smartos\set_option.py Density Comfortable

# start and inspect
powershell -ExecutionPolicy Bypass -File _tools\runtime.ps1 -Action start
python _tools\foreground.py --maximize --title "Steam"
python _tools\cdp_probe.py eval --target "^Steam$" --expr "document.querySelectorAll('canvas').length"

# full recorded sweep (restarts Steam for each row)
python _archive\2026-11-19\sweep.py
```

`set_option.py` writes Millennium's config directly; Steam must be closed or it
will overwrite the file on exit. It does not validate values, so a typo becomes
an unknown option and the stylesheet silently does not load.
