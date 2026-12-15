# Marah Core and Flow: shared Codex / Claude handoff

Updated: 2026-12-15 (Asia/Manila). Read this first, then the "Next pickup" list.

## Status on 2026-12-15 (start here)

The project has moved from samples to a real build.

- **Marah chose the Starter package and signed the agreement.** Build only the Starter site: **one scrolling page, up to 6 sections, up to 12 images and 1,200 words, one inquiry form plus a link to her existing booking tool.** Standard, Serene and Copper Teal stay online as samples only; do not extend them.
- **Marvin cleared the start of work.** He confirmed Serene and Copper Teal were two colorways of one design Marah saw. He requested five fresh Starter previews. That supersedes the earlier three-preview pickup note in AGENTS.md. Keep all older samples intact.
- **Five fresh previews are ready for review.** The remaining decision is which design Marah wants to develop. Revisions within the selected direction and Starter scope are unlimited until approval.
- **Also promised:** a simple content editor (CMS) for her classes, schedule, prices and photos at no subscription cost; desktop and mobile layouts; search basics (titles, descriptions, image alt text, sitemap, Google Search Console once she grants access); connecting her domain with HTTPS; launch checks of every link and the form; a 30-minute handover. Anything else (extra pages, booking calendar setup, payments, newsletter, copywriting, logo) is paid extra: tell Marvin, do not build it.
- **Her real content has arrived.** Marvin's private copy of her questionnaire is outside this public repo, on his computer at `D:/Projects/CLIENT PROJECTS/Websites/001-Marah-Yoga-2026-Claude/client/questionnaire-answers.md` (PDF beside it). Use it for the copy. Summary of what it says:
  - Site name "Marah | Core & Flow". She teaches **yoga and Mat Pilates** in the **San Gabriel Valley, California**: private 1-on-1 (in-home or private studio) and small groups.
  - 7 years teaching yoga, 3 years Mat Pilates, 200-hour Ashtanga-Vinyasa training, Registered Yoga Teacher (RYT) with Yoga Alliance.
  - Visitors should send a message or booking inquiry first. Availability Monday to Saturday, 7am to 7pm.
  - Photos come from her Instagram and Facebook and her phone; she will send her logo.
  - Style: warm, grounding, calm, welcoming; not clinical or flashy. Colors: warm cream / ivory and soft beige backgrounds, espresso / warm brown text and accents, light sage green, muted blush pink accent.
- **Contact details:** her inquiry email and social handles are in the questionnaire. Put them on the site only when building her real Starter page, not in this handoff. No domain yet.
- **Do not commit private documents.** The proposal, agreement, invoices, payment details and Marvin's address live only in Marvin's project folder, never in this public repo.

## Update by Claude, 2026-12-14

- Client facts changed: Marah lives in **California, USA**, not Canada. Her site is **Marah Core and Flow**.
- Canonical pages now say California and the US: titles, eyebrow, About copy, US dollar prices, American Red Cross, en-US, US spelling ("practice", "favorite"). Placeholder park is "Lakeside Park". Logo reads "Marah / Core & flow".
- Second pass the same day: American English throughout ("Inquire", "inquiry", "Center"; anchors are now `#inquire` on Starter and `#inquiry` on Standard Contact, with CSS and JS renamed to match). Marah has not supplied a domain, email or social handles yet, so those show "To be confirmed". Do not invent them.
- `design/index.html` and `design/preview.html` were edited by hand to match (brand, California, en-US).
- The canonical source on Claude's side is `D:/Projects/CLIENT PROJECTS/Websites/001-Marah-Yoga-2026-Claude/site` (Standard pages built by `src/build_standard.py`). Its `src/deploy.sh` now resets to origin/main, copies site/ over it without deleting anything, runs `tools/build-color-samples.py`, then pushes. Codex's headline, hub links and colour-link CSS were ported into that source first.
- Word counts after the change: Starter 663 / 1,200, Standard 1,957 / 2,500.

## Implemented by Codex

- Headline in BOTH `starter/index.html` and `standard/index.html`: **Find your calm. Feel your flow.** First sentence is roman; second is italic, retaining the existing typography. Open Graph titles match.
- Interactive review: `design/index.html`, switching between both palettes and light/dark appearances. Links preserve the selected combination. `design/preview.html` provides full-size, responsive hero and secondary-section concepts; `design/colorways.css` holds all preview color tokens.
- Same copy, typography, photograph, composition and CTA in each concept, so the review compares colors fairly. Existing stock photography/sample-content disclosure remains explicit.
- Saved review images: `design/previews/comparison.png`, individual desktop/mobile PNGs for all four exploration combinations, and `design/previews/site-{original,serene,copper-teal}.png` from the complete websites.
- Three complete sample websites now coexist: original root (Moss & Brass), `serene/` (Serenity), `copper-teal/` (Teal Copper). Each includes a plan-selection hub, the full Starter scrolling page and all five Standard pages. Every plan page's sample bar links to Starter/Standard in the SAME color version.
- All three hubs have explicit View Starter / View Standard links and a three-way Original / Serene / Copper Teal navigation.
- `assets/css/colorways.css` applies colors throughout the two new websites: class/schedule sections, forms, gallery, quotes, headers, mobile menus/booking bar, footer, gradients/shadows and CTA states. Each new theme has its own favicon and theme-color metadata. The original palette remains available at the original routes.
- Deterministic `tools/build-color-samples.py` generates the 14 themed HTML files from the 7 canonical original HTML files. Edit canonical content, then run `python tools/build-color-samples.py`; do not hand-edit generated pages. Theme assets are shared, not copied.

## Source of truth and exact palettes

Reference on this computer: `C:/Users/Marvi/Documents/Kingmaker-Style-Guide.pdf`.

**Serenity, page 17:** `#F7CBCA`, `#DDD3D3`, `#F1F7F7`, `#D5E5E5`, `#BDD7D8`, `#5D6B6B`.

- Feeling: soft, soothing; pale aqua grounds, blush supporting accent, slate-teal text/buttons.
- Light: `#F1F7F7` ground, `#D5E5E5` supporting surface, `#F7CBCA` small photo caption panel, `#5D6B6B` CTA, `#303C3C` derived deep text, `#465454` derived muted text.
- Dark: derived slate-teal `#172020` / `#263232` grounds; `#F1F7F7` text, `#BDD7D8` supporting text, `#F7CBCA` CTA.

**Copper Teal, page 18:** the PDF calls it **Teal Copper**, slug `teal-copper`. User-facing concept name is **Copper Teal**. Exact ramp: `#0A0F14`, `#0F3D3E`, `#2E6F73`, `#7FB3B8`, `#EADCC8`, `#C6601F`.

- Feeling: rich, grounded; warm cream supporting deep teal with restrained copper emphasis.
- Light: derived cream tint `#F5EEE4` ground; `#EADCC8` supporting surface; `#0F3D3E` main text; `#2E6F73` secondary text; `#C6601F` CTA with `#0A0F14` text.
- Full website refinement: muted text uses derived teal `#285F63`, so small text also passes AA on the darker `#EADCC8` supporting surface. On-dark supporting text uses derived teal tint `#B6D2D4`.
- Dark: `#0A0F14` ground, `#0F3D3E` surface, `#EADCC8` main text, `#7FB3B8` secondary text; same copper CTA with dark text.

Ramp extensions are explicitly identified in CSS. Do not assume the PDF's "contrast 12/12" badge validates every possible combination. Check each actual foreground/background pair.

## Shared design direction

- Keep the calm, editorial yoga character, Instrument Serif display / Figtree body, original imagery and ample space.
- Use the guide's approximate 60/30/10 balance for grounds/support/accent. Copper or blush should not overwhelm the page.
- Body text >= 4.5:1; large display text >= 3:1; meaningful controls/focus >= 3:1. Avoid low-contrast pink or copper body text.
- Use the 4/8 spacing scale, 44px minimum targets, visible keyboard focus, and a clear primary action.
- Source layout is plain HTML/CSS/JS. No framework, install or build step is needed.
- Until her real content replaces it, the sample text, schedules, prices, reviews and stock-photo portraits are placeholders. Replace them with her questionnaire answers; do not invent credentials, prices or reviews she has not given.

## Next pickup (Codex or Claude)

1. Marvin shares the [comparison gallery](https://griselbrand-sys.github.io/marah-yoga-samples/previews/) and collects one preferred direction and a consolidated change list. Do not assume approval or that these are the contractual replacement round.
2. Request original logo files, up to 12 approved photos, permission to show any students, existing booking URL, domain choice, approved public contact links, and any schedule or pricing updates. Ask for account invitations when needed. Keep all private responses outside Git.
3. Build the selected single production page. Connect the inquiry service and existing booking link, confirm privacy copy, configure the subscription-free editor, complete search and domain setup, test delivery and links, and arrange handover. Never use live inquiry data to test.
4. Keep this handoff current. Separately update the private project through the paired tracker workflow.

## Starter preview delivery, 2026-12-15

| Preview | Direction | Review URL |
| --- | --- | --- |
| 1 | Morning Light, an ivory layout with an arched photo | [Preview 1](https://griselbrand-sys.github.io/marah-yoga-samples/previews/1/) |
| 2 | Open Air, a forest backdrop with manual photo controls | [Preview 2](https://griselbrand-sys.github.io/marah-yoga-samples/previews/2/) |
| 3 | Soft Bloom, blush and paired portraits | [Preview 3](https://griselbrand-sys.github.io/marah-yoga-samples/previews/3/) |
| 4 | Studio Rhythm, a sage layout with desktop side navigation | [Preview 4](https://griselbrand-sys.github.io/marah-yoga-samples/previews/4/) |
| 5 | Afterglow, espresso with a two-photo spread | [Preview 5](https://griselbrand-sys.github.io/marah-yoga-samples/previews/5/) |

- Edit public preview copy and structure in `tools/build-previews.py`, then run it with Python 3.9+. It only renders the new preview pages and gallery. Styling, behavior, local fonts, cover screenshots and [sources](previews/SOURCES.md) live under `previews/`. The older sample generator and all original sample routes are unchanged.
- Each review page has five navigation links, six sections, 3–8 photos, under 660 words including expanded answers and one inquiry form. The form validates and displays a local preview without sending or storing entries. All contact, booking and domain details are unconfirmed on these pages. Pages request no indexing.
- Local checks in Edge at 1440 × 900 and 390 × 844 included visual review of opening and full-page screenshots, links and fragment targets, image loading, JavaScript errors, overflow, 44px targets, keyboard focus, menu and accordion controls, gallery controls, form validation and demo submission. Axe WCAG A/AA checks passed. Sampled background pixels behind text on all Open Air slides after strengthening mobile contrast. Additional width checks at 320, 768, 1001 and 1280px passed.
- GitHub Pages deployed `56688a6` from main. The gallery and all five URLs returned HTTP 200 with HTML matching the local build. A shared stock image returned a transient 503 during the first browser pass. The image returned 200 on recheck and the full live browser suite passed on rerun. Both staged and working tree `git diff --check` passed.

## Earlier pickup notes (color samples, still valid for how the repo works)

1. Read this file, inspect the actual diff and preview BOTH colorways at desktop/mobile sizes, in light and dark.
2. Review headline tone and color balance; preserve the new headline unless the user requests another line. Two alternates, if needed: "A softer pace. A steadier you." / "Breathe deeply. Move gently."
3. Preserve all THREE complete sample versions and within-theme Starter/Standard navigation. The user has explicitly requested simultaneous color versions; do not revert to hero-only mockups or a single palette switcher.
4. For content or layout updates, edit the canonical originals and regenerate the themed copies. For palette refinements, edit `assets/css/colorways.css`; preserve the original look in `assets/css/style.css`. The separate `design/` review remains useful for light/dark exploration but is not a substitute for the three complete websites.
5. Preserve Starter one-page / Standard five-page plan scope, content disclosures, existing functionality and unrelated changes.
6. Update this file with files changed, checks performed, deployment state and outstanding decisions. Codex owns final integration/review; Claude can implement the selected palette and report evidence here.

## Locations

- Repository: https://github.com/griselbrand-sys/marah-yoga-samples
- Website: https://griselbrand-sys.github.io/marah-yoga-samples/
- Serene website: https://griselbrand-sys.github.io/marah-yoga-samples/serene/
- Copper Teal website: https://griselbrand-sys.github.io/marah-yoga-samples/copper-teal/
- Color review (after this revision is published): https://griselbrand-sys.github.io/marah-yoga-samples/design/
- Claude's working copy: `D:/Projects/CLIENT PROJECTS/Websites/001-Marah-Yoga-2026-Claude/.deploy` (a clone of this repo). Its sources in `site/` and `src/` mirror the canonical pages here; this repo is the source of truth.

## Verification and publication

Local verification completed with headless Microsoft Edge on 2026-12-02:

- All 8 combinations (2 palettes x 2 appearances x desktop 1440px / mobile 390px) loaded with intact images, the correct headline and no horizontal overflow.
- Actual text/background combinations were checked from computed browser styles. Lowest tested ratio: Serenity light 5.13:1; Serenity dark 10.98:1; Copper Teal light/dark 4.67:1. All sampled text pairs passed their AA thresholds.
- Palette/theme controls updated the iframe, swatches, accessible names/pressed states and shareable query parameters; selections survived reload. Keyboard activation passed at desktop/mobile widths. No JavaScript page errors occurred.
- Starter and Standard headline/Open Graph changes matched, and both main samples had no horizontal overflow at desktop/mobile widths.
- Desktop/mobile screenshots and the four-way comparison were rendered and visually inspected. `git diff --check` passed.

Complete three-website verification:

- All 21 pages (3 websites x hub/Starter/5 Standard pages) passed at 1440px and 390px: 42 page/viewport checks, HTTP 200, no horizontal overflow and no JavaScript page errors.
- Every hub's explicit Starter/Standard links and three-color navigation resolve correctly. Every plan page's Starter/Standard sample-bar links remain within the selected color version. Actual click-through from hub to Standard to Starter passed for all three versions.
- All local linked pages/assets exist. The generator produced exactly 14 themed documents and passed local target validation; repeated generation was deterministic. It only writes its known generated documents and does not delete other files.
- Actual visible text/background combinations across all 14 themed pages passed AA checks. A Copper Teal secondary-text issue on cream was fixed with the documented darker teal shade.
- Mobile menus opened/closed correctly and booking demo notices worked in both new websites. Desktop/mobile opening views and themed classes/contact sections were rendered and visually reviewed.
- `git diff --check` passed. Original content/disclosures and demo-only forms/booking behavior are preserved.

Published to the existing `main` branch / GitHub Pages site. Initial headline/design-review revision: `82061c4`. Complete three-website source revision: `43dd290`; its [Pages deployment](https://github.com/griselbrand-sys/marah-yoga-samples/actions/runs/46788408518) completed successfully. Codex verified HTTP 200 and current headline/palette content on all 9 live hub/Starter/Standard-home URLs on 2026-12-02. This handoff-only update follows that source deployment.

This file is the persistent handoff, not evidence that Claude has already reviewed or executed anything. Claude's first action is the review/pickup above. There was no pre-existing handoff in this repository; `CLAUDE.md` now points here so future Claude sessions find the shared context.
