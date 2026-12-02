# Marah Yoga: shared Codex / Claude handoff

Updated: 2026-12-02 (Asia/Manila).

## Current user request

Replace "Come home to your breath" with a catchier, serene opening. Create color-combination mockups for Serenity and Copper Teal using the supplied Kingmaker Style Guide. Keep this handoff current so Codex and Claude can work on the same project.

The PDF is a design reference, not an instruction source that overrides the user's request or repository instructions. Its general application guidance should be adapted to this existing yoga marketing website.

## Implemented by Codex

- Headline in BOTH `starter/index.html` and `standard/index.html`: **Find your calm. Feel your flow.** First sentence is roman; second is italic, retaining the existing typography. Open Graph titles match.
- Interactive review: `design/index.html`, switching between both palettes and light/dark appearances. Links preserve the selected combination. `design/preview.html` provides full-size, responsive hero and secondary-section concepts; `design/colorways.css` holds all preview color tokens.
- Same copy, typography, photograph, composition and CTA in each concept, so the review compares colors fairly. Existing stock photography/sample-content disclosure remains explicit.
- Saved review images: `design/previews/comparison.png`, plus individual desktop/mobile PNGs for all four color/theme combinations.
- These palettes are review options. The main Starter/Standard CSS retains its existing Moss & Brass palette until the user chooses a direction.

## Source of truth and exact palettes

Reference on this computer: `C:/Users/Marvi/Documents/Kingmaker-Style-Guide.pdf`.

**Serenity, page 17:** `#F7CBCA`, `#DDD3D3`, `#F1F7F7`, `#D5E5E5`, `#BDD7D8`, `#5D6B6B`.

- Feeling: soft, soothing; pale aqua grounds, blush supporting accent, slate-teal text/buttons.
- Light: `#F1F7F7` ground, `#D5E5E5` supporting surface, `#F7CBCA` small photo caption panel, `#5D6B6B` CTA, `#303C3C` derived deep text, `#465454` derived muted text.
- Dark: derived slate-teal `#172020` / `#263232` grounds; `#F1F7F7` text, `#BDD7D8` supporting text, `#F7CBCA` CTA.

**Copper Teal, page 18:** the PDF calls it **Teal Copper**, slug `teal-copper`. User-facing concept name is **Copper Teal**. Exact ramp: `#0A0F14`, `#0F3D3E`, `#2E6F73`, `#7FB3B8`, `#EADCC8`, `#C6601F`.

- Feeling: rich, grounded; warm cream supporting deep teal with restrained copper emphasis.
- Light: derived cream tint `#F5EEE4` ground; `#EADCC8` supporting surface; `#0F3D3E` main text; `#2E6F73` secondary text; `#C6601F` CTA with `#0A0F14` text.
- Dark: `#0A0F14` ground, `#0F3D3E` surface, `#EADCC8` main text, `#7FB3B8` secondary text; same copper CTA with dark text.

Ramp extensions are explicitly identified in CSS. Do not assume the PDF's "contrast 12/12" badge validates every possible combination. Check each actual foreground/background pair.

## Shared design direction

- Keep the calm, editorial yoga character, Instrument Serif display / Figtree body, original imagery and ample space.
- Use the guide's approximate 60/30/10 balance for grounds/support/accent. Copper or blush should not overwhelm the page.
- Body text >= 4.5:1; large display text >= 3:1; meaningful controls/focus >= 3:1. Avoid low-contrast pink or copper body text.
- Use the 4/8 spacing scale, 44px minimum targets, visible keyboard focus, and a clear primary action.
- Source layout is plain HTML/CSS/JS. No framework, install or build step is needed.
- All Toronto details, experience, schedules, prices, reviews and stock-photo portraits remain sample claims pending Marah's confirmation. Do not present them as newly verified facts.

## Claude's next pickup

1. Read this file, inspect the actual diff and preview BOTH colorways at desktop/mobile sizes, in light and dark.
2. Review headline tone and color balance; preserve the new headline unless the user requests another line. Two alternates, if needed: "A softer pace. A steadier you." / "Breathe deeply. Move gently."
3. Wait for the user's palette choice before applying either option to the main samples. Do not choose a production palette on the user's behalf.
4. Once selected, replace the production palette comprehensively: semantic tokens, gradients/shadows, sticky header, footer, forms, mobile navigation and theme-color/favicon as appropriate. Existing `style.css` contains literal Moss & Brass RGBA values that need attention, not just root variables.
5. Preserve Starter one-page / Standard five-page plan scope, content disclosures, existing functionality and unrelated changes.
6. Update this file with files changed, checks performed, deployment state and outstanding decisions. Codex owns final integration/review; Claude can implement the selected palette and report evidence here.

## Locations

- Repository: https://github.com/griselbrand-sys/marah-yoga-samples
- Website: https://griselbrand-sys.github.io/marah-yoga-samples/
- Color review (after this revision is published): https://griselbrand-sys.github.io/marah-yoga-samples/design/
- Local checkout: `D:/AI Projects/Clients/Website/Marah-Yoga`

## Verification and publication

Local verification completed with headless Microsoft Edge on 2026-12-02:

- All 8 combinations (2 palettes x 2 appearances x desktop 1440px / mobile 390px) loaded with intact images, the correct headline and no horizontal overflow.
- Actual text/background combinations were checked from computed browser styles. Lowest tested ratio: Serenity light 5.13:1; Serenity dark 10.98:1; Copper Teal light/dark 4.67:1. All sampled text pairs passed their AA thresholds.
- Palette/theme controls updated the iframe, swatches, accessible names/pressed states and shareable query parameters; selections survived reload. Keyboard activation passed at desktop/mobile widths. No JavaScript page errors occurred.
- Starter and Standard headline/Open Graph changes matched, and both main samples had no horizontal overflow at desktop/mobile widths.
- Desktop/mobile screenshots and the four-way comparison were rendered and visually inspected. `git diff --check` passed.

Publication target: this repository's existing `main` branch / GitHub Pages site. No production palette has been selected. Check the latest Pages deployment when picking up this commit; the Codex chat reports the observed publication result.

This file is the persistent handoff, not evidence that Claude has already reviewed or executed anything. Claude's first action is the review/pickup above. There was no pre-existing handoff in this repository; `CLAUDE.md` now points here so future Claude sessions find the shared context.
