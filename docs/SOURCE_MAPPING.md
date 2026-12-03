# Source mapping — all 99 Wallpaper Engine properties

The supplied wallpaper is preserved as study material in `_source/`. This table
records what happened to every one of its 99 properties in Smartos 2.0.0. It is
maintained by hand and checked by `tools/validate_theme.py`, which asserts exactly
99 rows, numbering 1–99, and one row per property in `_source/project.json`.

**Source:** `_source/project.json` (`general.properties`), SHA-256
`bd6b91cd8814d5b6f5483b8739a143fc2eaebb0ae95ab13ba3997bf813ad51af`.

| Status | Count |
|---|---:|
| Directly adapted | 0 |
| Conceptually adapted | 14 |
| Wallpaper-only | 18 |
| Not portable / intentionally omitted | 67 |
| **Total** | **99** |

The scene that gave most of these properties meaning was removed in 2.0.0. A
property is marked *Conceptually adapted* only where a shipped Smartos token or
rule carries the same idea in static CSS; everything that required a renderer,
audio input, pointer tracking or a wallpaper widget is omitted with a reason.

## Disposition of every property

| # | Property | Type | English source label | Default | Status | Where it went |
|---:|---|---|---|---|---|---|
| 1 | `schemecolor` | color | Scheme colour | `0.4549019607843137 ...` | Not portable / intentionally omitted | Wallpaper Engine host colour. Smartos palettes are fixed local stylesheets, so a host colour would make the shell drift. |
| 2 | `h_jelly` | text | Jellyfish | `-` | Not portable / intentionally omitted | Wallpaper settings-panel section header. A Millennium theme has no panel of its own. |
| 3 | `medusacount` | slider | Count | `40` | Not portable / intentionally omitted | Population control for the removed renderer. Smartos has no organisms. |
| 4 | `moremedusas` | bool | More jellyfish (stress test) | `False` | Not portable / intentionally omitted | Renderer stress test. |
| 5 | `extramedusas` | slider | Extra jellyfish (+100 to +450, reloads; very demanding) | `100` | Not portable / intentionally omitted | Renderer stress test at +100 to +450 instances. |
| 6 | `jellysize` | slider | Size | `0.7` | Not portable / intentionally omitted | Per-organism geometry scale; no organisms are drawn. |
| 7 | `sizevariation` | slider | Size variation | `0.25` | Not portable / intentionally omitted | Per-instance scale variation; no instances exist. |
| 8 | `swimspeed` | slider | Speed | `0.5` | Not portable / intentionally omitted | The theme has no ambient motion. A static field replaces the scene. |
| 9 | `speedvariation` | slider | Speed variation | `1` | Not portable / intentionally omitted | Per-organism animation phase; no animation runs. |
| 10 | `showtentacles` | bool | Tentacles | `True` | Not portable / intentionally omitted | Filament geometry; no geometry is drawn. |
| 11 | `tentaclecount` | slider | Tentacle count | `40` | Not portable / intentionally omitted | Filament geometry count. |
| 12 | `tentaclelength` | slider | Tentacle length | `1` | Not portable / intentionally omitted | Filament geometry length. |
| 13 | `showarms` | bool | Oral arms | `True` | Not portable / intentionally omitted | Organism mesh part. |
| 14 | `armlength` | slider | Arm length | `1.15` | Not portable / intentionally omitted | Organism mesh part. |
| 15 | `h_school` | text | Fish tank | `-` | Not portable / intentionally omitted | Wallpaper settings-panel section header. |
| 16 | `depthspread` | slider | Size | `2` | Not portable / intentionally omitted | Camera depth spread for the removed scene. The static field has no objects to place. |
| 17 | `cylwidth` | slider | Width | `0.8` | Not portable / intentionally omitted | Camera-orbit volume of the removed renderer. |
| 18 | `cylheight` | slider | Height | `0.95` | Not portable / intentionally omitted | Camera-orbit volume of the removed renderer. |
| 19 | `h_color` | text | Color & glow | `-` | Not portable / intentionally omitted | Wallpaper settings-panel section header. |
| 20 | `colormain` | color | Main | `0.9647058823529412 ...` | Conceptually adapted | The reference's dominant violet informs `--smart-accent`, `--smart-accent-hi` and the Violet abyss shell. Each palette re-states its own values. |
| 21 | `colorlight` | color | Light | `1 1 1` | Conceptually adapted | Near-white light becomes the ink and sheen tiers (`--smart-ink`, `--smart-glass-sheen`), so highlights stay neutral while the shell carries hue. |
| 22 | `colorglow` | color | Glow | `0.984313725490196 ...` | Conceptually adapted | Emitted colour becomes `--smart-glow-rgb`, the only hue the halo and depth-field core multiply. |
| 23 | `colorextra1` | bool | Extra colour 1 | `False` | Not portable / intentionally omitted | Alternate wallpaper palette slot. |
| 24 | `colormain2` | color | Main | `1 0.45 0.8` | Not portable / intentionally omitted | Alternate wallpaper palette slot. |
| 25 | `colorlight2` | color | Light | `1 0.86 0.95` | Not portable / intentionally omitted | Alternate wallpaper palette slot. |
| 26 | `colorglow2` | color | Glow | `1 0.3 0.72` | Not portable / intentionally omitted | Alternate wallpaper palette slot. |
| 27 | `colorextra2` | bool | Extra colour 2 | `False` | Not portable / intentionally omitted | Alternate wallpaper palette slot. |
| 28 | `colormain3` | color | Main | `0.3 1 0.75` | Not portable / intentionally omitted | Alternate wallpaper palette slot. |
| 29 | `colorlight3` | color | Light | `0.85 1 0.95` | Not portable / intentionally omitted | Alternate wallpaper palette slot. |
| 30 | `colorglow3` | color | Glow | `0.1 1 0.6` | Not portable / intentionally omitted | Alternate wallpaper palette slot. |
| 31 | `colorextra3` | bool | Extra colour 3 | `False` | Not portable / intentionally omitted | Alternate wallpaper palette slot. |
| 32 | `colormain4` | color | Main | `1 0.78 0.35` | Not portable / intentionally omitted | Alternate wallpaper palette slot. |
| 33 | `colorlight4` | color | Light | `1 0.95 0.85` | Not portable / intentionally omitted | Alternate wallpaper palette slot. |
| 34 | `colorglow4` | color | Glow | `1 0.6 0.15` | Not portable / intentionally omitted | Alternate wallpaper palette slot. |
| 35 | `rainbow` | bool | Rainbow | `False` | Not portable / intentionally omitted | A cycling rainbow conflicts with one fixed hue per palette and with the no-motion rule. |
| 36 | `rainbowspeed` | slider | Rainbow speed | `1` | Not portable / intentionally omitted | Belongs to the excluded rainbow cycle. |
| 37 | `opacity` | slider | Opacity | `0.1` | Conceptually adapted | Panel alpha is the core material knob. The six materials vary tint alpha from 0.74 (Frost) to 0.97 (Dense). |
| 38 | `glow` | slider | Bioluminescence | `1.7` | Conceptually adapted | Emitted light becomes `--smart-glass-glow`: a static halo, stronger on Frost/Nacre/Prism, removed on Dense. |
| 39 | `tentacleopacity` | slider | Tentacle visibility | `1.25` | Not portable / intentionally omitted | Filament shader alpha; no shader runs. |
| 40 | `reflections` | slider | Reflections | `0.4` | Conceptually adapted | Surface reflection becomes the fixed top sheen (`--smart-glass-sheen`) and the frame's inset top-light. |
| 41 | `bloomstrength` | slider | Bloom | `0.15` | Conceptually adapted | Bloom strength becomes the halo's alpha in `--smart-glass-glow`; it is baked per material, not adjustable at runtime. |
| 42 | `bloomradius` | slider | Bloom radius | `1` | Conceptually adapted | Bloom spread becomes the halo's blur radius and offset in `--smart-glass-glow`. |
| 43 | `h_water` | text | Water | `-` | Not portable / intentionally omitted | Wallpaper settings-panel section header. |
| 44 | `water` | bool | Background water | `True` | Conceptually adapted | Water becomes the one static depth field on `body.DesktopUI`. It is always painted; a theme has no "no background" state. |
| 45 | `watercolor` | color | Colour | `0 0.309803921568627...` | Conceptually adapted | Water colour becomes `--smart-bg-deep`, `--smart-bg-mid`, `--smart-bg-high` and the field's stop colours. |
| 46 | `waterintensity` | slider | Intensity | `0.15` | Conceptually adapted | Intensity becomes the alpha of the field's radial glow stops (0.18–0.28). |
| 47 | `waterdensity` | slider | Fog | `0.3` | Conceptually adapted | Density becomes the number and overlap of the field's gradient stops; there is no particle field. |
| 48 | `godrays` | bool | Light rays | `True` | Not portable / intentionally omitted | The static field has no ray pass; a ray shader would reintroduce per-frame work. |
| 49 | `planktondensity` | slider | Plankton | `3` | Not portable / intentionally omitted | Particle field removed with the renderer. |
| 50 | `planktonopacity` | slider | Plankton glow | `3` | Not portable / intentionally omitted | Particle field removed with the renderer. |
| 51 | `bubbles` | bool | Bubbles | `True` | Not portable / intentionally omitted | Particle field removed with the renderer. |
| 52 | `bubbledensity` | slider | Bubble amount | `2` | Not portable / intentionally omitted | No bubble system exists. |
| 53 | `bubblesize` | slider | Bubble size | `0.3` | Not portable / intentionally omitted | No bubble system exists. |
| 54 | `waterdistortion` | bool | Water distortion | `True` | Not portable / intentionally omitted | A distortion pass over UI text is an accessibility and cost regression. |
| 55 | `distortionstrength` | slider | Distortion strength | `2` | Not portable / intentionally omitted | Belongs to the excluded distortion pass. |
| 56 | `absorption` | slider | Water absorption (distance turns blue) | `1.5` | Conceptually adapted | Distance absorption becomes the field's falloff: the light core is at the top centre, and the shell darkens toward the edges and bottom. |
| 57 | `h_camera` | text | Camera | `-` | Not portable / intentionally omitted | Wallpaper settings-panel section header. |
| 58 | `cameracontrol` | bool | Move with mouse | `True` | Not portable / intentionally omitted | Pointer-follow hijacks the pointer and adds per-move paint; the theme does not track the cursor. |
| 59 | `zoom` | slider | Zoom (or double-click + drag) | `1.65` | Not portable / intentionally omitted | Camera composition of the removed scene. |
| 60 | `dof` | bool | Depth of field | `True` | Not portable / intentionally omitted | No renderer to blur. |
| 61 | `dofquality` | combo | Blur quality | `perf` | Not portable / intentionally omitted | No multi-pass blur exists. |
| 62 | `dofstrength` | slider | Blur | `0.7` | Not portable / intentionally omitted | No focus blur exists. |
| 63 | `doffocus` | slider | Focus (− near · + far) | `-3` | Not portable / intentionally omitted | No focus plane exists. |
| 64 | `filmgrain` | bool | Film grain | `True` | Not portable / intentionally omitted | Full-surface noise reduces legibility and adds a composite. |
| 65 | `grainstrength` | slider | Grain amount | `2` | Not portable / intentionally omitted | Belongs to the excluded grain pass. |
| 66 | `chromatic` | bool | Chromatic aberration | `True` | Not portable / intentionally omitted | Colour fringing on text is an accessibility regression. |
| 67 | `chromaticstrength` | slider | Aberration amount | `2` | Not portable / intentionally omitted | Belongs to the excluded aberration pass. |
| 68 | `h_mouse` | text | Mouse | `-` | Not portable / intentionally omitted | Wallpaper settings-panel section header. |
| 69 | `mousemode` | combo | When the mouse is near | `flee` | Conceptually adapted | Pointer proximity is replaced by native `:hover` and `:focus-visible` feedback on real Steam controls. |
| 70 | `mouseclick` | bool | Click: shockwave | `True` | Not portable / intentionally omitted | Click interception is forbidden; Steam owns every click. |
| 71 | `mouseradius` | slider | Range | `1` | Not portable / intentionally omitted | Belongs to the excluded pointer-proximity system. |
| 72 | `h_audio` | text | Music | `-` | Not portable / intentionally omitted | Wallpaper settings-panel section header. |
| 73 | `audio` | bool | React to music | `True` | Wallpaper-only | Audio capture belongs to a wallpaper that can tap desktop audio; a Steam theme must not request it. |
| 74 | `audiomode` | combo | Mode | `spectrum` | Wallpaper-only | Selects the wallpaper's audio analyser mode; no analyser exists here. |
| 75 | `audiobrightness` | slider | Brightness | `2.4` | Wallpaper-only | Scales the wallpaper's audio-driven brightness. |
| 76 | `audiodim` | slider | Fade out when quiet | `0` | Wallpaper-only | Dims the wallpaper when audio is quiet. |
| 77 | `audiospeed` | slider | Swim speed | `1.25` | Wallpaper-only | Response speed of the wallpaper's audio analyser. |
| 78 | `audiosensitivity` | slider | Sensitivity | `3` | Wallpaper-only | Input gain of the wallpaper's audio analyser. |
| 79 | `h_clock` | text | Clock & weather | `-` | Not portable / intentionally omitted | Wallpaper settings-panel section header. |
| 80 | `clock` | bool | Show clock | `True` | Wallpaper-only | A permanent clock overlay is a wallpaper feature; Steam owns the shell. |
| 81 | `clockmove` | bool | Move / resize | `False` | Wallpaper-only | Drag-to-position behaviour of the wallpaper clock. |
| 82 | `clockalign` | combo | Alignment | `center` | Wallpaper-only | Alignment of the wallpaper clock. |
| 83 | `clockscale` | slider | Scale | `1` | Wallpaper-only | Scale of the wallpaper clock. |
| 84 | `clockcolor` | color | Colour | `1 1 1` | Wallpaper-only | Colour of the wallpaper clock. |
| 85 | `clockopacity` | slider | Opacity | `1` | Wallpaper-only | Opacity of the wallpaper clock. |
| 86 | `clock24h` | bool | 24-hour | `False` | Wallpaper-only | 24-hour display of the wallpaper clock. |
| 87 | `clockseconds` | bool | Seconds | `False` | Wallpaper-only | Seconds display of the wallpaper clock. |
| 88 | `clockdate` | bool | Date | `True` | Wallpaper-only | Date line of the wallpaper clock. |
| 89 | `clockweather` | bool | Weather | `True` | Wallpaper-only | Weather line of the wallpaper clock, which also fetches data over the network — something a theme must not do. |
| 90 | `clockcity` | textinput | City (empty = automatic) | `` | Wallpaper-only | City lookup for the wallpaper weather widget. |
| 91 | `clockunits` | combo | Units | `c` | Wallpaper-only | Units for the wallpaper weather widget. |
| 92 | `h_perf` | text | Performance | `-` | Not portable / intentionally omitted | Wallpaper settings-panel section header. |
| 93 | `detail` | combo | Detail (reloads) | `20` | Not portable / intentionally omitted | Mesh and particle detail for the removed renderer. |
| 94 | `antialias` | combo | Antialiasing (smooth edges) | `msaa` | Not portable / intentionally omitted | No WebGL context exists; CSS is antialiased by the compositor. |
| 95 | `renderscale` | combo | Resolution | `1` | Not portable / intentionally omitted | No render target; the theme paints at the client's native scale. |
| 96 | `showfps` | bool | FPS counter | `False` | Not portable / intentionally omitted | A developer overlay is not a theme feature, and the theme has no frame loop. |
| 97 | `uilanguage` | combo | Language (clock & texts) | `auto` | Not portable / intentionally omitted | The theme ships English labels only, as Millennium's guidelines require. |
| 98 | `h_support` | text | Support this wallpaper | `-` | Not portable / intentionally omitted | Wallpaper settings-panel section header. |
| 99 | `donate` | text | Support text and link | `-` | Not portable / intentionally omitted | The wallpaper author's support text. Reproducing it would present a third party's donation channel as this theme's. |

## Notes

- Row count, numbering and coverage are asserted by `tools/validate_theme.py`.
- No property is omitted silently: every row carries a reason.
- The three source files are preserved byte-identically in `Smartos/_source/` and
  are excluded from the install and the release archive. See
  `docs/AUDIT_REPORT.md` for the licence reasoning.
