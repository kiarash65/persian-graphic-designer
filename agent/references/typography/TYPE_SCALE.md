# Type Scale & Persian Metrics

Base canvas 1080 px wide. Scale ratio 1.333 (perfect fourth) for editorial,
1.25 for dense commercial layouts.

| Token | Size | Line-height | Weight | Usage |
| --- | --- | --- | --- | --- |
| display-xl | 240 px | 1.0 | 800–900 | poster hero word |
| display | 120 px | 1.05 | 700–900 | poster headline |
| h1 | 84 px | 1.15 | 700 | main title (social) |
| h2 | 56 px | 1.25 | 700 | section title |
| h3 | 40 px | 1.35 | 600 | slide title |
| body-lg | 34 px | 1.9 | 400 | primary paragraphs |
| body | 30 px | 1.8 | 400 | secondary paragraphs |
| caption | 24 px | 1.6 | 400–500 | captions, credits |
| micro | 19 px | 1.5 | 500 | metadata, legal |

## Persian-specific metrics

- Body line-height **1.8–2.0** (diacritics + descenders need air); display 1.0–1.1.
- No `letter-spacing` on Persian script (joining breaks). Latin islands may track.
- Persian text aligns `start`; avoid `justify` (no kashida support in browsers).
- Nastaliq faces need line-height ≥ 2.2 and sizes ≥ 60 px — they sit deep.
- Numbers: Persian digits ۰۱۲۳۴۵۶۷۸۹ in Persian copy; one digit style per design.
- Mixed fa/en line: Latin islands in `<bdi dir="ltr">`, optical size +2–4%.
