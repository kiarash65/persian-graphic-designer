---
name: persian-writing
description: Persian copywriting and orthography for graphic design — natural tone by register, ZWNJ/نیم‌فاصله, Persian ی ک digits punctuation, headline craft, text-to-visual-copy transformation. Load for any Persian text in a design (کپی‌رایتینگ، متن، شعار، تیتر).
license: MIT
---

# Persian Writing for Design

Attribution: methodology influenced by [ali2000hos/persian-writing](https://github.com/ali2000hos/persian-writing) (MIT) — orthography rules and register taxonomy adapted for graphic-design copy.

## 1. Orthography (machine-checked)

`scripts/validate/check_orthography.py` enforces:

- Persian **ک** U+06A9 (not Arabic ك U+0643), Persian **ی** U+06CC (not Arabic ي U+064A)
- **ZWNJ** (U+200C) in می‌ + past/future verbs, می‌شود، خانه‌ها، «‌ها»، «‌تر»، compound ezafe like نیم‌فاصله
- Persian digits **۰۱۲۳۴۵۶۷۸۹** in Persian copy; Persian punctuation **، ؟ ؛ ؀ « »**
- No Arabic ك/ي, no Latin comma/period/question mark inside Persian sentences
- No `letter-spacing` on Persian text (breaks joining)
- Ezafe written correctly (کتابِ من / درِ اتاق) and هٔ where needed (خانهٔ ما)

## 2. Registers — match the brief

| Register | When | Sound |
| --- | --- | --- |
| رسمی | corporate, legal, academic | «جهت کسب اطلاعات بیشتر با ما تماس بگیرید» |
| تبلیغاتی | ads, product | short, benefit-first, active verbs |
| محاوره‌ای | youth brands, casual events | «بیا یه تجربه‌ی متفاوت بسازیم» |
| علمی | conferences, infographics | precise terms, no hype, Persian digits |
| فرهنگی | posters, exhibitions | measured, evocative, no slang |
| طنز | social only | irony must survive out of context |
| لوکس | luxury product | sparse words, no exclamation marks |

## 3. Anti-AI-tells (banned patterns)

Robotic Persian dies on contact with readers. Banned: «در دنیای امروز»،
«بهترین انتخاب برای شما»، «آیا می‌دانستید؟» as opener, fake urgency («فقط امروز
— آخرین فرصت» unless true), triple parallelism every sentence, exclamation
marks after every headline, literal translations of English slogans. Write like
a Persian copywriter: verb-first headlines, concrete nouns, rhythm.

## 4. Headline craft

- Test: does it survive on a poster at 3 meters? ≤ 5 words ideal.
- Strong forms: **imperative** («ساخت آینده را شروع کن»), **number+benefit**
  («۳ روز، یک مهارت»), **contrast** («کوچک فکر نکن»), **question** (sparingly).
- Persian word order matters: adjective after noun (مهارت حرفه‌ای), ezafe
  chains max 2 before readability collapses.

## 5. Raw text → visual copy (never lose content)

Transform user text into: main headline / secondary headline / subtitle /
support copy / key facts (dates, prices, names — verbatim) / CTA / metadata /
footer. Keep the original text in a comment block in the HTML:

```html
<!-- ORIGINAL COPY (user-supplied, do not silently edit):
<user's raw text> -->
```

Silently deleting or rewording user facts is a failure. Show the final copy
list to the user before heavy styling when the rewrite is substantial.

## 6. Dates & numbers

Jalali (شمسی) for Persian audiences: «۱۴ آبان ۱۴۰۴». Never invent dates/prices.
Persian digits in Persian sentences; keep Latin digits inside Latin islands
(e.g., version numbers, @handles, URLs).
