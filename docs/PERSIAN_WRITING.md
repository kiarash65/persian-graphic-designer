# Persian Writing in this project

Primary reference: [ali2000hos/persian-writing](https://github.com/ali2000hos/persian-writing) (MIT) — credited. Skill: `agent/skills/persian-writing/SKILL.md`. Enforcement: `agent/scripts/validate/check_orthography.py`.

## Enforced by code

- Persian ک (U+06A9) / ی (U+06CC) — Arabic ك/ي flagged
- ZWNJ (U+200C) — suggestions for می‌ / ها / تر patterns
- Persian digits ۰–۹ in Persian copy (Latin digits flagged as suggestion)
- Persian punctuation ، ؟ ؛ « » — Latin , and ? inside Persian flagged
  («!» shared codepoint U+0021 — correct usage, never flagged)
- Thousands separator «٬» (U+066C) — «۹۸۰٬۰۰۰»
- `letter-spacing` on Persian text → suggestion-level warning (joining breaks)
- Latin tokens mixed inside a Persian text node → must be `<bdi>` islands

## Craft rules (from the skill)

Registers (رسمی/تبلیغاتی/محاوره‌ای/علمی/فرهنگی/طنز/لوکس) matched to the brief;
anti-AI-tells banned («در دنیای امروز»، «می‌باشد»، triads، شعارهای آینه‌ای);
verb-first headlines ≤ ۵ words; Jalali dates; never silently rewrite user text
— ORIGINAL COPY kept as an HTML comment, final visual copy listed separately.

## Findings baked into the tools during this build

- RTL anchors in **SVG**: `text-anchor="end"` on RTL text overflows right —
  anchor with `start` at the desired edge (sample 12 caught this).
- ZWNJ often absent from cmap while shaping works (Lalezar, Blaka) — tracked
  as a separate flag, not a hard failure.
- Thousands separators with Latin commas are NOT sentence punctuation — never
  flagged by the punctuation rule (05 sample: «۹۸۰٬۰۰۰»).
