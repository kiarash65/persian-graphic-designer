# QUALITY_AND_GAPS — v3 snapshot

See LIMITATIONS.md for the full A–G report (failures, weaknesses, Windows honesty,
scorecard). This file tracks the gap list in short form.

## What failed during the build (all fixed unless noted)
- .gitignore hid tools/ (P0, fixed) — the exact bug the brief predicted.
- applyZoom/setZoom desync (P0, fixed via GUI tests).
- 22→10→1→0 gallery QA failures across three fix loops (backgrounds, meta-classes,
  pattern visibility, WCAG ratios, class renames).
- jsDelivr data API / pwsh unavailability — worked around / documented.

## Open gaps (priority order — details in NEXT_ITERATION.md)
P0 Windows first-run validation · P1 vector PDF, Fabric 6, PSD, Persian UI,
multi-page, sample re-QA · P2 layer UX, asset expansion, Persian shaping research,
more generators · P3 touch, rulers, dpi dialog.

## What we did NOT do on purpose
- No GitHub Actions (brief) — all evidence local.
- No push/release (brief) — branch `repair/windows-studio-quality` is local.
- No AI connection in the Studio; no fake QA; no invented content (samples labeled).
