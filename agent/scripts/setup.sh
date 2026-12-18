#!/usr/bin/env bash
# setup.sh — one-command setup: deps, Chromium, font CSS + validation, sample render.
set -euo pipefail
cd "$(dirname "$0")/../.."

echo "== persian-graphic-designer setup =="

PY=${PYTHON:-python3}
echo "[1/6] python dependencies"
$PY -c "import fontTools, yaml, PIL" 2>/dev/null || pip3 install fonttools pyyaml pillow
$PY -c "import playwright" 2>/dev/null || pip3 install playwright

echo "[2/6] Chromium for Playwright"
$PY -m playwright install chromium --with-deps >/dev/null 2>&1 || $PY -m playwright install chromium

echo "[3/6] regenerating font CSS"
$PY agent/scripts/fonts/gen_fonts_css.py

echo "[4/6] validating font catalog"
$PY agent/scripts/fonts/validate_fonts.py || true

echo "[5/6] building font gallery"
$PY agent/scripts/fonts/build_specimens.py --shot || true

echo "[6/6] rendering one sample as a smoke test"
if [ -f examples/agent-generated/01-typography-poster/design.html ]; then
  $PY agent/scripts/render/render_design.py examples/agent-generated/01-typography-poster/design.html \
      --out /tmp/pgd-smoke.png --scale 1 && echo "smoke render OK → /tmp/pgd-smoke.png"
fi

echo
echo "Setup complete. Try:"
echo "  python3 agent/scripts/fonts/font_list.py --cat display"
echo "  python3 agent/scripts/render/render_design.py examples/agent-generated/01-typography-poster/design.html --out /tmp/poster.png"
