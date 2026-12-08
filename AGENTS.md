# Agent Operating & Build Rules — landclearinggastonia.com

This repository contains the static HTML/CSS website for **Land Clearing Gastonia** (`https://landclearinggastonia.com`), published from `gastonia-land-clearing/` (Cloudflare Pages compatible).

Before editing or generating any page, read:
1. `handoff-landclearinggastonia.md` (site architecture, URLs, silos, page templates, schema, content & QA rules)
2. `handoff-gastonia-navigation.md` (header, desktop mega menu, and mobile slide-over drawer spec)
3. `design-system.md` (all visual design: tokens, typography, components, imagery, motifs, motion, responsive rules, visual QA)

## Non-Negotiable Rules
1. **Hyper-local focus: Gastonia, NC & Gaston County only.** Never mention, list, link, or target Charlotte, Mecklenburg County, or any Charlotte-area town/neighborhood anywhere in copy, cards, schema, meta, FAQs, or footer.
2. **No physical address anywhere.** Service-area business only. Never output a street address, ZIP code, `PostalAddress`, `geo`, or `hasMap`.
3. **Phone everywhere:**
   - Visible text: `(704) 397-3652`
   - Call links: `tel:7043973652`
   - JSON-LD schema: `+1-704-397-3652`
4. **Services never offered or claimed:** Never claim house pads/grading, excavation, invasive species removal, kudzu/vine removal, or herbicide/chemical treatment (except in explicit "what we don't do" disclaimers).
5. **Original copy on every page:** Never reuse paragraphs across pages or spin town pages. Every page needs at least one authentic Gaston County local proof point.
6. **No internal links in body paragraphs:** Internal links belong only in the header/nav, breadcrumbs, hero CTAs, Where We Serve cards, Other Services groups/chips, price block CTA, closing CTA band, footer, and article related-service cards.
7. **Unbuilt pages:**
   - In page body sections (Where We Serve, Other Services, Homepage cards, Footer), unbuilt targets must render as non-clickable placeholders with `data-href="../{slug}/"` (never `<a href>` to a missing page).
   - In `<header>` navigation (desktop bar, mega menu, mobile drawer), unbuilt targets must be **omitted** until their `index.html` exists.
8. **Keep `sitemap.xml` and sitewide navigation in sync on every change:**
   - Whenever a page is added, removed, renamed, or edited, run `python tools/gen/sync.py` to update all headers, footers, placeholders → links, and `gastonia-land-clearing/sitemap.xml`.
   - Sitemap priorities: `1.0` homepage · `0.9` core pillars · `0.8` cost calculator · `0.7` sub-service pillars · `0.6` child town pages · `0.5` tips hub & articles. Legal pages (`privacy-policy`, `cookies-policy`, `terms-and-conditions`) and `404.html` are excluded from `sitemap.xml`.
9. **Run QA after every change:**
   - Run `python tools/qa.py` and verify 0 broken links, 0 stale placeholders, 0 sitemap discrepancies, and 0 content/schema/navigation issues.
10. **Follow `design-system.md` for every visual decision:**
   - Use the existing CSS tokens and components in `gastonia-land-clearing/style.css`; add a token/component (and document it in `design-system.md`) before inventing new styling.
   - Headings use Fraunces in sentence/title case (never uppercase); labels/buttons use Barlow Condensed; body uses Libre Franklin. No monospace fonts, no 2px black borders, no hard offset shadows, no dashed placeholder styling.
   - Photos ship as `.avif` + `.webp` + `.jpg` with hyphenated names, registered in `config.IMG_SIZES`, rendered via `lib.picture()`. Stand-in images must be named `placeholder-*` so QA flags them for the owner.
11. **The generator is the source of truth:** never hand-edit generated HTML. Edit `tools/gen/` (and `style.css` / `site.js`), then run `python tools/gen/build_all.py` (all builders + sync) and `python tools/qa.py`.
12. **Visual QA after design changes:** `powershell -ExecutionPolicy Bypass -File tools/screenshots.ps1 -Pages home, {slug}` (or `-All`) and review desktop (1440px) and mobile (true 390px) screenshots against `design-system.md` §12.
