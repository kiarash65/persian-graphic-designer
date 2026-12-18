#!/usr/bin/env python3
"""build_styles.py — Generate the 42 style-grammar reference files + INDEX.md
for references/styles/. Content is authored here as structured data."""

from pathlib import Path

from pathlib import Path as _P


def _repo_root() -> _P:
    for _p in _P(__file__).resolve().parents:
        if (_p / "resources" / "fonts").is_dir():
            return _p
    raise RuntimeError("repo root (resources/fonts) not found")


ROOT = _repo_root()
OUT = ROOT / "references" / "styles"

# slug: (fa name, category, summary, composition, grid, typography, color,
#        image, shape, space, texture, use_cases, mistakes)
S = {}

def add(slug, fa, cat, summary, comp, grid, typo, color, image, shape, space, texture, uses, mistakes):
    S[slug] = dict(fa=fa, cat=cat, summary=summary, comp=comp, grid=grid, typo=typo,
                   color=color, image=image, shape=shape, space=space, texture=texture,
                   uses=uses, mistakes=mistakes)

# ---------------- Modern & Editorial ----------------
add("swiss-international", "سوئیس بین‌الملل", "modern",
 "Clean objectivity: grid, sans-serif, asymmetric balance.",
 "Asymmetric layout on a strong grid; one focal element, generous structure.",
 "Strict 6/12-column modular grid with wide gutters.",
 "One neutral grotesque sans (Estedad/Vazirmatn), heavy weight contrast, flush-left(start) ragged edge.",
 "Restrained palette: white/off-white bg, black text, ONE red-like accent.",
 "Photography treated as objective document — full-bleed or clean rectangles, no effects.",
 "Rectangles, rules and whitespace; no decoration.",
 "Whitespace is structural; large quiet zones anchor the type.",
 "Flat, matte; texture rejected by principle.",
 ["corporate posters","exhibitions","editorial covers","annual reports"],
 ["decorative gradients","centering everything","more than one accent color"])

add("swiss-editorial", "ادیتوریال سوئیسی", "modern",
 "Swiss rigor with magazine warmth: strong grid + expressive type moments.",
 "Modular grid with occasional full-bleed image breaks and oversized numerals.",
 "12-column grid; images snap to columns; baselines aligned across columns.",
 "Grotesque sans for structure + one display moment (huge numeral or word).",
 "Off-white, near-black, one saturated accent used in large fields.",
 "Duotone or clean B&W photography, cropped tight.",
 "Rulers, index numbers, marginalia as design furniture.",
 "Dense-but-orderly; margins breathe between dense blocks.",
 "Subtle paper grain acceptable.",
 ["magazine spreads","program books","long-form reports"],
 ["losing the baseline rhythm","random type sizes off the scale"])

add("modern-editorial", "ادیتوریال مدرن", "modern",
 "Contemporary magazine energy: big display, layered hierarchy, mixed media.",
 "Hero headline dominates; content flows in an asymmetric two-column flow.",
 "Flexible 12-col grid with intentional breaks and overlaps.",
 "Persian display (Estedad Black/Reem Kufi) + quiet text face (Vazirmatn); Latin islands in Inter.",
 "Bright accent + deep neutral; color blocks guide hierarchy.",
 "Mixed: photography + flat color blocks; images can sit behind text with scrims.",
 "Color bars, oversized pull-quotes, numbered sections.",
 "Confident: dense where needed, empty where the headline rests.",
 "Flat with occasional halftone or grain overlays.",
 ["culture covers","feature stories","festival programs"],
 ["uniform text blocks","headline smaller than the imagery's pull"])

add("minimalist", "مینیمالیست", "modern",
 "Less, but exactly enough: one idea, one element, air around it.",
 "Single focal composition; edge-aligned micro-type for support.",
 "Invisible grid; optical alignment only.",
 "Light-weight sans or refined serif; tiny text treated as texture.",
 "2–3 values: off-white, ink, one whisper accent.",
 "One image or none; if present, tiny or single-object.",
 "A single line or square may be the only graphic element.",
 "Space IS the design; ≥ 50% empty area.",
 "Absolutely flat.",
 ["luxury ads","gallery posters","identity mockups"],
 ["timid tiny type everywhere","removing the necessary message"])

add("luxury-editorial", "ادیتوریال لوکس", "modern",
 "Quiet wealth: space, restraint, immaculate typography.",
 "Editorial grid with luxurious margins; product or headline alone on the page.",
 "Wide-measure grid, small modules, huge margins.",
 "High-contrast serif or refined sans; thin large headline, small caps metadata.",
 "Deep tones (ink, forest, oxblood) + gold/champagne accents; low-saturation.",
 "Single hero product on seamless ground; crisp studio light.",
 "Hairline rules, embossed-looking frames (CSS only).",
 "Expansive; nothing crowds.",
 "Smooth; faint paper texture at most.",
 ["luxury product ads","invitations","premium reports"],
 ["cluttering with features","cheap metallic gradients","clichéd gold scripts"])

add("contemporary-magazine", "مجله‌ی معاصر", "modern",
 "Kinetic magazine look: rotation, overlap, expressive type.",
 "Elements may rotate/overlap; collage-like rhythm across a loose grid.",
 "Loose grid with deliberate rule-breaking items.",
 "Mix display + text + mono labels; sizes jump across the scale.",
 "Bold spot colors; duotone images.",
 "Candid photography cropped unexpectedly; cutouts over color fields.",
 "Stickers, tape, index tabs as graphic furniture.",
 "Energetic density with planned rest areas.",
 "Paper feel, riso-like overprints.",
 ["lifestyle covers","event magazines","youth culture"],
 ["chaos without hierarchy","unreadable rotated body text"])

add("typography-first", "تایپوگرافی‌محور", "modern",
 "Type is the entire image: scale, weight and arrangement carry everything.",
 "Words arranged as composition; content fills the canvas.",
 "Grid optional; optical composition rules.",
 "One or two Persian faces exploited to extremes (huge weights, sizes).",
 "Usually monochrome + one accent; contrast from scale.",
 "No imagery, or imagery pushed to texture (ghosted behind text).",
 "Rules, bullets, punctuation marks become graphic elements.",
 "Controlled by the letterforms' own spacing.",
 "Flat.",
 ["typographic posters","quote graphics","manifestos"],
 ["decorating type instead of composing it","unreadable at 33% zoom"])

add("grid-based", "شبکه‌محور", "modern",
 "The grid is visible and celebrated: cells, indexes, structure.",
 "Everything snaps to a visible or implied modular cell system.",
 "Expressive modular grid (4–8 px rules between cells).",
 "Sans labels in caps; numbering system as design element.",
 "Neutral base + structured color-coding per module.",
 "Images sized to grid cells; consistent treatment.",
 "Cell borders, corner ticks, coordinates.",
 "Systematic; no accidental gaps.",
 "Flat, technical.",
 ["programs","catalogs","data-heavy brochures"],
 ["breaking the grid arbitrarily","text crammed into cells without padding"])

# ---------------- Experimental & Artistic ----------------
add("brutalism", "بروتالیسم", "experimental",
 "Raw structure: default-looking styles, harsh borders, exposed mechanics.",
 "Stacked full-width blocks; boundaries exposed.",
 "Visible table-like grid with 2px black borders.",
 "System-default sans (Tahoma/Vazirmatn), no styling tricks, caps labels.",
 "White bg, black text, blue links-like accents; raw RGB primaries.",
 "Images shown as-is with hard borders; no treatment.",
 "Native-looking buttons, checkboxes, table rules.",
 "None wasted — blocks butt against blocks.",
 "None; deliberately unstyled feel.",
 ["underground events","tech zines","manifesto pages"],
 ["unreadable contrast experiments","confusing rawness with neglect"])

add("neo-brutalism", "نئوبروتالیسم", "experimental",
 "Brutalism with confidence: fat borders, hard shadows, bold color blocks.",
 "Chunky cards with hard 4–6px black borders and offset shadows; asymmetry allowed.",
 "Loose grid of equal-weight blocks.",
 "Heavy sans; oversized headings; mono for labels.",
 "Saturated flats (yellow, pink, cyan, green) + black lines.",
 "Cutout photos inside bordered blocks; halftone acceptable.",
 "Hard offset shadows (no blur), arrows, starbursts.",
 "Tight but rhythmic; blocks create the spacing.",
 "Flat colors only.",
 ["youth campaigns","startup ads","playful posters"],
 ["blur shadows (that's not neo-brutalism)","too many saturated colors at once"])

add("experimental-typography", "تایپوگرافی آزمایشی", "experimental",
 "Type pushed past legibility limits — carefully: the message stays findable.",
 "Letters as objects: stretched, fragmented, layered, repeated.",
 "No conventional grid; letterforms define structure.",
 "Persian display faces distorted via CSS transforms/SVG — never breaking joining rules in body text.",
 "High-contrast duotones; type may be the only color source.",
 "Imagery optional; ghosted or masked by letterforms.",
 "Type outlines, negative-space letters, repetition.",
 "Type mass creates its own space.",
 "Overprint-style layering acceptable.",
 ["art posters","music covers","cultural festivals"],
 ["sacrificing ALL readability","applying display distortions to body copy"])

add("constructivism", "کونستراکتیویسم", "experimental",
 "Agitant geometry: diagonal red/black energy, photomontage, bold sans.",
 "Dynamic diagonals; elements at 20–45°; wedge shapes drive the eye.",
 "Diagonal-composition rather than orthogonal grid.",
 "Heavy condensed sans, often rotated along the diagonals.",
 "Red, black, off-white (plus one more primary).",
 "Photomontage cutouts, high-contrast, red-tinted.",
 "Wedges, bars, circles crossing the page.",
 "Tense, packed; diagonals compress space.",
 "Grainy photomontage texture.",
 ["revolutionary-themed cultural events","sport campaigns","political art (ethical use)"],
 ["decorating without the diagonal energy","pastel palette (wrong era)"])

add("bauhaus", "بائوهاوس", "experimental",
 "Primary geometry: circle, triangle, square in primary colors.",
 "Balanced geometric composition; elements orbit a focal form.",
 "Structural grid implied by geometric alignment.",
 "Clean sans; short declarative type; uppercase Latin labels.",
 "Primary red/yellow/blue + black on off-white.",
 "Abstract imagery; photos only as geometric crops.",
 "Pure circles/triangles/squares, thin rules.",
 "Ordered; geometry fills space deliberately.",
 "Flat, printed-ink feel.",
 ["art exhibitions","design workshops","cultural posters"],
 ["random decoration with geometric shapes","muddy palette"])

add("deconstructivism", "دکانستراکتیویسم", "experimental",
 "Deliberate instability: fragmented layers, displaced elements, tension.",
 "Elements torn apart and re-stacked; baseline displaced; layers visibly collide.",
 "Grid exists but is visibly violated.",
 "Multiple faces colliding; text sliced across layers.",
 "Muted base with violent accent slashes.",
 "Photos fragmented, duplicated, offset.",
 "Torn edges (clip-path), displaced strips, duplicated ghosts.",
 "Space broken by shards of emptiness.",
 "Grain + photocopier artifacts.",
 ["art films","avant-garde theater","album covers"],
 ["pure noise without a focal anchor","body text fragmentation (keep it readable)"])

add("geometric-abstraction", "انتزاع هندسی", "experimental",
 "Non-figurative order: shapes, lines and rhythm carry the mood.",
 "Shapes arranged in balanced rhythmic fields; one focal cluster.",
 "Alignment by geometry, not columns.",
 "Small, quiet type; the artwork speaks.",
 "Harmonized modern palette, often analogous + one contrast.",
 "No photography; pure vector composition.",
 "Circles, arcs, lines, dots, half-forms.",
 "Generous; shapes float with intent.",
 "Flat.",
 ["gallery identity","cultural posters","annual themes"],
 ["random shape soup","no focal point"])

add("collage", "کلاژی", "experimental",
 "Assembled reality: cut paper, mixed sources, layered time.",
 "Overlapping fragments; composition built by accumulation.",
 "No grid; fragments find alignment by eye.",
 "Type mimics cut-paper labels; mixed faces intentional.",
 "Whatever the materials give; unify with one tint or duotone.",
 "Cut-out photos, magazine scraps, torn paper, tickets.",
 "Ripped edges, tape, pins, fold marks.",
 "Fragmented space; the seams are the design.",
 "Paper texture essential.",
 ["cultural posters","zines","memory/history themes"],
 ["digital-perfect edges (that's not collage)","too many clashing tints"])

add("mixed-media", "رسانه‌های ترکیبی", "experimental",
 "Photo + vector + texture + type fused into one voice.",
 "Layered stack: texture, image, vector accents, type on top.",
 "Anchors on a grid; accents break it.",
 "Text face stays readable; display layer free.",
 "Unified by a post-treatment (duotone/grain) across all media.",
 "Real photos integrated with drawn elements.",
 "Brush strokes, spray, scribbles over photos.",
 "Layering creates depth; keep a quiet zone for headline.",
 "Grain, paper, scan artifacts unify layers.",
 ["music posters","campaign art","editorial covers"],
 ["layers fighting (no shared treatment)","text buried under artwork"])

add("risograph", "ریزوگراف", "experimental",
 "Two-ink print charm: misregistration, overprint, fluorescent inks.",
 "Layered spot-ink composition; overlaps create third colors.",
 "Simple grid; ink layers do the work.",
 "Chunky display + simple text; often single weight.",
 "2–3 fluorescent/pastel inks (e.g. fluorescent pink, teal) on toned paper; multiply blending.",
 "Halftone-thresholded photos; duotone by ink.",
 "Rounded organic shapes; ink-bearing fields.",
 "Paper visible between layers.",
 "Paper grain + ink noise + slight misregistration (1–3 px offset).",
 ["music/art posters","zines","local events"],
 ["full-color photography (breaks the concept)","more than 3 inks"])

add("pop-art", "پاپ‌آرت", "experimental",
 "Mass-culture punch: halftone dots, saturated flats, comic energy.",
 "Centered heroic composition or comic-panel rhythm.",
 "Panel-based structure allowed.",
 "Fat rounded display; comic exclamations (in Persian: naturally, not translated).",
 "Saturated primaries + magenta/cyan; hard outlines.",
 "Halftone-treated portraits/products; Benday dots.",
 "Outlines, dots, speech shapes.",
 "Packed, loud; small pauses only.",
 "Halftone + print misregistration.",
 ["youth products","music events","retail promos"],
 ["western comic lettering copied literally into Persian","subtle palette"])

add("surreal-editorial", "ادیتوریال سوررئال", "experimental",
 "Dream logic with editorial polish: impossible scenes, calm typography.",
 "One impossible scene; type floats with editorial discipline.",
 "Classical grid anchors the chaos.",
 "Serif or refined sans; the calm counterpoint to the imagery.",
 "Cinematic muted palette; one uncanny accent.",
 "Composited impossible imagery (or CSS surrealism: scale inversion, gravity flips).",
 "Soft shadows, forced perspective, floating elements.",
 "Vast empty sky/ground typical.",
 "Smooth cinematic grain.",
 ["film posters","art direction pieces","concept campaigns"],
 ["random weirdness without a scene idea","busy type over the surreal focal point"])

add("memphis", "ممفیس", "experimental",
 "80s playfulness: squiggles, confetti, clashing brights.",
 "Scattered motifs around a central block; joyful disorder.",
 "Loose; motifs fill gaps.",
 "Rounded bold display; playful Persian faces (Marhey).",
 "Clashing brights (hot pink, yellow, cyan, violet) + black-and-white patterns.",
 "Cutouts or flat illustration; images optional.",
 "Squiggles, dots, zigzags, triangles, terrazzo.",
 "Energetic; deliberately busy but with a clear text block.",
 "Flat patterns.",
 ["children's events","fun campaigns","party promos"],
 ["business seriousness (wrong tool)","unreadable text over busy patterns"])

# ---------------- Commercial & Advertising ----------------
add("cinematic-key-art", "کی‌آرت سینمایی", "commercial",
 "Film-poster drama: hero imagery, title treatment, layered atmosphere.",
 "Vertical stack: key art fills canvas; title block lower third; credits strip bottom.",
 "Loose; art governs.",
 "Tall condensed display for title; quiet credit face.",
 "Deep cinematic tones + one hot accent; vignette.",
 "Composited key art (photo/3D) with atmosphere (fog, light shafts).",
 "Soft light effects; silhouette shapes.",
 "Center-stage negative space around the hero.",
 "Cinematic grain + vignette.",
 ["film/series posters","game covers","event key art"],
 ["cluttering the hero with logos","flat daylight photography"])

add("product-hero", "قهرمان محصول", "commercial",
 "The product IS the poster: hero shot, minimal stage, precise copy.",
 "Product centered/lower-center on seamless or geometric stage; copy above.",
 "Symmetry or clean asymmetric balance.",
 "Compact sans; specs in mono/caps micro-type.",
 "Product-matched palette; contrast stage (dark for tech, light for clean goods).",
 "Studio product shot (generated or supplied) — no text in the shot.",
 "Pedestal, ring light arcs, floating geometric accents.",
 "Generous stage around product.",
 "Smooth gradients on stage only.",
 ["product launches","e-commerce features","spec sheets"],
 ["busy backgrounds","text baked into the product image","cropping the product"])

add("commercial-campaign", "کمپین تبلیغاتی", "commercial",
 "Systematic persuasion: consistent kit across formats.",
 "Template-driven: fixed brand zone + variable content zone.",
 "Strict template grid reused across all assets.",
 "Brand type only; scale varies by format.",
 "Brand palette enforced; accent reserved for CTA.",
 "Approved imagery style only; consistent treatment.",
 "Brand graphic elements as recurring furniture.",
 "Template-defined.",
 "Per brand guidelines.",
 ["multi-format campaigns","brand launches","sales promos"],
 ["inventing off-brand colors/fonts","each asset looking like a different brand"])

add("luxury-product", "محصول لوکس", "commercial",
 "Hush and shine: dark stage, jewel lighting, few words.",
 "Product on dark seamless; copy minimal, off to a side column.",
 "Asymmetric column of silence beside the hero.",
 "Thin elegant sans/serif; small caps metadata.",
 "Near-black + metallic accent (gold/rose/champagne); jewel tones sparingly.",
 "Jewel-lit product macro; reflections.",
 "Hairline frames, light streaks.",
 "Vast darkness is the stage.",
 "Subtle glow on product only.",
 ["perfume/jewelry/watches","premium services"],
 ["bright busy layouts","discount signage energy","heavy gold gradients"])

add("modern-corporate", "کورپوریت مدرن", "commercial",
 "Trustworthy clarity: brand blue, structured layout, human proof.",
 "Header brand bar + content grid + CTA footer zone.",
 "Reliable 12-col grid; generous gutters.",
 "Corporate sans (Vazirmatn/Estedad); numbers prominent.",
 "Brand primary + calm neutrals; CTA accent.",
 "Real-feeling photography (workspaces, people) with consistent grade.",
 "Rounded cards, soft shadows, iconography.",
 "Comfortable business density.",
 "Flat with soft card shadows.",
 ["b2b ads","service one-pagers","institutional posters"],
 ["template staleness","stock-photo clichés","more than one accent color"])

add("retail-advertising", "تبلیغات خرده‌فروشی", "commercial",
 "Price-forward energy: big numbers, urgency done honestly.",
 "Offer dominates (price/percent), product supports, CTA obvious.",
 "Center-weighted stack; price block is the focal element.",
 "Fat display for numbers; small print for conditions (still ≥ 19px).",
 "Retail palette (red/yellow) or brand palette at high energy.",
 "Product cutouts on bursts/fields.",
 "Starbursts, tags, coupon edges.",
 "Tight; excitement dense but text legible.",
 "Flat fields + halftone bursts.",
 ["sales promos","catalog covers","store openings"],
 ["fake urgency (never invent deadlines)","unreadable condition smalls","clipping product photos"])

add("high-impact-typography", "تایپوگرافی پرقدرت", "commercial",
 "Loud words sell: enormous verbs, hard contrast.",
 "One verb/phrase fills the canvas; support line small beneath.",
 "Type governs; grid minimal.",
 "Blackest display weight available (Estedad Black/Lalezar); maybe outlined layers.",
 "Two-tone max: ink + shouting accent.",
 "None; type is the image.",
 "Underlines, blocks behind words.",
 "Type spacing IS the space.",
 "Flat.",
 ["sales slogans","awareness campaigns","sport campaigns"],
 ["weak verbs","decorating instead of shouting","more than one message"])

# ---------------- Historical & Cultural ----------------
add("retro", "رترو", "historical",
 "Nostalgia by era-pieces: 70s stripes, 80s chrome — pick ONE decade.",
 "Era-typical layout (70s: stacked arcs; 80s: chrome grid horizon).",
 "Era layout rules.",
 "Era face style: rounded 70s (Marhey works), 80s italic chrome.",
 "Decade palette: 70s earthtones/orange-brown; 80s neon + purple.",
 "Grainy film photos, sun-faded.",
 "Period motifs (rainbow arcs, chrome bars).",
 "Era-typical.",
 "Film grain, print wear.",
 ["nostalgia campaigns","vintage-themed events","music nights"],
 ["mixing decades randomly","modern gradients on retro layout"])

add("vintage", "وینتیج", "historical",
 "Aged print elegance: letterpress feel, muted inks, classic ornament.",
 "Centered classical composition or bordered frame layout.",
 "Center-axis classic layout.",
 "Serif/Naskh classical faces; small caps metadata; ornate headline OK.",
 "Muted inks on cream: oxblood, olive, mustard, ink black.",
 "Sepia/duotone archival-feel images.",
 "Double rules, corner ornaments, seals.",
 "Formal margins; symmetric breathing.",
 "Paper aging, ink spread, letterpress bite.",
 ["heritage brands","cafes","cultural foundations"],
 ["overdone grunge that hurts readability","modern sans breaking the period voice"])

add("art-deco", "آرت دکو", "historical",
 "Gatsby geometry: symmetry, gold lines, stepped forms.",
 "Strictly symmetric; stepped/fan motifs frame a central medallion.",
 "Symmetric, monumental.",
 "Tall geometric display; caps Latin accents; Persian display like Reem Kufi fits.",
 "Black + gold + jewel tones (emerald, sapphire).",
 "Stylized imagery only; geometric portraits/scenes.",
 "Sunburst fans, stepped ziggurat borders, thin gold rules.",
 "Formal, framed, monumental.",
 "Smooth metallic accents (CSS gradients, restrained).",
 ["galas","hotel/lounge branding","award nights"],
 ["asymmetric layouts (breaks the style)","overusing gold glow"])

add("persian-heritage", "میراث ایرانی", "historical",
 "Living tradition: tile geometry, turquoise-lapis palette, calligraphic rhythm.",
 "Medallion (شمسه) centered composition or pointed-arch framing.",
 "Radial symmetry around a center; borders like tile frames.",
 "Nastaliq/classical faces for poetry lines; clean sans for modern info — clearly separated.",
 "لاجوردی deep blue + فیروزه‌ای turquoise + gold accents on cream/ink.",
 "Tile patterns, miniature-inspired illustration (respectfully, not costume).",
 "Eight-fold stars, arabesque borders, pointed arches.",
 "Framed; ornament owns the edges, center stays clear.",
 "Subtle tile/marble texture.",
 ["cultural festivals","museum exhibits","nowruz greetings","heritage products"],
 ["costume exoticism without understanding","tiny nastaliq text","ornament colliding with info text"])

add("traditional-persian-typography", "تایپوگرافی سنتی فارسی", "historical",
 "Classical kitabat: centered composition, rubaiyat rhythm, ornamental rules.",
 "Centered vertical flow: bismillah-style open, couplets centered, ornament separators.",
 "Symmetric center-axis; line-length by phrase not grid.",
 "Nastaliq or classical Naskh for poetry; suls-style display for one word.",
 "Ink on cream/gold; illuminated accents (سرلوحه) sparingly.",
 "Tazhib ornaments as frames; no photos.",
 "Illuminated frames (شنگرف), gold dust fields.",
 "Formal manuscript margins.",
 "Handmade paper, gold leaf shimmer.",
 ["poetry editions","commemorative posters","classical music events"],
 ["modern slang inside the classical frame","nastaliq below 60px","ornament over text"])

add("classical-calligraphy", "خوشنویسی کلاسیک", "historical",
 "The pen is the hero: a single line of masterful calligraphy carries the design.",
 "One calligraphic composition dominant; everything else whispers.",
 "None; the script dictates.",
 "Gulzar / IranNastaliq / Noto Nastaliq at large scale; honor the pen's flow.",
 "Ink + gold on neutral ground; maximum contrast for the script.",
 "None; white space and ink.",
 "Silence around the script; maybe one seal (مُهر) accent.",
 "Vast; the script breathes alone.",
 "Paper texture only.",
 ["poetry posters","exhibition titles","cultural statements"],
 ["competing type around the calligraphy","cropping the script's descenders","machine-fake calligraphy fonts at small sizes"])

add("modern-iranian-graphic-design", "گرافیک مدرن ایرانی", "historical",
 "The Mokhtari–Kashani–Sepehri lineage: wit, word-as-image, cultural symbols rebuilt modern.",
 "Conceptual composition: a Persian letter/word becomes the image; supporting info quiet.",
 "Loose editorial structure around the concept.",
 "Persian display faces remixed (Lalezar/Reem Kufi) + clean text face; word-image is custom SVG if needed.",
 "Limited folk-modern palette: brick, turquoise, cream, ink.",
 "Mixed: archival photo + modern geometry; symbolic objects (pigeon, tulip, tile).",
 "Letterform-objects, folk motifs abstracted, print-media marks.",
 "Editorial breathing around the concept.",
 "Offset-print texture nods to the poster tradition.",
 ["cultural events","book covers","festival identity"],
 ["copying historic posters literally","folk clichés without concept","decorating instead of building a word-image"])

# ---------------- Digital & Futuristic ----------------
add("futurism", "فیوچریسم", "digital",
 "Clean tomorrow: wide spaces, engineered type, optimistic light.",
 "Vast horizon composition; type floats in engineered space.",
 "Modular grid with wide lanes.",
 "Geometric sans (Readex Pro/Estedad); tabular numerals; caps labels.",
 "Ice gradients, white + electric blue/violet accents.",
 "Clean 3D renders, glass, light fields.",
 "Thin rings, arcs, particle dots (CSS/SVG).",
 "Enormous negative space = future confidence.",
 "Smooth gradients, subtle glow (restrained).",
 ["tech launches","AI events","product reveals"],
 ["purple-gradient cliché AI-poster look","glow overloads","fake sci-fi fonts for Persian"])

add("cyberpunk", "سایبرپانک", "digital",
 "Neon dystopia: dark city, glitch, hot neon on wet asphalt.",
 "Layered dark scene; type in neon blocks; asymmetric stacking.",
 "Broken grid; terminal-style alignment.",
 "Mono/technical faces for labels + heavy display for headers; Latin islands intentional.",
 "Black + neon magenta/cyan/yellow; scanline shadows.",
 "Night-city imagery, neon signs (as image, not text source), rain.",
 "Glitch bars, HUD frames, LED strips.",
 "Tense, packed, bottom-heavy.",
 "Glitch, scanlines, noise.",
 ["gaming events","night festivals","tech-art"],
 ["neon on every element (glow inflation)","illegible body text","glitching the Persian text itself"])

add("retro-futurism", "رترو-فیوچریسم", "digital",
 "Yesterday's tomorrow: 60s optimism, orbital motifs, warm tech.",
 "Central orbital composition; horizon lines and big circles.",
 "Symmetric mid-century structure.",
 "Rounded geometric sans (Marhey/Readex Pro); friendly scale.",
 "Cream + orange + teal + brown with white ink lines.",
 "Illustrated spacecraft/geometry; halftone allowed.",
 "Orbits, atom motifs, starbursts, windows.",
 "Playful mid-century spacing.",
 "Risograph-like print texture.",
 ["science festivals","retro-tech products","space-themed events"],
 ["confusing with pure cyberpunk","cold palette (it's warm nostalgia)"])

add("digital-experimental", "دیجیتال آزمایشی", "digital",
 "Code as brush: datamosh gradients, 3D fragments, generative patterns.",
 "Generative field (CSS/SVG patterns) as ground; elements float.",
 "Anti-grid; system-driven placement.",
 "Display face distorted/treated; mono metadata.",
 "Electric duotones; gradient meshes.",
 "3D shards, wireframes, point clouds.",
 "Wireframe primitives, glitch slices, noise fields.",
 "Field-like space; no traditional margins.",
 "Digital artifacts as texture.",
 ["experimental music covers","digital art exhibitions","web3-culture (ethically)"],
 ["random filters without system","unreadable core message"])

add("pixel-art", "پیکسل‌آرت", "digital",
 "Game nostalgia: 8-bit blocks, limited palette, chunky UI.",
 "Tile-based composition; everything snaps to the pixel grid.",
 "8/16px tile grid strictly.",
 "Pixel faces (Handjet/Rooyin); UI box labels.",
 "Limited palette (8–16 colors), dithering for shading.",
 "Pixel-rendered scenes/sprites.",
 "Pixel borders, dialog boxes, hearts/hearts-bars.",
 "Tile-rhythmic.",
 "Deliberate pixelation; no anti-aliasing.",
 ["game events","retro tech promos","playful campaigns"],
 ["mixing smooth gradients into pixel scene","pixel font for body text (unreadable)"])

add("data-editorial", "ادیتوریال داده‌محور", "digital",
 "Numbers as stars: editorial layout around a dominant statistic.",
 "One huge stat dominates; supporting viz in modular columns.",
 "Modular grid; viz blocks aligned to it.",
 "Tabular/technical sans for figures (Vazir Code mono accents); display for the headline stat.",
 "Neutral paper-like base + one data hue ramp.",
 "Charts are the imagery — SVG, labeled directly.",
 "Rules, axis marks, index numbers.",
 "Dense-but-clean; margins hold annotations.",
 "Flat; chart grid lines are the texture.",
 ["annual reports","research summaries","infographic posters"],
 ["chartjunk","cropping axis labels (RTL bugs)","inventing statistics"])

add("sci-fi-editorial", "ادیتوریال علمی-تخیلی", "digital",
 "Editorial rigor in a speculative world: scientific serif/sans + engineered imagery.",
 "Magazine grid; imagery windows into another world.",
 "Strict editorial grid.",
 "Technical sans + tabular figures; specimen-style labels.",
 "Cool neutrals + one biosignal accent (green/amber).",
 "Specimen-like renders (drones, organisms), annotated.",
 "Measurement ticks, annotation callouts, section glyphs.",
 "Laboratory margins.",
 "Clean; slight sensor-noise overlay.",
 ["tech magazines","research posters","product futuring"],
 ["movie-poster drama (this is editorial, not key art)","decorating with random HUDs"])

CATS = {"modern": "Modern & Editorial", "experimental": "Experimental & Artistic",
        "commercial": "Commercial & Advertising", "historical": "Historical & Cultural",
        "digital": "Digital & Futuristic"}

def render(slug, d):
    uses = ", ".join(d['uses'][:3])
    mistakes = ", ".join(d['mistakes'][:2])
    return f"""# {d['fa']} — {slug}
**Category:** {CATS[d['cat']]} · **Idea:** {d['summary']}

- **Composition:** {d['comp']}
- **Grid:** {d['grid']}
- **Typography:** {d['typo']}
- **Color behavior:** {d['color']}
- **Image treatment:** {d['image']}
- **Shape language:** {d['shape']}
- **White space:** {d['space']}
- **Texture:** {d['texture']}
- **Suitable for:** {uses}
- **Common mistakes:** {mistakes}

Persian notes: keep RTL structure (`dir="rtl"`, logical properties) in every
style — even brutalism and cyberpunk. Style is the voice; RTL is the grammar.
"""

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    index = ["# Style Library Index\n",
             "42 style grammars. Each file defines composition, grid, typography,",
             "color behavior, image treatment, shape language, white space, texture,",
             "use cases and common mistakes. Pick a primary style; combine only with",
             "a clear lead style.\n"]
    for cat_key, cat_title in CATS.items():
        index.append(f"\n## {cat_title}\n")
        for slug, d in S.items():
            if d["cat"] != cat_key:
                continue
            (OUT / f"{slug}.md").write_text(render(slug, d), encoding="utf-8")
            index.append(f"- [`{slug}.md`]({slug}.md) — {d['fa']}: {d['summary']}")
    (OUT / "INDEX.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    print(f"wrote {len(S)} style files + INDEX.md")

if __name__ == "__main__":
    main()
