# DESIGN SYSTEM: landclearinggastonia.com

> **Audience:** an LLM coding agent (or a developer) building or editing pages for Land Clearing Gastonia.
> **Scope:** everything about **how the site looks and feels**: brand direction, tokens, typography, components, imagery, motifs, motion, responsive rules, accessibility and visual QA.
> **Companions:** `handoff-landclearinggastonia.md` (structure, URLs, content, schema, QA) and `handoff-gastonia-navigation.md` (menu structure and behavior). Where those docs say "per the design system", this is the document they mean.
> **Priority:** structure/URLs/links/schema/content → follow the handoffs. Appearance → follow this document.
> **Superseded:** the original bundled mockup `Land Clearing Gastonia Homepage.html` (uppercase condensed headings, 2px black borders, hard offset shadows, monospace labels) is **legacy**. Don't copy its styling.

**Implementation lives in:** `gastonia-land-clearing/style.css` (all tokens and components), `gastonia-land-clearing/fonts/fonts.css`, `gastonia-land-clearing/site.js` (menus, forms, scroll reveal), and the generator in `tools/gen/` (`lib.py` renderers, `build_*.py` page builders, `flora_svg.py`, `make_contours.py`). **The generator is the source of truth:** never hand-edit generated HTML; edit the generator, then rebuild (§11).

---

## 1. Brand direction

**Audience:** landowners in Gastonia and Gaston County: Piedmont and Blue Ridge foothills people, many with rural, working-land and Appalachian roots. Homeowners, builders, acreage and farm owners.

**What "premium" means to them:** earned trust and craftsmanship, not glossy corporate polish. Think heritage outdoor brands, National Park signage, a well-made tool. Calm, sturdy, honest, local.

| Do | Don't |
|---|---|
| Warm serif headlines in sentence case | ALL-CAPS shouting headlines everywhere |
| Earth palette: forest green, red clay, harvest gold, cream | Neon, pure black/white, stock "corporate blue" |
| Thin hairline borders, soft shadows, rounded corners | 2px black borders, hard offset "neo-brutalist" shadows |
| Real photos of the machine, the land, finished work | Stock photos of smiling models in clean hard hats |
| Topographic contours, botanical line drawings | Plaid, wood-plank textures, cartoon mountains, Mason jars, banjo clichés |
| Plain-spoken, neighborly copy ("We walk it first.") | Hype, "y'all" gimmicks, condescending folksiness |
| One clear primary action (estimate/call) per view | Many competing loud buttons |

---

## 2. Color tokens (`:root` in `style.css`)

Use the CSS variables. Never hard-code new hex values in components; add a token first.

| Token | Hex | Use |
|---|---|---|
| `--green` | `#1F3A2B` | Primary brand; headings on light; dark sections |
| `--green-dark` | `#16301F` | Hover/pressed on green |
| `--green-deep` | `#14251B` | Hero base, topbar, footer, photo-band base |
| `--clay` | `#B5532E` | Primary CTA, links, accents, icons |
| `--clay-dark` | `#8E3B26` | CTA hover, eyebrows on light |
| `--clay-bright` | `#D9703F` | Small accent rules on dark |
| `--gold` | `#E4A64A` | Accents on dark only (eyebrows, tagline, step rings, art) |
| `--ochre` | `#C98A2B` | "soon" micro-labels |
| `--moss` | `#5E7A3A` | Secondary accent (notes, brush silo) |
| `--cream` | `#EFE8DA` | Page background; text on dark |
| `--light` | `#F6F1E6` | Alternate light section |
| `--sand` | `#E6DDCB` | "Where We Serve" sections (with dark contours) |
| `--paper` | `#FFFDF8` | Card/form surfaces (warm white; avoid pure `#FFF` surfaces) |
| `--rule` / `--rule-soft` | `#D6CCB8` / `#E3DACA` | Hairline borders and dividers |
| `--ink` | `#1B1A17` | Strongest text |
| `--body` | `#3D3A33` | Body copy |
| `--muted` / `--muted-light` | `#5B554A` / `#6B6355` | Secondary text, placeholders |
| `--on-dark` | `#D8D2C4` | Body copy on dark |
| `--cream-bright` | `#FBF7EE` | Headlines and emphasis text on dark (H1/H2/H3, `.page-header__title`, photo-band quote). Use the token, never the raw hex |

Silo accents (from `config.py`): Land = clay, Forestry = green, Brush = ochre/moss. Used for small tags and the left border of mega-menu pillar cards only.

**Contrast:** body text ≥ 4.5:1. Gold is for dark backgrounds only; never gold text on cream.

---

## 3. Typography

Self-hosted in `fonts/` and declared in `fonts/fonts.css`. That file is loaded with `<link>` (never `@import`), and the two main files are preloaded by `lib.render_head()`. Paths inside `fonts.css` are **relative to the `fonts/` folder** (`url("fraunces-latin.woff2")`, not `url("fonts/...")`).

| Token | Family | Weights | Role |
|---|---|---|---|
| `--font-display` | **Fraunces** (variable, optical size) | 500–700, italic 500 | H1, H2, H3, card titles, FAQ questions, prices, phone in footer, taglines/quotes (italic) |
| `--font-label` | **Barlow Condensed** | 600, 700 | Buttons, eyebrows, breadcrumbs, tags, badges, small uppercase labels |
| `--font-body` | **Libre Franklin** (variable) | 400–700 | Body copy, nav links, form labels and inputs |

Rules:
- **Headings are sentence case or title case as written; never `text-transform: uppercase` on Fraunces.** Uppercase is only for `--font-label` elements.
- Fraunces weight 600 for headings, `letter-spacing: -0.015em` to `-0.025em` at large sizes, `line-height` 1.0–1.2, `text-wrap: balance`.
- Italic Fraunces (500, gold on dark / clay on light) is the "voice" accent: the homepage tagline, price unit, reason numbers, latin plant names. **Exception:** the photo-band quote is italic Fraunces in `--cream-bright` (not gold) because it sits on a photo, where gold loses contrast; its sub-line uses `--cream`.
- Keep H2s to **2 lines max** on desktop. Put keyword detail in the lead paragraph instead.
- Don't add DM Mono or any monospace font back (it read as "tech startup").

Type scale (already in CSS):

| Element | Size |
|---|---|
| Home H1 `.svc-hero__title--home` | `clamp(46px, 6.6vw, 92px)` (mobile 42–54px) |
| Service H1 `.svc-hero__title` | `clamp(38px, 5vw, 66px)` (mobile 32–40px) |
| Section H2 `.section-title` | `clamp(30px, 3.7vw, 50px)` |
| Card titles | 20–28px |
| Eyebrow `.eyebrow` | 14.5px, `letter-spacing: .16em`, uppercase |
| Body | 16–17.5px, `line-height` 1.65–1.75 |

---

## 4. Shape, depth and spacing

| Token | Value | Use |
|---|---|---|
| `--radius-sm` | 6px | Buttons, small controls |
| `--radius` | 10px | Cards (area, reason, figure, mega pillar) |
| `--radius-lg` | 16px | Large cards (silo, flora, form, price, group, hero photo card) |
| pills | `999px` | Chips, badges, area pills |
| `--shadow-sm` | soft, low | Resting cards |
| `--shadow` | soft, medium | Hover state; section form/price cards |
| `--shadow-lg` | soft, deep | Hero form, hero photo card, mega menu, drawer |
| `--ease` | `cubic-bezier(.22,.61,.36,1)` | All transitions |

- Borders are **1px hairlines** (`--rule-soft` / `--rule`, or `rgba(31,58,43,.28–.35)` for outlined controls). No 2px ink borders, no offset shadows.
- Container: `max-width: 1240px`, side padding `clamp(20px, 4vw, 48px)`; narrow container 880px.
- Section padding: `clamp(64px, 8vw, 112px)` (56px on phones).
- Card hover: `translateY(-3px)` + `--shadow`. Image inside a card zooms to `scale(1.045)` on hover.

---

## 5. Components (class names are the API; reuse them)

### Buttons
- `.btn.btn--primary`: clay fill, white label, inset bottom shade, lifts on hover. **One primary per view.**
- `.btn.btn--ghost-light` (on dark) / `.btn.btn--ghost-dark` (on light): outlined secondary, usually the phone call.
- Sizes: `.btn--sm`, `.btn--lg`, `.btn--block`. Labels use `--font-label` uppercase.

### Header / navigation
Structure and behavior come from `handoff-gastonia-navigation.md`. Appearance:
- Topbar `--green-deep`; hidden at ≤640px (the mobile sticky bar carries the phone).
- Sticky header: translucent cream with backdrop blur and a hairline bottom border. Logo 156px (124px mobile).
- Nav links: Libre Franklin 600; animated clay underline on hover/current.
- Mega menu: `--paper` panel with `--shadow-lg`; pillar cards are hairline cards with a 3px silo-accent left border.
- Drawer: `--paper`, hairline rows, rounded tiles with a contour texture.
- **Mobile nav breakpoint: `max-width: 1024px`** (keep `site.js` `matchMedia` in sync).

### Hero `.svc-hero`
- Background photo + `.svc-hero__overlay`. Service pages use a left-weighted dark gradient (copy left, form right). The homepage (`.svc-hero--home`) uses a **lighter** overlay so the landscape shows.
- Order: breadcrumb (service pages) → eyebrow + short rule → H1 → (home: italic tagline) → lead → actions → check list.
- Right column: the estimate `.form-card` on service pages (required above the fold by the handoff); the `.hero-rig` photo card on the homepage.
- `.hero-rig`: a rounded photo card with `--shadow-lg`, a 4:3 photo and a `--paper` caption (`.hero-rig__label` in Fraunces). Optional `.hero-rig__thumbs` row for two extra views.
- `.check-badge`: small gold ring with a check, inline with hero check items.

### Estimate form `.form-card`
`--paper` surface, 16px radius, 4px clay→gold gradient top edge, Fraunces title, 1px inputs with a green focus ring (`font-size: 16px` to prevent iOS Safari tap-zoom; `.form-card__grid` collapses to 1 column at ≤640px). Required fields (`Full Name`, `Phone`) carry a clay `.form-card__req` asterisk; while submitting, the button switches to `"Sending Request…"` (`aria-busy="true"`, reduced opacity). Markup comes from `lib.render_form_card()`. Never fork it.

### Trust bar `.svc-trust`
Paper strip with four items separated by hairlines. Each item has a thin-line SVG icon (`lib.trust_icon(i)`: person, shield, clipboard, leaf), a Fraunces title and a muted sub-line.

### Process `.svc-steps`
Four steps. Each `.svc-step__num` is a **gold ring with the number** (Barlow Condensed). A dashed gold "trail" connects steps on desktop (hidden ≤1100px, where the grid becomes 2-up, then 1-up ≤640px). Step titles use Fraunces in cream, on a dark contour section.

### Cards
- `.silo-card` (homepage services): photo top, pill badge, `.silo-card__head` (Fraunces title + `.silo-card__icon` thin-line SVG badge from `lib.silo_icon()`), blurb, `.silo-card__groups` (2 categorized `.silo-card__group` blocks with `--font-label` `.silo-card__group-label` headings and `.silo-card__subs` high-contrast chips), and label-font CTA (`&nbsp;&rarr;` keeps the arrow attached).
- `.area-card` (Where We Serve / service areas): tag (label font), Fraunces name, meta, link row.
- `.svc-group` + `.svc-chip` (Other Services): rounded group card; chips are outlined pills that fill green on hover.
- `.svc-reason` (Why Choose Us): italic Fraunces number, Fraunces title.
- `.flora-card` (homepage field guide): colored top panel with contour texture, a **botanical line drawing** (`flora_svg.py`), italic latin name and Fraunces common name.
- `.price-card`: pill badge, Fraunces amount with italic unit, clay list markers, moss-edged note.
- `.svc-callout`: green contour card with Fraunces title and two buttons.
- `.svc-figure`: rounded photo with italic caption.

### Unbuilt-page placeholders (required by the handoff §5.5)
Placeholders must stay **non-anchor elements with `data-href`**, but they must look calm, not broken:
- `.svc-chip--proposed`: borderless muted text + tiny ochre "SOON" label (CSS `::after`).
- `.area-card--proposed`: translucent card, muted name, "Local page coming soon" footer (CSS `::after`).
- `.svc-group__head--proposed`, `.silo-card__cta--proposed`, `.price-card__cta--proposed`, `.site-footer__link--proposed`: reduced opacity / muted color.
- **Never** use dashed borders or wireframe styling for placeholders.

### FAQ `.svc-faq`
`<details>` rows with hairline dividers. Questions in Fraunces 18–21px (sentence case). The round +/− icon morphs on open, and the answer animates open via `::details-content` (progressive enhancement).

### Photo band `.photo-band` (homepage & core pillars)
A full-bleed photo with a bottom gradient, a large italic Fraunces quote (`--cream-bright`) and a short sub-line (`--cream`). Decorative, so it has **no links inside** and **no `aria-label`** (a label would turn it into a repeated named region landmark; the quote is ordinary content). The gradient runs transparent→0.78 from 30% on desktop; at ≤640px it shades the whole band (0.25→0.85) because the quote wraps to 3–4 lines. On the 3 core pillars, `lib.render_service_page()` renders it between section 6 (depth copy) and section 7 (other services) when `photo_band` (`{image, quote, sub}`) is present in the page data. **The band image must not appear anywhere else on that page** (hero or figures); `tools/qa.py` fails any page that renders the same photo twice. It may be reused on other page types only with **original copy for that page** (handoff §11) and only between skeleton sections, never replacing one.

### Compact page-header band `.page-header` (legal pages & 404)
A compact dark contour band (`--green` with `--contours-light`, moderate vertical padding) holding an `.eyebrow--gold`, a Fraunces H1 (`.page-header__title`), and an optional `.page-header__lead`, followed by narrow `.svc-prose` / actions on `--cream`.

> **404 paths:** Cloudflare Pages serves `404.html` at whatever URL was requested (e.g. `/foo/bar/`), so every asset and link on it is **root-relative** (`/style.css`, `/`, `/#estimate-form`). `lib.page_vars("404.html")` returns `("/", "/", "/#estimate-form")`; `tools/qa.py` fails any relative path in `404.html`, and `tools/screenshots.ps1` captures it on a nested missing URL through `tools/devserver.py`.

### Coverage map `.coverage-map` and `.map-ridge` (homepage)
A dark contour section (`.section--dark.coverage-map`) framing a service-area Google Map of Gastonia & Gaston County inside `.map-ridge__frame`. Inside the frame, `.map-ridge__viewport` clips the map `<iframe>` (shifted `top: -68px` to hide Google's top-left overlay card above the peaks) with a percentage-based `clip-path: polygon(...)` (`--map-ridge-shape`) traced after the twin-peak skyline of **Kings Pinnacle (1,705 ft)** and **Crowders Mountain (1,625 ft)** with stepped foothill pine shoulders on both sides, sitting atop a full-width `66px` attribution base bar (`--map-bar: 66px`) so Google's satellite preview, logo, pan controls, and Map Data credits are never sliced off. A `3px` Harvest Gold (`--gold`) rim is rendered via stacked `drop-shadow` filters on `.map-ridge__frame` plus an explicit `.map-ridge__frame::after` ring polygon (`--map-ridge-border-shape`) so mobile iOS Safari renders a crisp gold mountain outline. Above the peaks, `.map-ridge__legend` displays `--font-label` elevation tags (`KINGS PINNACLE · 1,705′` and `CROWDERS MTN · 1,625′`).

### Closing CTA `.svc-cta` and footer `.site-footer`
CTA band: green with light contours, Fraunces title, primary + ghost buttons. Footer: `--green-deep`, gold label-font headings, Fraunces phone number. A mobile sticky bar (`.mobile-sticky-cta`) appears at ≤1024px with a thin-line gold phone icon inside `.mobile-sticky-cta__call`. The call link's accessible name includes the number (`aria-label="Call Operator (704) 397-3652"`, keeping the visible label first per WCAG 2.5.3). The bar is hidden while the mobile drawer is open (`html[data-nav-open]`), and `site.js` marks it and `.site-topbar` `inert` together with `main` and `footer`.

---

## 6. Section rhythm

Alternate backgrounds so the page breathes. A typical service page:

`hero (photo, dark)` → `trust (paper)` → `process (dark + light contours)` → `where we serve (sand + dark contours)` → `depth copy (cream)` → `other services (light)` → `why (cream)` → `FAQ (light)` → `CTA (dark + contours)` → `footer (deep green)`.

Homepage runs: `hero (photo, dark)` → `3 core silos (cream)` → `price guide + estimate form (light)` → `photo-band` → `process (dark + light contours)` → `flora (cream)` → `service areas (sand + dark contours)` → `FAQ (light)` → `coverage map (dark + light contours)` → `footer (deep green)`. Don't put two dark sections or two identical light sections back to back.

---

## 7. Imagery

- **Formats:** every photo ships as `images/{name}.avif` (preferred) + `.webp` + `.jpg` fallback. `lib.picture()` emits `<source type="image/avif">` automatically **when the .avif file exists**, then WebP, then the JPG `<img>`.
- **Naming:** lowercase, hyphens, no spaces (`ctl-mulcher-mountain-clearing`). Rename owner-supplied files before use.
- **Sizes:** register intrinsic `width,height` in `config.IMG_SIZES` (prevents layout shift). Target ≤ 2000px wide for heroes, ≤ 1400px for cards/figures; AVIF ≈ 100–300 KB.
- **Loading:** hero backgrounds use `hero=True` (decorative `alt=""`, `fetchpriority="high"`, not lazy). The first meaningful image in view uses `priority=True`. Everything else is `loading="lazy"`. Don't add `decoding="async"` (it breaks the headless screenshot QA).
- **Content:** show the land, the machine, and before/after results. Prefer images with Piedmont red clay, pines and hardwoods, foothill ridgelines. No people unless the owner supplies real photos of the crew.
- **Placeholder photos:** if a stand-in image must be used, name it `placeholder-*`. `lib.picture()` then adds a `<!-- TODO(OWNER): PLACEHOLDER PHOTO ... -->` comment and `data-placeholder-photo`, and `tools/qa.py` lists it under **OWNER TODO**. Replace before launch.
- **Variety:** avoid using the same hero photo on many pages. Each pillar should have a distinct hero, and siblings should rotate through the available photos.

Current library (all in `gastonia-land-clearing/images/`):

| Name | Content | AVIF |
|---|---|---|
| `crowders-mountain` | Aerial of Crowders Mountain in fall (homepage hero) | yes |
| `ctl-mulcher-mountain-clearing` | Tracked mulcher on hillside clearing, ridges behind (homepage hero card, pasture/bush-hogging hero) | yes |
| `ctl-mulcher-mountain-clearing-haul-off` | Same scene with haul-off container (Land Clearing pillar & outbuilding hero) | yes |
| `ctl-mulcher-cleared-lot-excavator` | Tracked mulcher on cleared lot with excavator in background (acreage hero, land figures) | yes |
| `forestry-mulcher-active` | Mulcher working in woods (Forestry Mulching pillar & trail-cutting hero) | yes |
| `full-lot-clearing` | Cleared red-clay lot with tree line (Residential Lot Clearing hero) | yes |
| `finished-site-prep` | Golden-hour cleared site (homepage photo band, Land Clearing pillar photo band, Commercial Land Clearing hero) | yes |
| `work-in-progress` | Track loader on bare clay (Driveway Clearing hero). Reads as grading, so keep it off forestry/brush pages | yes |
| `before-land-clearing` / `after-land-clearing` | Before/after pair (Brush Clearing pillar, underbrush & overgrown-lot heroes; `before` is the Forestry Mulching photo band, `full-lot-clearing` the Brush Clearing photo band) | yes |

---

## 8. Motifs

- **Topographic contours:** `images/contours-light.svg` (cream lines for dark backgrounds) and `images/contours-dark.svg` (green lines for light backgrounds), generated by `python tools/gen/make_contours.py`. They're applied through the `--contours-light` / `--contours-dark` CSS variables on `.section--dark`, `.section--sand`, `.svc-cta`, `.svc-callout`, flora tops and drawer tiles. Keep them faint (they're texture, not decoration).
- **Botanical line art:** `tools/gen/flora_svg.py` returns inline SVGs (`stroke="currentColor"`) for loblolly pine, sweetgum, eastern red cedar and blackberry/greenbrier. New plants should follow the same style: single-weight 1.6px strokes, round caps, 120×120 viewBox.
- **Icons:** thin 1.5px line icons, 24×24 viewBox, `currentColor`, `aria-hidden="true"` (see `lib.TRUST_ICONS`). No filled or emoji icons.

---

## 9. Motion

- `site.js` adds `.reveal` to cards and section heads and fades them up as they enter the viewport (staggered ≤ 4 × 70ms). Nothing in the hero animates.
- `<head>` sets `html.js` inline; elements are only hidden when JS has run and motion is allowed.
- `prefers-reduced-motion: reduce` disables reveal, transitions and smooth scrolling.
- Hover: lift cards 2–3px, zoom card photos 4.5%, slide arrows 3–4px. Transitions are 0.2–0.35s (images 0.6–0.8s) with `--ease`.

---

## 10. Responsive and accessibility

| Breakpoint | Changes |
|---|---|
| ≤1100px | Process grid 2-up; trail lines hidden |
| ≤1024px | **Mobile nav** (drawer, phone icon; `site.js` `sizeDrawer()` sets the open drawer's height to exactly the space from its top edge to the viewport bottom and updates it on resize, because the header height varies; the CSS `calc(100dvh - 96px)` is only a fallback); hero and split layouts stack; trust 2-up; footer 2-up; sticky bottom CTA bar (hidden while the drawer is open); `body` padding-bottom `calc(76px + env(safe-area-inset-bottom))` |
| ≤640px | Topbar hidden; single column everywhere; hero buttons full width; smaller H1 clamps; section padding 56px; photo-band gradient covers the full band |

- Must render without horizontal overflow at a **true 390px** viewport (`h1–h4` use `overflow-wrap: break-word`).
- Tap targets ≥ 44×44px. Visible focus ring: 2px outline, 3px offset. **Clay on light surfaces; gold on dark surfaces** (`.svc-hero`, `.page-header`, `.section--dark`, `.svc-callout`, `.svc-cta`, `.photo-band`, `.site-footer`, `.site-topbar`, `.mobile-sticky-cta`). Clay on `--green` is only ~1.8:1 and fails WCAG 1.4.11 (3:1); gold is ~5.8:1. Light cards nested in dark sections (the hero `.form-card`) switch back to clay. Any new dark container must be added to that selector list in `style.css`.
- Decorative SVGs and images: `aria-hidden="true"` / `alt=""`. Meaningful photos need descriptive alt text.
- Color is never the only signal (placeholders also carry a text label).

---

## 11. Workflow for any visual change

1. Edit tokens/components in `style.css`, and markup in the generator (`tools/gen/lib.py` for shared renderers, `build_*.py` for page content). **Don't hand-edit files in `gastonia-land-clearing/**/index.html`.**
2. Rebuild everything: `python tools/gen/build_all.py` (runs every builder, then `sync.py`).
3. QA: `python tools/qa.py` must report 0 broken / 0 stale / 0 sitemap / 0 issues. Read the OWNER TODO list.
4. Visual QA: `powershell -ExecutionPolicy Bypass -File tools/screenshots.ps1 -Pages home, <slug>, ...` (or `-All`), then review `screenshots/*-desktop.png` and `*-mobile.png`. Default capture heights are 14000px desktop / 24000px mobile (core pillars run ~13000 / ~22500px) so the photo band, FAQ, CTA and footer are included; add `-Full` (18000 / 32000) if a longer page is still cut off.
5. If you add a component or token, **document it in this file** in the same change.

---

## 12. Visual QA checklist (per page)

- [ ] Fonts render (Fraunces headings, Barlow Condensed labels, Libre Franklin body). If headings look like Arial/Georgia, check `fonts.css` paths.
- [ ] No uppercase Fraunces; H2s ≤ 2 lines at 1440px.
- [ ] No 2px black borders, offset shadows, dashed placeholders or monospace text.
- [ ] Section backgrounds alternate per §6; contours visible but faint.
- [ ] Hero photo is relevant and not reused from a sibling page; the overlay keeps text legible (≥ 4.5:1).
- [ ] At 390px: no horizontal overflow; buttons full width; sticky bar doesn't cover the form submit or the open drawer.
- [ ] Photo band (pillars + homepage): quote legible on desktop **and** mobile; band photo not repeated elsewhere on the page.
- [ ] Images: AVIF served where available; no `placeholder-*` image left unflagged.
- [ ] Menus (`?mega=1`, `?drawer=1`) match §5 styling.

---

## 13. Page types not built yet: design guidance

Use existing components first. Add new ones only if needed, and document them here.

- **Child town pages** (`/{service}-{town}-nc/`): identical skeleton and components to pillars. Hero photo should differ from the parent pillar's when possible. The trust-bar 4th item is the local variant.
- **Cost calculator** (`/land-clearing-cost-calculator/`): build inside a `.section` with a two-column `.svc-split`. Inputs reuse `.form-card__*` field styles inside a `--paper` card; the result uses `.price-card` styling (Fraunces amount, italic unit). It ends with the standard `.form-card`.
- **Tips hub** (`/lot-clearing-tips/`): a hero (shorter, no form) + a grid of article cards styled like `.silo-card` (photo, label-font tag, Fraunces title, excerpt, CTA).
- **Articles** (`/lot-clearing-tips/{slug}/`): narrow container (`.container--narrow`), `.svc-prose` body, Fraunces H2/H3, optional `.svc-figure`. End with a **related-service card** (style like `.svc-group` header card) + the closing CTA band.
- **Legal pages:** compact dark contour page-header band (eyebrow + Fraunces H1 on `--green` with `--contours-light`), then `.svc-prose` in a narrow container on cream.
- **404:** the same page-header band, with the Homepage / Call buttons (`.btn--primary` + `.btn--ghost-light`) inside it. Below it, a `--light` section holds the three core-service `.svc-group` cards with sub-service chips (`lib.render_other_services_groups("404.html", prefix="/")`) and a static "Where we serve" `.svc-group` with town chips. Unbuilt targets render as `.svc-chip--proposed` with root-relative `data-href`. `build_phase0.render_404_links()` renders the block, and `sync.py` refreshes it between the `SYNC:404_LINKS` markers.
