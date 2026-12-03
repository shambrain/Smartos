# Design research

This document records what the design is based on, what was measured, and what
could not be obtained. Dates are the publication dates shown by the source.

## 1. The supplied references

| Reference | What it contributed | Status |
|---|---|---|
| `this isnpired theme from exacte color paltellte blend.png` (author-supplied) | The Violet abyss hue family. The implemented shell is `#00021c` → `#05082c` → `#151b58`, with `#59509d` as the accent and `#b2b2c7` as the rim. | VERIFIED (image and palette file present) |
| Dribbble shot `3293190` ("Steam App Redesign [WIP]" by Erik Padamans) | Requested as a layout reference. Obtained on 2026-11-19 and described in section 1.1. Its direction informed the layout choices; no asset, colour or composition was copied. | VERIFIED (page loaded; image archived) |
| Comparable public redesign studies: `ianwiant.com/steam-library-redesign`; `canisius-ui.com/project-steam` (2026) | Corroborate two themes that also appear in user complaints: large libraries are hard to navigate, and users want more information per screen. Used as context, not copied. | INFERRED |

No visual asset, layout or copy from a third-party redesign is reproduced in the
theme.

### 1.1 The Dribbble reference, obtained

Captured through a real browser on 2026-11-19. The page title is *Steam App
Redesign [WIP] by Erik Padamans*; the archived capture is
`_archive/2026-11-19/references/dribbble-3293190.png` and is not shipped.

It is a **desktop client / store concept**, not a Library redesign:

- charcoal `#212329` shell with one cyan accent (`#129CD8`, `#03A8E9`), muted
  grey `#868E95`, off-white `#E7E9E7`/`#B3CDCD` and salmon `#E67D72`;
- a narrow icon rail on the left, a top tab row (Games / Apps / Movies / Music /
  Comics), a centred search field, and the account plus window controls at the
  top right;
- a filter strip of chip groups (Genres, Tags, System, Language, Price) with an
  active-filter pill and grid/list toggles;
- content rows with discount badges ("Hot & New" hero banners, "Trending",
  "Best selling") and a persistent bottom player strip with transport controls;
- a right-hand friends dock with Friends / Groups / Requests tabs and online
  lists.

**What it contributed:** evidence for the direction the theme already took — a
dark, content-first shell with a single accent hue; segmented field styling for
filters and dropdowns rather than native white controls; more content per screen
through compact rows; and treating the bottom strip as its own persistent band.

**What was deliberately not adopted:**

- the icon rail replacing Steam's navigation, the right-hand friends dock and a
  relocated player bar all require hiding or moving Steam's own controls, which
  this theme forbids (see the frame and preservation rules);
- the cyan palette, because each palette is a fixed local stylesheet and the
  Violet abyss reference is the project's colour source;
- the concept's store shelves and hero banners, which are Steam content, not
  theme chrome.

The reference therefore informs proportion and restraint; it is not a layout to
copy, and none of its pixels, colours or copy are reused.


## 2. What users complain about

These sources are self-selected forum threads, not a survey. They are used to
choose which problems to solve, not to claim statistical prevalence.

| Source | Reported problem | Design response |
|---|---|---|
| [r/Steam — "What I hate about the new Steam Library"](https://www.reddit.com/r/Steam/comments/dp8x7x/what_i_hate_about_the_new_steam_library) (2019) | "It is slow. It is hard on the eyes to see a bunch of squares" | No animated background, no canvas, one static field, calmer panel paint, measured text contrast |
| [r/Steam — "Is it just me or is the new steam layout really slow?"](https://www.reddit.com/r/Steam/comments/17d59td/is_it_just_me_or_is_the_new_steam_layout_really) | Sluggish layout; replies suggest disabling visual options | The theme adds no per-frame work; blur is limited to named large surfaces; `Dense` removes it |
| [r/Steam — "How to make Steam UI smaller?"](https://www.reddit.com/r/Steam/comments/169qsb6/how_to_make_steam_ui_smaller) | Users want more content per screen and reach for DPI scaling | `Density: Compact` changes vertical rhythm without touching DPI or shrinking controls |
| [r/Steam — "How to remove What's New"](https://www.reddit.com/r/Steam/comments/1cq2qj6/how_to_remove_whats_new_in_the_steam_library) and ["Option to remove What's new"](https://www.reddit.com/r/Steam/comments/1384dpj/option_to_remove_whats_new) | The top shelf takes a large share of the home screen; users patch CSS to remove it | The theme **does not delete Steam content**. It reduces heading margin and shelf spacing so the same content occupies less height. Removing a shelf stays the user's choice |
| [Steam Discussions — "The new UI is so big"](https://steamcommunity.com/discussions/forum/0/660467372238417997) (2025-11-09) | Large UI elements leave unused space | Compact density, capsule footer instead of a full-width slab, tighter section headers |
| [Steam Discussions — "The New Store UI is a downgrade"](https://steamcommunity.com/discussions/forum/0/597412591711820834) (2025-09-23) | "So much empty space"; extra clicks; hover menus replaced by click menus | The theme changes paint and spacing only; it does not add clicks, hide navigation or replace native menus |
| [r/Steam — "Steam Workshop UI is bloated"](https://www.reddit.com/r/Steam/comments/1tqdgj6/steam_workshop_ui_is_bloated) (2026) | Random empty space; content pushed to the middle | Library surfaces use the available width; no artificial centred column is introduced |

**Boundary (deliberate):** the theme is not a fork of Steam's information
architecture. It cannot add features, move Steam's own buttons or remove shelves
without breaking behaviour, so it confines itself to material, typography,
spacing and the real window chrome. This is why the density change is four
variables rather than a rewritten layout.

## 3. Material rules

The six materials are six *constructions* of the same surface, not six colours.

1. **Height safety.** A fill must look identical at 40 px and at 1400 px. Every
   material is a fixed-height sheen plus one uniform tint; no percentage ramp.
2. **One paint per surface.** Nested Steam containers (`.ShowcaseOuter >
   .Showcase`) must not stack the same translucent fill.
3. **Blur is a budget.** Only named large surfaces get `backdrop-filter`. Cards,
   rows, menus and tooltips stay opaque enough to read.
4. **Fixed spectral geometry.** Nacre and Prism lobes are sized in pixels, so
   their signature cannot stretch down a tall shelf.
5. **No motion in the material.** No `@keyframes`, no animated filters, no
   pointer-reactive light. Hover transitions are short and removed under
   `prefers-reduced-motion`.
6. **Dense is a real escape hatch.** It sets `--smart-glass-filter: none` and
   raises opacity, rather than simulating a cheaper blur.

| Material | Signature | Filter |
|---|---|---|
| Obsidian | Smoked glass, crisp metal rim, 72 px top-light | `blur(10px) saturate(120%)` |
| Frost | Bright Vista specular sweep, lowest tint alpha | `blur(18px) saturate(150%) brightness(1.03)` |
| Nacre | Two fixed mother-of-pearl lobes (cyan 0.20, pink 0.14) | `blur(15px) saturate(160%) hue-rotate(-4deg)` |
| Prism | Two refracted lobes (blue 0.24, violet 0.19) plus a 2 px cut-glass hatch | `blur(10px) saturate(145%)` |
| Mercury | One machined conic sweep, no hue of its own | `blur(12px) saturate(105%) contrast(1.06)` |
| Dense | Near-opaque palette wash | `none` |

## 4. The frame

The window chrome is real Steam DOM inside CEF: `.TopBar`, `.RootMenuBar`,
`.DragArea`, `.WindowControls`, `.AccountMenu`. Painting it is both more honest
and more robust than drawing a fake titlebar.

- One continuous band from the title strip through the menu strip, with a
  top-light and a bottom hairline.
- Window buttons grouped in a capsule; the account block in a second capsule.
- The Steam glyph and wordmark remain visible; only the hover paint belongs to
  the theme.
- No `position: fixed` inside the frame rules and no hidden control, so drag,
  snap, double-click maximise and every window button keep working.

## 5. Arrangement and convenience

- **Floating footer capsule.** The footer is inset inside Steam's own bottom
  strip (container padding `0 14px 10px`, bar radius 14 px). It stays in flow,
  so it never covers a shelf or the scrollbar.
- **Themed sort control.** Steam's `.DialogDropDown` looked like a native white
  pill on a dark shelf; it now uses the same field surface and ink as the rest of
  the theme.
- **Section marks.** A 3 × 14 px painted mark precedes section headings instead
  of a full-width divider, which saves vertical space and keeps the heading
  readable.
- **Density.** `Comfortable` and `Compact` change four measured values: 41 → 35 px
  navigation height, 5 → 2 px row padding, 18 → 10 px shelf gap, 12 → 6 px
  heading margin. No element changes width and no hit target is removed.

## 6. Typography

- **Tektur** (variable, latin subset, 12,148 bytes, SIL OFL 1.1) carries
  navigation labels and section headings. It is narrow, legible at small sizes
  and has a technical character that suits a shell theme without impersonating
  Steam's own brand face.
- Body copy stays on **Motiva Sans** with `Segoe UI` and `sans-serif` as
  fallbacks. Replacing body text would change metrics across every Steam panel
  and is not worth the risk.
- `font-display: swap` means a missing font never blocks the UI.

## 7. Accessibility and motion

- Four ink tiers per palette are checked against that palette's own shell:
  `--smart-ink`, `--smart-ink-soft` and `--smart-ink-muted` at 4.5:1,
  `--smart-ink-faint` at 3:1.
- One `:focus-visible` ring language across the theme; scrollbars themed.
- `prefers-reduced-motion: reduce` collapses every animation and transition to
  0.001 ms. There is no ambient animation left to disable.
- Compact density reduces only block padding and margins; it never reduces a
  control below its icon.

## 8. Open questions

1. The Dribbble reference was obtained and described; its structural ideas
   (icon rail, right-hand dock, relocated player) were not implemented, by
   design. Whether those rearrangements are worth their usability cost is an
   open product question, not an implementation detail.
2. No user test was run. The complaint research informed choices, but this theme
   has not been evaluated by users beyond the author's live inspection.
3. Only one display configuration was visually inspected (2164 × 873 CSS px,
   DPR 1.59). Density at 125%/150% Windows scaling is **UNKNOWN**.
4. The effect of `backdrop-filter` on low-end GPUs is **UNKNOWN**; `Dense` exists
   as the mitigation, not as a measured guarantee.
5. Friends/chat, Big Picture and store/community pages are styled but not
   visually verified in 2.0.0 (see `docs/VALIDATION_REPORT.md`).
