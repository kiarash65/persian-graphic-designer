# REPAIR AUDIT — v3 brief (Windows + Studio rebuild)

Branch `repair/windows-studio-quality`, audited against the actual working
tree (not docs). Every item: file · component · root cause · severity · fix ·
proving test.

## Confirmed bugs (fixed)

| File | Component | Root cause | Sev | Fix | Test |
| --- | --- | --- | --- | --- | --- |
| .gitignore | `tools/` rule | tools/ was ignored ⇒ tools/serve.py never committed ⇒ user's `-main` copy lacked the server file entirely | **P0** | rule removed; directory committed | `git ls-files tools/` non-empty; user's PowerShell run |
| tools/serve.py (user env) | launcher | `python3` doesn't exist on PS 5.1 as shipped; command also ran from `manual-studio/` with a root-relative path | **P0** | Start-Studio.ps1/.cmd (cwd-independent), python discovery `py -3→python→python3`, server priority node→python→PS | Start-Studio from BOTH cwds (Windows run required — see honesty note) |
| manual-studio/js/app.js | applyZoom | setDimensions() scaled the element but **setZoom() was never called** ⇒ viewportTransform stuck at 1 ⇒ broken hit-testing/zoom/pan | P0 | setZoom + setDimensions together | gui_test move/resize steps (18/18) |
| manual-studio/js/app.js | keyboard shortcuts | single-letter tool shortcuts fired while typing inside a textbox (T/O/L/R inserted objects mid-sentence) | P0 | guard: skip shortcuts when active object isEditing | Persian typing test passes verbatim |
| manual-studio/js/layers.js | layer click | full list rebuild on every click swallowed dblclick (rename impossible) | P1 | selection updates classes without rebuild | layers rename/lock/drag step |
| manual-studio/js/app.js | boot order | refreshLayers called before LayersMod bound it ⇒ boot TypeError, silent half-init | P1 | init order fixed | boot to ready in test |
| manual-studio/js/ui.js | startScreen() | called but never defined ⇒ UI.init threw | P1 | dead call removed | start-screen step |
| agent/engine/rendering/fonts.css | regeneration | regenerating fonts.css restored pre-restructure relative paths ⇒ tofu in regenerated builds | P0 (carried) | generator path fixed (../../../resources/fonts/open/) | visual gate 15/15 incl. gallery |
| tests/agent/visual | gallery scope | checker only globbed examples/agent-generated | P1 | now covers examples/gallery too | run_visual_checks 15/15 |

## Potential bugs (guarded)

- serve.ps1 HttpListener URL-ACL may fail without admin → documented fallback chain; node/python preferred.
- miniPaint/SVG-Edit iframe globals are pinned vendored copies — wrappers surface failures in the UI instead of silently breaking.
- HTML-escaping added to asset names in the library grid (injection-safe).
- Dotfile/`.git` serving blocked in serve.mjs + serve.ps1 (path traversal guarded in both).

## Inaccurate documentation (corrected)

- README claimed Studio "works offline" while the only server was uncommitted (fixed by committing tools/).
- v1 LIMITATIONS claimed "Studio GUI 15/15" for the OLD UI; replaced by the 18/18 rebuilt-UI evidence.
- Persian-UI wording of the old Studio suggested RTL-first product identity; the product is English/LTR UI + canvas-level Persian (v3 decision) — docs updated.

## Windows compatibility problems (fixed, with honesty)

- python3 hardcoding, cwd-dependence, missing server file, no port check, no clean shutdown → all addressed.
- **NOT TESTED on real Windows PowerShell 5.1 in this sandbox (Linux, no pwsh).** All .ps1 are 5.1-syntax-reviewed; serve.mjs/serve.py ARE executed here. First real run on the user's machine is required before claiming Windows PASS.

## Design-quality weaknesses found in the gallery loop (fixed)

- Palette backgrounds never applied to poster bodies (22 fails) → applied + QA-gated.
- Meta-line class mismatch (.p/.m/.n/.cr/.term vs emitted .d) → emitter now maps classes.
- Pattern colors ~invisible on their grounds (5 posters) → retuned + visually inspected.
- Borderline WCAG ratios (9 texts) → retuned; 30/30 PASS now.

## Required architectural changes (done / decided)

- v3 allows a build system; decision: **vanilla ES modules + vendored deps kept** (see MANUAL_STUDIO_ARCHITECTURE.md) — React/Vite evaluated, rejected for this iteration with reasons; Fabric 6 migration drafted as P1 (not forced: "do not perform an unnecessary rewrite").
