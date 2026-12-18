# Color & Contrast Reference

## WCAG contrast (against adjacent backgrounds)

- Body text: **≥ 4.5:1**
- Large text (≥ 48 px / 24 px bold): **≥ 3:1**
- UI shapes/lines conveying meaning: **≥ 3:1**

Quick luminance formula used by `scripts/validate/check_design.py`:

```
L = 0.2126 R + 0.7152 G + 0.0722 B   (sRGB, gamma-expanded)
contrast = (L1 + 0.05) / (L2 + 0.05)
```

Verify pairs in code — never judge contrast by eye.

## Building a palette (3 + neutrals)

1. One **background** (near-black, off-white, or deep tone — not mid-gray)
2. One **primary** content color (high contrast on bg)
3. One **accent** (CTA / highlight, used ≤ 10% of area)
4. Neutrals for structure (2 tones max)

Persian design traditions worth borrowing: لاجورد (deep blue) + طلایی (gold),
فیروزه‌ای (turquoise) + آجری (brick), سبز + سفید صحنه‌ای. Blend with modern
palettes, don't costume them.

## Data encoding

- Sequential data: one hue, lightness steps (≥ 25% L* gap between steps).
- Categorical: ≤ 6 hues, adjacent pairs ≥ 3:1 apart; label directly on data,
  legend as fallback.
- Never encode meaning by color alone (add label/pattern).

## Print warning

RGB → CMYK shifts saturated colors (esp. pure green/red/blue). Keep large fills
in the sRGB-safe range or run the optional CMYK prepress flow
(`skills/print-design/SKILL.md`).
