# Roadmap

## v0.2 — deeper engine
- [ ] Whitespace-minimization loop (posterskill-style `getWaste`) for auto layout balancing
- [ ] Transparent-background export with automatic subject-aware padding
- [ ] Multi-page PDF assembly (brochure panels with RTL fold mapping)
- [ ] Chart builder: data → RTL SVG charts with direct labeling (numbers verified in code)
- [ ] More image adapters (local diffusion, OpenAI/Gemini/Recraft/FLUX) behind one interface

## v0.3 — fonts
- [ ] Font-source auto-monitoring (new releases from bundled repos)
- [ ] Per-face specimen screenshots for ALL families in CI
- [ ] Kashida-aware justification study (browser limitations documented, alternatives)

## v0.4 — agents & ecosystems
- [ ] Test the skill inside more agent runtimes and record verified-compatibility matrix
- [ ] Optional MCP server exposing render/QA tools
- [ ] Gallery site (static) with all samples + font catalog

## v1.0 — quality bar
- [ ] 25+ samples including scientific poster A0 and brochure kit
- [ ] Full Persian/English doc parity audit
- [ ] Accessibility pass (alt text language, contrast defaults, reduced-motion)

## Known limitations (honest)
- CMYK prepress rasterizes content; text-critical CMYK still needs professional software
- Browser text justification has no kashida — justified Persian copy is not production-grade
- Fonts lacking U+200C in cmap rely on browser shaping (verified visually, not in every engine)
- ZWNJ inside some legacy faces (X series) may render inconsistently in non-Chromium engines
