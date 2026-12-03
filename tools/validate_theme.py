"""Static validator for the Smartos Millennium theme.

Checks the things that can be proven without Steam running, and refuses to
pretend about the rest. Anything that can only be established in the live client
is listed as NOT RUN by `docs/VALIDATION_REPORT.md`, not here.

Run: python Smartos/tools/validate_theme.py
Exit code 0 only when every check passes.
"""
import hashlib
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
THEME = os.path.join(ROOT, "Smartos")

errors = []
warns = []
checks = []


def check(name, ok, detail=""):
    checks.append((name, bool(ok), detail))
    if not ok:
        errors.append("%s: %s" % (name, detail))
    return ok


def warn(name, detail):
    warns.append("%s: %s" % (name, detail))


def read(rel):
    with open(os.path.join(THEME, rel), encoding="utf-8") as f:
        return f.read()


def walk_css():
    out = []
    for base, _dirs, files in os.walk(THEME):
        if "_source" in base:
            continue
        for f in files:
            if f.endswith(".css"):
                p = os.path.join(base, f)
                out.append(os.path.relpath(p, THEME).replace("\\", "/"))
    return sorted(out)


def read_css(rel):
    with open(os.path.join(THEME, rel), encoding="utf-8") as f:
        return f.read()


def hex_rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def rel_luminance(rgb):
    def channel(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


# ---------------------------------------------------------------------------
# 1. Manifest
# ---------------------------------------------------------------------------

skin_path = os.path.join(THEME, "skin.json")
if not check("skin.json parses", os.path.exists(skin_path), "missing file"):
    print("\n".join(errors))
    sys.exit(1)

with open(skin_path, encoding="utf-8") as f:
    skin = json.load(f)

for key in ("name", "author", "description", "version", "header_image", "splash_image"):
    check("skin.json has %s" % key, bool(skin.get(key)), "empty or absent")

check("skin.json name", skin.get("name") == "Smartos", repr(skin.get("name")))
check("skin.json author", skin.get("author") == "shambrain", repr(skin.get("author")))
check("skin.json version is semver",
      bool(re.fullmatch(r"\d+\.\d+\.\d+", str(skin.get("version", "")))),
      repr(skin.get("version")))
check("skin.json version is 2.0.0", skin.get("version") == "2.0.0", repr(skin.get("version")))
check("skin.json github.owner", (skin.get("github") or {}).get("owner") == "shambrain",
      repr(skin.get("github")))

# exactly one patch strategy
check("single patch strategy: Patches present", isinstance(skin.get("Patches"), list) and skin["Patches"],
      "no Patches")
check("single patch strategy: no UseDefaultPatches", "UseDefaultPatches" not in skin, "UseDefaultPatches present")
check("single patch strategy: no Steam-Webkit", "Steam-Webkit" not in skin, "Steam-Webkit present")

# ---------------------------------------------------------------------------
# 2. Patches -> files. Smartos ships CSS only: there is no JavaScript patch and
#    no .js file anywhere in the theme.
# ---------------------------------------------------------------------------

patches = skin.get("Patches", [])
check("patch count", len(patches) == 17, "expected 17, found %d" % len(patches))
check("first patch is the universal base sheet",
      bool(patches) and patches[0].get("MatchRegexString") == ".*"
      and patches[0].get("TargetCss") == "themes/smartos-base.css",
      repr(patches[0] if patches else None))

referenced = set()
for i, p in enumerate(patches):
    rx = p.get("MatchRegexString")
    try:
        re.compile(rx)
        ok = True
        why = ""
    except Exception as e:  # noqa: BLE001
        ok = False
        why = str(e)
    check("patch %d regex compiles" % i, ok, "%r %s" % (rx, why))
    css = p.get("TargetCss")
    js = p.get("TargetJs")
    check("patch %d is CSS-only" % i, js is None, "TargetJs present: %r" % js)
    if css is None:
        check("patch %d has a target" % i, False, repr(p))
        continue
    exists = os.path.exists(os.path.join(THEME, css))
    check("patch %d target exists" % i, exists, repr(css))
    if exists:
        referenced.add(css.replace("\\", "/"))

js_files = []
for base, _dirs, files in os.walk(THEME):
    if "_source" in base:
        continue
    for f in sorted(files):
        if f.endswith(".js"):
            js_files.append(os.path.relpath(os.path.join(base, f), THEME).replace("\\", "/"))
check("no JavaScript files", not js_files, "found %s" % js_files)
check("no js/ directory", not os.path.isdir(os.path.join(THEME, "js")), "js/ still present")
check("manifest has no TargetJs", "TargetJs" not in json.dumps(skin), "TargetJs present")

# the skin.json preview art
for key in ("header_image", "splash_image"):
    rel = skin.get(key)
    check("%s exists" % key, bool(rel) and os.path.exists(os.path.join(THEME, rel)), repr(rel))
    if rel and os.path.exists(os.path.join(THEME, rel)):
        try:
            ET.parse(os.path.join(THEME, rel))
            ok, why = True, ""
        except Exception as e:  # noqa: BLE001
            ok, why = False, str(e)
        check("%s is valid XML" % key, ok, why)
    check("%s is local" % key, bool(rel) and not re.match(r"^[a-z]+://", str(rel)), repr(rel))

# ---------------------------------------------------------------------------
# 3. Conditions: exactly three, with the exact value sets
# ---------------------------------------------------------------------------

conds = skin.get("Conditions") or {}
check("condition count", len(conds) == 3, "expected 3, found %d: %s" % (len(conds), sorted(conds)))
check("condition names", set(conds) == {"Palette", "Material", "Density"}, sorted(conds))

expected_values = {
    "Palette": {"Violet abyss", "Graphite", "Cobalt amber"},
    "Material": {"Obsidian", "Frost", "Nacre", "Prism", "Mercury", "Dense"},
    "Density": {"Comfortable", "Compact"},
}
expected_defaults = {"Palette": "Violet abyss", "Material": "Obsidian", "Density": "Comfortable"}

for cname, c in conds.items():
    values = c.get("values") or {}
    check("condition %r has values" % cname, bool(values), "empty")
    check("condition %r default in values" % cname, c.get("default") in values,
          "%r not in %s" % (c.get("default"), sorted(values)))
    check("condition %r default" % cname, c.get("default") == expected_defaults.get(cname),
          "%r" % c.get("default"))
    check("condition %r has description" % cname, bool(c.get("description")), "missing")
    check("condition %r has tab" % cname, bool(c.get("tab")), "missing")
    if cname in expected_values:
        check("condition %r value set" % cname, set(values) == expected_values[cname],
              "expected %s, found %s" % (sorted(expected_values[cname]), sorted(values)))
    for vname, v in values.items():
        src = (v.get("TargetCss") or {}).get("src")
        exists = bool(src) and os.path.exists(os.path.join(THEME, src))
        check("condition %r/%r src exists" % (cname, vname), exists, repr(src))
        if exists:
            referenced.add(src.replace("\\", "/"))
        affects = (v.get("TargetCss") or {}).get("affects")
        check("condition %r/%r affects list" % (cname, vname), isinstance(affects, list) and bool(affects),
              repr(affects))

# ---------------------------------------------------------------------------
# 4. Material model: 3 palettes x 6 materials, kept independent
#    Palette sheets own the palette names; material sheets own the glass and
#    frame tokens. A material must not declare a palette name, or it would break
#    the cross product; a palette must not declare glass, or it would pin one
#    material's construction.
# ---------------------------------------------------------------------------

material = (conds.get("Material") or {}).get("values") or {}
palette = (conds.get("Palette") or {}).get("values") or {}
density = (conds.get("Density") or {}).get("values") or {}

base_css = read_css("themes/smartos-base.css")
for token in ("--smart-glass-bg", "--smart-glass-filter", "--smart-glass-rim", "--smart-glass-sheen",
              "--smart-glass-glow", "--smart-frame-bg", "--smart-control-hover"):
    check("token %s declared in the base sheet" % token, token + ":" in base_css, "missing")

for knob in ("--smart-nav-pad-y", "--smart-row-pad-y", "--smart-shelf-gap", "--smart-section-gap"):
    check("density knob %s declared in the base sheet" % knob, knob + ":" in base_css, "missing")
    check("density knob %s consumed by a rule" % knob,
          ("var(%s)" % knob) in read_css("libraryroot.custom.css"), "declared but never used")

GLASS_TOKENS = ("--smart-glass-bg:", "--smart-glass-filter:", "--smart-glass-rim:",
                "--smart-glass-sheen:", "--smart-glass-glow:",
                "--smart-frame-bg:", "--smart-control-hover:")
PALETTE_NAMES = ("--smart-bg-deep", "--smart-bg-mid", "--smart-bg-high",
                 "--smart-tint-rgb", "--smart-tint-deep-rgb",
                 "--smart-glow-rgb", "--smart-glow-deep-rgb", "--smart-rim-rgb", "--smart-rim",
                 "--smart-accent", "--smart-accent-hi", "--smart-accent-deep",
                 "--smart-ink", "--smart-ink-soft", "--smart-ink-muted", "--smart-ink-faint")

for name in expected_values["Material"]:
    rel = ((material.get(name) or {}).get("TargetCss") or {}).get("src")
    if not rel:
        check("material %s has a src" % name, False, "no src")
        continue
    css = read_css(rel)
    for token in GLASS_TOKENS:
        check("material %s sets %s" % (name, token.rstrip(":")), token in css, "missing")
    for pname in PALETTE_NAMES:
        check("material %s is palette-independent (%s)" % (name, pname),
              not re.search(re.escape(pname) + r"\s*:", css), "declares a palette token")

dense_rel = ((material.get("Dense") or {}).get("TargetCss") or {}).get("src")
if dense_rel:
    check("Dense removes the backdrop blur", "--smart-glass-filter: none" in read_css(dense_rel),
          "still filters")

frost_rel = ((material.get("Frost") or {}).get("TargetCss") or {}).get("src")
if frost_rel:
    check("Frost keeps a real blur", "--smart-glass-filter: blur(" in read_css(frost_rel), "no blur")

# A height-ramped glass gradient looks right on a small panel and paints the top
# of a 1400 px shelf bright. Every material must end in one flat colour layer, so
# the fill does not change from the top of a panel to its bottom.
FLAT_LAYER = (r"rgba\(var\(--smart-tint-deep-rgb\),\s*0\.\d+\)\s*;"
              r"|rgba\(4,\s*7,\s*12,\s*0\.97\)\s*;")
check("base glass ends in a flat colour layer",
      re.search(FLAT_LAYER, base_css) is not None,
      "base glass still ramps with height")
for name in expected_values["Material"]:
    rel = ((material.get(name) or {}).get("TargetCss") or {}).get("src")
    if not rel:
        continue
    check("material %s glass ends in a flat colour layer" % name,
          re.search(FLAT_LAYER, read_css(rel)) is not None,
          "height-dependent glass fill")

for name in expected_values["Palette"]:
    rel = ((palette.get(name) or {}).get("TargetCss") or {}).get("src")
    if not rel:
        check("palette %s has a src" % name, False, "no src")
        continue
    css = read_css(rel)
    for pname in PALETTE_NAMES:
        check("palette %s declares %s" % (name, pname),
              re.search(re.escape(pname) + r"\s*:", css), "missing")
    for token in GLASS_TOKENS:
        check("palette %s is material-independent (%s)" % (name, token.rstrip(":")),
              token not in css, "declares a glass token")
    for knob in ("--smart-nav-pad-y", "--smart-row-pad-y", "--smart-shelf-gap", "--smart-section-gap"):
        check("palette %s does not set %s" % (name, knob), knob not in css, "declares a density knob")

    # Measured contrast, not a claim: ink tiers against this palette's own shell.
    vals = {}
    for pname in ("--smart-bg-deep", "--smart-ink", "--smart-ink-soft", "--smart-ink-muted", "--smart-ink-faint"):
        m = re.search(re.escape(pname) + r"\s*:\s*(#[0-9a-fA-F]{6})\s*;", css)
        if m:
            vals[pname] = m.group(1)
    missing = sorted(set(("--smart-bg-deep", "--smart-ink", "--smart-ink-soft",
                          "--smart-ink-muted", "--smart-ink-faint")) - set(vals))
    check("palette %s colours are all plain hex" % name, not missing, "missing %s" % missing)
    if not missing:
        bg = rel_luminance(hex_rgb(vals["--smart-bg-deep"]))
        for pname, floor in (("--smart-ink", 4.5), ("--smart-ink-soft", 4.5),
                             ("--smart-ink-muted", 4.5), ("--smart-ink-faint", 3.0)):
            ratio = contrast(rel_luminance(hex_rgb(vals[pname])), bg)
            check("palette %s %s meets %.1f:1" % (name, pname, floor),
                  ratio >= floor, "%.2f:1" % ratio)

# Density values have to actually move in the compact direction, and every sheet
# must set every knob so switching back is exact.
density_values = {}
for name in ("Comfortable", "Compact"):
    rel = ((density.get(name) or {}).get("TargetCss") or {}).get("src")
    if not rel:
        continue
    css = read_css(rel)
    got = {}
    for knob in ("--smart-nav-pad-y", "--smart-row-pad-y", "--smart-shelf-gap", "--smart-section-gap"):
        m = re.search(re.escape(knob) + r"\s*:\s*(\d+)px\s*;", css)
        check("density %s sets %s" % (name, knob), bool(m), "missing")
        if m:
            got[knob] = int(m.group(1))
    density_values[name] = got

if set(density_values) == {"Comfortable", "Compact"}:
    for knob in density_values["Comfortable"]:
        check("Compact shrinks %s" % knob,
              density_values["Compact"].get(knob, 999) < density_values["Comfortable"].get(knob, -1),
              "%s vs %s" % (density_values["Compact"].get(knob), density_values["Comfortable"].get(knob)))

# ---------------------------------------------------------------------------
# 5. Window frame: real Steam chrome, painted from tokens, no fake titlebar
# ---------------------------------------------------------------------------

root_css = read_css("libraryroot.custom.css")
for sel in (".TopBar", ".WindowControls", ".windowControlButton", ".closeButton:hover"):
    check("window frame styles %s" % sel, sel in root_css, "missing")
check("frame band paints from the material token", "background-image: var(--smart-frame-bg)" in root_css,
      "frame background is hard-coded")
check("window controls hover paints from the material token",
      "background: var(--smart-control-hover)" in root_css, "hover is hard-coded")
frame_block = root_css.split("2. SHELL CHROME", 1)[-1].split("3. SIDEBAR", 1)[0]
check("frame band carries the material halo", "var(--smart-glass-glow)" in frame_block,
      "frame halo is hard-coded")
check("frame block fakes no titlebar", "position: fixed" not in frame_block,
      "fixed positioning inside the frame rules")
check("frame block does not repaint the window controls away",
      "display: none" not in frame_block, "a frame control is hidden")

root_code = re.sub(r"/\*.*?\*/", "", root_css, flags=re.S)

# The real Steam mark and wordmark stay visible: the button background once
# covered the "St" of "Steam". A theme may paint the button, not erase the logo.
check("Steam logo is not hidden",
      re.search(r"\.SteamButton[^{}]*svg\.Logo\s*\{[^}]*opacity:\s*0", root_code) is None,
      "svg.Logo is set to opacity 0")

# Unique frame: the window buttons share one capsule, and the account block is a
# capsule of its own. Both are containers around real controls, so no hit target
# is replaced or hidden.
check("window controls are grouped in a capsule",
      re.search(r"\.WindowControls\s*\{[^}]*border-radius:\s*var\(--smart-radius-pill\)", root_code)
      is not None, "no control capsule")

# Unique arrangement: the footer is an inset capsule inside Steam's own strip,
# not a full-width slab and not a fixed overlay. In-flow means it cannot cover
# the shelf or the scrollbar.
bottom_block = re.search(r"html:root \.BottomBar\s*\{([^}]*)\}", root_code)
bottom_css = bottom_block.group(1) if bottom_block else ""
check("bottom bar is an inset capsule",
      "border-radius: 14px" in bottom_css and "border: 1px solid" in bottom_css,
      "bottom bar is still a slab")
check("bottom bar stays in flow", "position: fixed" not in bottom_css,
      "fixed footer can cover content")
check("bottom bar container is inset",
      "html:root .BottomBarContainer" in root_code and "padding: 0 14px 10px" in root_code,
      "container still spans the full width")

# A nested outer/inner showcase must not stack the same translucent material.
check("nested showcase is painted once",
      "ShowcaseOuter > .Showcase" in root_code
      and re.search(r"\.ShowcaseOuter > \.Showcase\s*\{[^}]*backdrop-filter:\s*none", root_code)
      is not None, "inner showcase still carries the material")
check("library sort dropdown is themed", ".LibraryHome .DialogDropDown" in root_code,
      "sort control keeps Steam's white pill")

# ---------------------------------------------------------------------------
# 6. No scene, no canvas: one static depth field
#    The removed WebGL layer is the reason this theme exists; a regression that
#    reintroduces a canvas, a scene option or an animated backdrop must fail here.
# ---------------------------------------------------------------------------

scene_words = ("jellyfish", "plankton", "medusa")
for rel in walk_css():
    text = read(rel)
    stripped = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    for word in scene_words:
        check("%s has no %s" % (rel, word), word not in stripped.lower(), "scene reference in code")

# The rename has to hold in shipped code, not just in the manifest.
legacy = [rel for rel in walk_css()
          if "--bio-" in re.sub(r"/\*.*?\*/", "", read(rel), flags=re.S)
          or "Bioluminescent" in re.sub(r"/\*.*?\*/", "", read(rel), flags=re.S)]
check("no legacy Bioluminescent tokens or name in shipped CSS", not legacy, repr(legacy))

root_code = re.sub(r"/\*.*?\*/", "", root_css, flags=re.S)
field_match = re.search(r"html:root body\.DesktopUI\s*\{([^}]*)\}", root_code)
field_code = field_match.group(1) if field_match else ""
check("depth field is painted on the real desktop element",
      bool(field_match) and "background-image:" in field_code, "no painted field")
check("depth field is a multi-stop gradient", "linear-gradient(" in field_code, "no gradient")
check("depth field never scrolls independently", "background-attachment: fixed" not in field_code,
      "fixed attachment forces a repaint on scroll")
check("depth field has no animation", "animation" not in field_code and "@keyframes" not in root_code,
      "animated depth field")
for rel in walk_css():
    stripped = re.sub(r"/\*.*?\*/", "", read(rel), flags=re.S)
    check("%s has no canvas selector" % rel, not re.search(r"(?<![-\w])canvas\b", stripped),
          "canvas element styled")
    check("%s has no video element" % rel, not re.search(r"(?<![-\w])video\b", stripped),
          "video element styled")
    check("%s has no scene token" % rel, "--smart-scene" not in stripped, "scene token present")

for gone in ("assets/jellyfish", "assets/particles"):
    check("%s removed" % gone, not os.path.exists(os.path.join(THEME, *gone.split("/"))), "still present")

# The only url() in the theme is the bundled font: no art request at all.
root_urls = re.findall(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", root_css)
check("root sheet references only the bundled font",
      root_urls == ["assets/fonts/Tektur-latin-var.woff2"], repr(root_urls))

# ---------------------------------------------------------------------------
# 7. Type: one bundled, licensed display face
# ---------------------------------------------------------------------------

font_woff = os.path.join(THEME, "assets", "fonts", "Tektur-latin-var.woff2")
font_lic = os.path.join(THEME, "assets", "fonts", "OFL-Tektur.txt")
check("bundled display font exists", os.path.isfile(font_woff), "missing woff2")
check("bundled font licence exists", os.path.isfile(font_lic), "missing OFL text")
check("font-face lives in the URL-rooted sheet", "@font-face" in root_css, "no @font-face")
check("font swaps instead of blocking", "font-display: swap" in root_css, "no font-display")
check("font token declared", "--smart-font-display" in base_css, "no display token")
check("display font is applied by token",
      "font-family: var(--smart-font-display)" in root_css, "token never used")
check("font falls back to Steam's stack",
      '"Motiva Sans"' in base_css and '"Segoe UI"' in base_css, "no fallback stack")
check("no remote font service", "fonts.googleapis" not in root_css and "fonts.gstatic" not in root_css,
      "remote font reference")

# ---------------------------------------------------------------------------
# 8. One focus language and a reduced-motion guarantee
# ---------------------------------------------------------------------------

check("one keyboard focus ring", ":focus-visible" in base_css, "no focus-visible rule")
check("reduced motion is honoured", "prefers-reduced-motion" in base_css, "no reduced-motion query")
check("scrollbars are themed", "::-webkit-scrollbar" in base_css, "no scrollbar styling")

# ---------------------------------------------------------------------------
# 9. Every shipped stylesheet is referenced, and the inventories are exact
# ---------------------------------------------------------------------------

css_files = walk_css()
unused = [f for f in css_files if f not in referenced]
check("no unused stylesheets", not unused, "unreferenced: %s" % unused)

theme_sheets = sorted(f for f in os.listdir(os.path.join(THEME, "themes")) if f.endswith(".css"))
check("themes/ holds exactly the base sheet", theme_sheets == ["smartos-base.css"], theme_sheets)

option_sheets = sorted(f for f in os.listdir(os.path.join(THEME, "options")) if f.endswith(".css"))
expected_options = sorted(
    ["palette-abyss.css", "palette-graphite.css", "palette-amber.css"]
    + ["material-obsidian.css", "material-frost.css", "material-nacre.css",
       "material-prism.css", "material-mercury.css", "material-dense.css"]
    + ["density-comfortable.css", "density-compact.css"])
check("options/ holds exactly 3 palettes + 6 materials + 2 densities",
      option_sheets == expected_options,
      "missing %s / extra %s" % (sorted(set(expected_options) - set(option_sheets)),
                                 sorted(set(option_sheets) - set(expected_options))))

# ---------------------------------------------------------------------------
# 10. CSS syntax and policy
# ---------------------------------------------------------------------------

declared_vars = set()
used_vars = {}

for rel in css_files:
    text = read(rel)

    stripped = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    check("%s braces balanced" % rel, stripped.count("{") == stripped.count("}"),
          "%d open / %d close" % (stripped.count("{"), stripped.count("}")))

    check("%s has no @import" % rel, "@import" not in text, "@import present")
    check("%s has no remote url()" % rel,
          not re.search(r"url\(\s*['\"]?https?://", text), "remote url()")
    check("%s has no protocol-relative url()" % rel,
          not re.search(r"url\(\s*['\"]?//", text), "protocol-relative url()")
    check("%s has no wallpaperPropertyListener" % rel, "wallpaperPropertyListener" not in text,
          "WE API referenced")
    check("%s has no navigator.gpu" % rel, "navigator.gpu" not in text, "WebGPU referenced")
    check("%s has no @font-face remote" % rel, not re.search(r"@font-face[^}]*https?://", text),
          "remote font")

    for m in re.finditer(r"(--smart-[a-z0-9-]+)\s*:", text):
        declared_vars.add(m.group(1))
    for m in re.finditer(r"var\(\s*(--smart-[a-z0-9-]+)", text):
        used_vars.setdefault(m.group(1), set()).add(rel)

    # url() must resolve relative to the theme root, which is where Millennium
    # serves a theme from. A sheet in themes/ must therefore carry no url().
    for m in re.finditer(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", text):
        target = m.group(1).strip()
        if target.startswith("data:"):
            continue
        if rel.startswith("themes/"):
            check("%s has no url() (themes/ is not URL-rooted)" % rel, False, target)
            continue
        p = os.path.join(THEME, target)
        check("%s url() resolves: %s" % (rel, target), os.path.exists(p), "missing file")

undeclared = sorted(v for v in used_vars if v not in declared_vars)
check("every var(--smart-*) is declared", not undeclared, "undeclared: %s" % undeclared)

# ---------------------------------------------------------------------------
# 11. SVG assets parse and carry no script or remote reference
# ---------------------------------------------------------------------------

svg_count = 0
for base, _dirs, files in os.walk(THEME):
    if "_source" in base:
        continue
    for f in sorted(files):
        if not f.lower().endswith(".svg"):
            continue
        svg_count += 1
        p = os.path.join(base, f)
        rel = os.path.relpath(p, THEME).replace("\\", "/")
        try:
            ET.parse(p)
            ok, why = True, ""
        except Exception as e:  # noqa: BLE001
            ok, why = False, str(e)
        check("svg parses: %s" % rel, ok, why)
        text = open(p, encoding="utf-8").read()
        check("svg has no script: %s" % rel, "<script" not in text.lower(), "script element")
        check("svg has no remote href: %s" % rel,
              not re.search(r"(href|src)\s*=\s*['\"]https?://", text), "remote reference")
        check("svg has no event handler: %s" % rel, not re.search(r"\son[a-z]+\s*=", text),
              "inline event handler")

check("svg asset count", svg_count == 2, "expected 2, found %d" % svg_count)

# ---------------------------------------------------------------------------
# 12. SOURCE_MAPPING.md covers exactly the 99 source properties
# ---------------------------------------------------------------------------

mapping_path = os.path.join(THEME, "docs", "SOURCE_MAPPING.md")
if check("docs/SOURCE_MAPPING.md exists", os.path.exists(mapping_path), "missing"):
    text = open(mapping_path, encoding="utf-8").read()
    rows = re.findall(r"^\|\s*(\d+)\s*\|\s*`([a-z0-9_]+)`", text, re.M)
    check("SOURCE_MAPPING row count", len(rows) == 99, "found %d" % len(rows))
    numbers = [int(n) for n, _ in rows]
    check("SOURCE_MAPPING numbered 1..99", numbers == list(range(1, 100)),
          "numbering broken at %s" % next((i for i, n in enumerate(numbers, 1) if i != n), None))

    src_json = os.path.join(THEME, "_source", "project.json")
    if os.path.exists(src_json):
        with open(src_json, encoding="utf-8") as f:
            project = json.load(f)
        props = set(project["general"]["properties"])
        mapped = {k for _, k in rows}
        check("SOURCE_MAPPING covers every property", props == mapped,
              "missing %s / extra %s" % (sorted(props - mapped), sorted(mapped - props)))
        statuses = set(re.findall(r"\| (Directly adapted|Conceptually adapted|Wallpaper-only|"
                                  r"Not portable / intentionally omitted) \|", text))
        check("SOURCE_MAPPING statuses known", statuses,
              "no recognised status token found")

# ---------------------------------------------------------------------------
# 13. Preservation: the three originals are present and unmodified
# ---------------------------------------------------------------------------

sums = os.path.join(THEME, "_source", "SHA256SUMS.txt")
if check("_source/SHA256SUMS.txt exists", os.path.exists(sums), "missing"):
    lines = [l for l in open(sums, encoding="utf-8").read().splitlines() if l.strip()]
    check("_source manifest lists three files", len(lines) == 3, "found %d" % len(lines))
    for line in lines:
        want, name = line.split()
        p = os.path.join(THEME, "_source", name)
        if not os.path.exists(p):
            check("_source/%s exists" % name, False, "missing")
            continue
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        check("_source/%s unchanged" % name, h == want, "%s != %s" % (h[:16], want[:16]))

# _source must not be reachable from any shipped stylesheet or the manifest
manifest_text = open(skin_path, encoding="utf-8").read()
check("skin.json does not reference _source", "_source" not in manifest_text, "_source referenced")
for rel in css_files:
    check("%s does not reference _source" % rel, "_source" not in read(rel), "_source referenced")

# ---------------------------------------------------------------------------
# 14. Deliverable inventory
# ---------------------------------------------------------------------------

required = [
    "skin.json",
    "README.md",
    "libraryroot.custom.css",
    "friends.custom.css",
    "bigpicture.custom.css",
    "webkit.css",
    "themes/smartos-base.css",
    "assets/fonts/Tektur-latin-var.woff2",
    "assets/fonts/OFL-Tektur.txt",
    "docs/DESIGN_RESEARCH.md",
    "docs/SOURCE_MAPPING.md",
    "docs/AUDIT_REPORT.md",
    "docs/VALIDATION_REPORT.md",
    "tools/validate_theme.py",
]
for rel in required:
    check("deliverable %s" % rel, os.path.exists(os.path.join(THEME, rel)), "missing")

# ---------------------------------------------------------------------------
# Report
# ---------------------------------------------------------------------------

passed = sum(1 for _, ok, _ in checks if ok)
print("checks: %d total, %d passed, %d failed, %d warnings"
      % (len(checks), passed, len(errors), len(warns)))
for name, ok, detail in checks:
    if not ok:
        print("  FAIL  %s  %s" % (name, detail))
for w in warns:
    print("  WARN  %s" % w)

if errors:
    print("\nRESULT: FAIL")
    sys.exit(1)
print("\nRESULT: PASS (static checks only - live Steam/CEF behaviour is NOT tested by this script)")
