# BUILD SPEC: landclearinggastonia.com

> **Audience:** an LLM coding agent (Claude Code).
> **Scope:** site architecture, silo structure, page relationships, page build rules, content rules and QA.
> **Out of scope:** all visual design and styling. These come from **`design-system.md`** (same folder). Where this spec says "card", "chip", "band" or "button", use whatever component the design system defines for it.
> **Priority:** if this spec and the design system disagree about *structure, URLs, links, schema or content*, follow this spec. If they disagree about *appearance*, follow the design system.

---

## 0. Operating rules for the agent (read first)

1. **Hyper-local focus: Gastonia, NC and the Gaston County towns that border it.** Don't mention, list, link or target Charlotte or any Charlotte-area/Mecklenburg County city or neighborhood anywhere: copy, cards, schema, meta, FAQs or the footer.
2. **No physical address anywhere.** The business has no storefront. Don't output a street address, ZIP code, `PostalAddress`, map embed or "visit us" wording. It's a **service-area business**.
3. **Every sentence of copy is original.** Don't reuse paragraphs between pages or towns. Don't spin one town's page into another.
4. **Never link to a page that doesn't exist.** Unbuilt pages show up as unlinked placeholders (see §5.5).
5. **Keep `sitemap.xml` in sync in the same change** whenever a page is added, removed, renamed or edited (§9).
6. **Ask the owner, don't guess,** about any value marked `ASK_OWNER`.
7. Work **phase by phase** (§10). After each phase, run QA (§11) and report a short table of pages built and the QA result.

---

## 1. Site constants

```yaml
brand: "Land Clearing Gastonia"
domain: "landclearinggastonia.com"
base_url: "https://landclearinggastonia.com"
main_city: { name: "Gastonia", state: "NC", slug: "gastonia-nc" }
county: "Gaston County"
phone:
  display: "(704) 397-3652"     # visible text everywhere
  tel_href: "tel:7043973652"     # every call link
  schema: "+1-704-397-3652"      # JSON-LD "telephone"
  e164: "+17043973652"
address: null                    # NO address. Service-area business. Never output one.
hours: ASK_OWNER                 # default if owner doesn't answer: Mon-Sat 7:00 AM - 6:30 PM ("Mo-Sa 07:00-18:30")
lead_email: ASK_OWNER
form_endpoint: ASK_OWNER         # form backend URL (e.g., Formcarry). Forms POST here.
analytics_id: ASK_OWNER          # new GA4 property for this site only
repo_path: ASK_OWNER             # suggested: h:\Websites\landgastonia\ with site root gastonia-land-clearing/
meta_description_suffix: "Free estimates: (704) 397-3652."
```

**Services never offered and never claimed:** house pads or grading, excavation, invasive species removal, kudzu or vine removal, and herbicide or any chemical treatment. Allowed wording: "We clear, then hand off to your grading contractor." "100% mechanical cutting and mulching."

---

## 2. Silo model (summary)

- The **homepage** links to **3 core service silos**: Land Clearing, Forestry Mulching and Brush Clearing.
- Each silo's top page is a **core pillar** = core service + Gastonia, NC.
- Each core pillar has **core child town pages** = the same core service + a nearby Gaston County town.
- Each silo has **sub-services**. Each sub-service gets a **sub-service pillar** (sub-service + Gastonia) and, later, **sub-service child town pages** (sub-service + town).
- All service pages share **one 9-section skeleton**. Pillars go deeper and link **down** to all their children. Children are tighter, link **up first**, then **sideways** to sibling towns, and have copy that is 100% unique to their town.

```
/                                         Homepage (brand overview of all 3 silos)
├── /land-clearing-gastonia-nc/           Core pillar
│   ├── /land-clearing-{town}-nc/         Core child town pages (x6)
│   └── /{land-sub}-gastonia-nc/          Sub-service pillars (x8)
│       └── /{land-sub}-{town}-nc/        Sub-service child town pages (Phase 4)
├── /forestry-mulching-gastonia-nc/       Core pillar
│   ├── /forestry-mulching-{town}-nc/     (x6)
│   └── /{forestry-sub}-gastonia-nc/      (x8)
│       └── /{forestry-sub}-{town}-nc/    (Phase 4)
├── /brush-clearing-gastonia-nc/          Core pillar
│   ├── /brush-clearing-{town}-nc/        (x6)
│   └── /{brush-sub}-gastonia-nc/         (x6)
│       └── /{brush-sub}-{town}-nc/       (Phase 4)
├── /land-clearing-cost-calculator/       Supporting
├── /lot-clearing-tips/                   Supporting (blog hub)
│   └── /lot-clearing-tips/{article}/     Supporting (articles)
└── /privacy-policy/ /cookies-policy/ /terms-and-conditions/   Legal (footer only, not in sitemap)
```

---

## 3. URL rules

```
/{service}-{city}-{state}/
```

| Rule | Example |
|---|---|
| Service first, then city, then 2-letter state | `/land-clearing-gastonia-nc/` |
| Lowercase, hyphens only, no nested folders for service pages | `/right-of-way-clearing-gastonia-nc/` |
| Multi-word towns are hyphenated | `/brush-clearing-bessemer-city-nc/` |
| Every page is a folder containing `index.html`, served with a trailing slash | `/lot-clearing-belmont-nc/index.html` |
| Canonical URL = `{base_url}/{slug}/`, exactly | `https://landclearinggastonia.com/lot-clearing-belmont-nc/` |
| Never change a live URL without a 301 redirect | — |
| Supporting pages are not location-based | `/lot-clearing-tips/`, `/land-clearing-cost-calculator/` |

---

## 4. Service inventory

```yaml
silos:
  land:
    name: "Land Clearing"
    slug: "land-clearing"
    buyer: "wants to build on or use the land"
    form_option: "Land Clearing"
    subs:
      - { slug: "lot-clearing",              name: "Residential Lot Clearing" }
      - { slug: "acreage-clearing",          name: "Acreage Clearing" }
      - { slug: "commercial-land-clearing",  name: "Commercial Land Clearing" }
      - { slug: "selective-clearing",        name: "Selective Clearing & Tree Preservation" }
      - { slug: "driveway-clearing",         name: "Driveway & Access Road Clearing" }
      - { slug: "outbuilding-site-clearing", name: "Clearing for Pools, Barns & Outbuildings" }
      - { slug: "lakefront-lot-clearing",    name: "Lakefront & Shoreline Lot Clearing" }
      - { slug: "stump-grinding",            name: "Stump Grinding & Removal" }
  forestry:
    name: "Forestry Mulching"
    slug: "forestry-mulching"
    buyer: "wants land cleaned up and usable without burning, hauling, or soil damage"
    form_option: "Forestry Mulching"
    subs:
      - { slug: "underbrush-clearing",   name: "Underbrush Clearing" }
      - { slug: "pasture-clearing",      name: "Pasture & Field Reclamation" }
      - { slug: "trail-cutting",         name: "Trail Cutting" }
      - { slug: "food-plot-clearing",    name: "Hunting Land & Food Plot Clearing" }
      - { slug: "right-of-way-clearing", name: "Right-of-Way & Easement Clearing" }   # private easements direct; utility/pipeline corridors only as a subcontractor; form_option "Right-of-Way Clearing"
      - { slug: "survey-line-clearing",  name: "Survey Line Clearing" }
      - { slug: "woodland-thinning",     name: "Woodland Thinning" }
      - { slug: "firebreak-clearing",    name: "Firebreak & Fuel Reduction" }          # modest claims; never promise fire protection
  brush:
    name: "Brush Clearing"
    slug: "brush-clearing"
    buyer: "wants overgrowth gone from a lot, edge, or problem area"
    form_option: "Brush Clearing"
    subs:
      - { slug: "overgrown-lot-cleanup",   name: "Overgrown Lot Cleanup" }
      - { slug: "briar-clearing",          name: "Briar & Thicket Clearing" }
      - { slug: "fence-line-clearing",     name: "Fence Line & Property Line Clearing" }
      - { slug: "retention-pond-clearing", name: "Retention & Detention Pond Clearing" }
      - { slug: "ditch-clearing",          name: "Ditch & Drainage Clearing" }
      - { slug: "storm-debris-cleanup",    name: "Storm Debris & Downed Tree Cleanup" }
silo_order: [land, forestry, brush]   # fixed order wherever silos are listed
```

---

## 5. Service area (Gaston County only)

```yaml
main_city: { name: "Gastonia", slug: "gastonia-nc", card_meta: "All of Gastonia, NC" }
wave_1_towns:   # build core child pages for these (Phase 2)
  - { name: "Belmont",       slug: "belmont-nc",       card_meta: "East Gaston · Catawba River" }
  - { name: "Mount Holly",   slug: "mount-holly-nc",   card_meta: "Northeast Gaston · Catawba River" }
  - { name: "Dallas",        slug: "dallas-nc",        card_meta: "North of Gastonia" }
  - { name: "Cramerton",     slug: "cramerton-nc",     card_meta: "South Fork River" }
  - { name: "Bessemer City", slug: "bessemer-city-nc", card_meta: "West of Gastonia" }
  - { name: "Lowell",        slug: "lowell-nc",        card_meta: "East of Gastonia · South Fork" }
wave_2_towns:   # later (Phase 5), only Gaston County
  - { name: "Ranlo",       slug: "ranlo-nc" }
  - { name: "McAdenville", slug: "mcadenville-nc" }
  - { name: "Stanley",     slug: "stanley-nc" }
  - { name: "Cherryville", slug: "cherryville-nc" }
  - { name: "High Shoals", slug: "high-shoals-nc" }
excluded: "Charlotte and every Mecklenburg County / Charlotte-area city, town or neighborhood. South Carolina towns. Never list, link or mention them."
```

**Rule for adding a town:** it's in Gaston County, the business genuinely serves it, people search for it, and there's at least one local proof point. Confirm the Wave 1 list with the owner before Phase 2 (`ASK_OWNER` if anything changes).

### 5.5 Proposed (unbuilt) page placeholders
- A card or chip pointing to a page that doesn't exist yet is **non-clickable**: render it as a non-anchor element with `data-href="../{slug}/"` and the design system's "proposed/unavailable" variant (`design-system.md` §5: quiet muted styling with a "soon" / "coming soon" label, never dashed wireframe borders).
- When the target page is built, convert it to a real `<a href="../{slug}/">` on **every** page that references it. Ideally a sync script does this automatically (§12).
- The QA check fails on any `<a href>` to a missing page and on any `data-href` placeholder whose page now exists.

---

## 6. Page types and relationships

| Type | Slug formula | Parent (links up to) | Children (links down to) | Siblings (links sideways to) |
|---|---|---|---|---|
| **Homepage** | `/` | — | 3 core pillars (+ subs and towns via nav) | — |
| **Core pillar** | `/{core}-gastonia-nc/` | Homepage | Its 6 core child town pages + its sub-service pillars | Other 2 core pillars (via Other Services) |
| **Core child town page** | `/{core}-{town}-nc/` | Its core pillar | Its silo's sub-service pages for that town (via Other Services chips) | Same core service in the other towns |
| **Sub-service pillar** | `/{sub}-gastonia-nc/` | Its silo's core pillar | Its 6 sub-service child town pages | Sibling subs in Gastonia (via Other Services) |
| **Sub-service child town page** | `/{sub}-{town}-nc/` | Its sub-service pillar | — | Same sub-service in the other towns |
| **Supporting** | `/lot-clearing-tips/`, `/land-clearing-cost-calculator/` | Homepage | Articles → the matching sub-service pillar (related-service card) | — |

### Breadcrumbs (visible + `BreadcrumbList` schema)
- Core pillar: `Home > {Core} in Gastonia, NC`
- Core child: `Home > {Core} in Gastonia, NC > {Core} in {Town}, NC`
- Sub pillar: `Home > {Core} in Gastonia, NC > {Sub} in Gastonia, NC`
- Sub child: `Home > {Core} in Gastonia, NC > {Sub} in Gastonia, NC > {Sub} in {Town}, NC`

---

## 7. Page build specs

### 7.1 Shared 9-section skeleton (every service page, in this order)

| # | Section | Required content |
|---|---|---|
| 1 | `<head>` | `<title>` = `{Service} in {City}, NC \| Land Clearing Gastonia` · meta description ending in `Free estimates: (704) 397-3652.` · canonical · og:url (= canonical) · og/twitter title and description · analytics tag · one JSON-LD `@graph` (§8) |
| 2 | Hero | Breadcrumb · exactly **one H1** = `{Service} in {City}, NC` · intro paragraph(s) · call button (`tel:7043973652`) · **estimate form above the fold** (`id="estimate"`, §7.6) |
| 3 | Trust bar | 4 items: Owner on Every Job · Licensed & Insured · Free On-Site Estimates · 1 item specific to the service or town. Add an HTML comment `<!-- TODO: real Google rating -->`. Never invent ratings. |
| 4 | Process | H2 `What Our {Service} Process Is` (child pages may add `in {Town}`) · 4 numbered steps written for this service |
| 5 | Where We Serve | H2 `Where We Serve` (children: `Where We Serve Near {Town}`) · location cards (rules in §7.2–7.4) |
| 6 | Depth copy | H2 + H3 subsections: terrain, permits and regulations, method/equipment, what's included and excluded · 1 figure · 1 callout · price block (§7.7) · **no internal links in paragraphs** |
| 7 | Other Services | H2 `Other Services We Provide in {City}` · 3 groups in fixed order Land → Forestry → Brush. Each group = a "Core Service" header card (`/{core}-{city-slug}/`) + chips for every sub in that silo (`/{sub}-{city-slug}/`). **All links are city-matched to this page's city.** Omit the current page (§7.5). |
| 8 | Why Choose Us | H2 · 3–6 reasons specific to the service/town + a short paragraph |
| 9 | FAQs | H2 `{City} {Service} FAQs` · 8–12 Q&As as `<details><summary>` · FAQPage schema written **statically** in the JSON-LD from the same list |
| — | Closing | Closing CTA band (call + estimate link), footer (§7.8), mobile sticky call/estimate bar |

### 7.2 Core pillar: `/{core}-gastonia-nc/`
- **Role:** owns "{core service} Gastonia NC". It's the deepest page in its silo.
- **Length:** ~1,800–2,500 words of visible copy in `<main>`.
- **Process:** full version (intro + 4 steps + supporting paragraph).
- **Where We Serve:** one card per core child town page (`/{core}-{town}-nc/`), all 6 Wave 1 towns, no limit. Unbuilt = placeholder.
- **Depth copy:** the broadest coverage: Gastonia terrain and soils, permits, method, cost factors, what we don't do.
- **Other Services (city = Gastonia):** omit its **own** header card but **keep its own sub-service chips** (these are its links down to its sub-pillars). Show the full header + chips for the other 2 silos.
- **FAQs:** 10–12.
- **Nav state:** mark its silo as current in the main navigation.

### 7.3 Sub-service pillar: `/{sub}-gastonia-nc/`
- **Role:** owns "{sub-service} Gastonia". Narrower intent than its core pillar.
- **Length:** ~1,500–2,000 words.
- **Process:** 4 steps specific to this sub-service.
- **Where We Serve:** **first card = its core pillar** (`/{core}-gastonia-nc/`, labeled "Main Service Page"), then one card per sub-service child (`/{sub}-{town}-nc/`) for the 6 towns. These are placeholders until Phase 4.
- **Depth copy:** only this sub-service: its specific problems, methods, regulations and exclusions. Don't repeat the core pillar's general content.
- **Other Services (city = Gastonia):** all 3 header cards + all chips, **omitting only its own chip**.
- **FAQs:** 8–10, all about this sub-service.
- **Form:** preselect the silo's `form_option` (or "Right-of-Way Clearing" on the right-of-way page).

### 7.4 Child town pages: `/{core}-{town}-nc/` and `/{sub}-{town}-nc/`
- **Role:** owns "{service} {town}". Tighter page; every sentence is about that town.
- **Length:** ~1,000–1,600 words.
- **Title/meta:** same formula; the meta mentions a town landmark or the drive time from Gastonia.
- **Hero intro:** written for the town.
- **Trust bar:** a local variant, e.g. "Serving {Town} · ~{X} min from Gastonia".
- **Process:** compact version; local specifics only.
- **Where We Serve:** **first card = its parent** (core child → `/{core}-gastonia-nc/`; sub child → `/{sub}-gastonia-nc/`), labeled "Main Service Page". Then the same service in **every other Wave 1 town** (siblings). This parent card is the **first in-content internal link** on the page.
- **Depth copy:** town-specific terrain, soils, waterways, roads, neighborhoods and at least 1 local proof point.
- **Other Services (city = this town):** city-matched to the town. A core child omits its own header card but keeps its silo's town sub chips. A sub child omits its own chip.
- **FAQs:** 8–12, unique to the town (not reworded from Gastonia).

### 7.5 Other Services: exact composition

| Current page | Land group | Forestry group | Brush group |
|---|---|---|---|
| `land-clearing-gastonia-nc` | no header · 8 land chips | header + 8 chips | header + 6 chips |
| `forestry-mulching-gastonia-nc` | header + 8 chips | no header · 8 chips | header + 6 chips |
| `lot-clearing-gastonia-nc` | header + 7 chips (no lot-clearing) | header + 8 chips | header + 6 chips |
| `land-clearing-belmont-nc` | no header · 8 `-belmont-nc` chips | header + 8 `-belmont-nc` chips | header + 6 `-belmont-nc` chips |
| `lot-clearing-belmont-nc` | header + 7 `-belmont-nc` chips | header + 8 | header + 6 |

No self-links and no "you are here" markers. Any target that isn't built yet is a placeholder (§5.5).

### 7.6 Estimate form (identical on every page)
- `<form action="{form_endpoint}" method="POST" data-estimate-form>`. It works without JS; JS submits via fetch as JSON.
- Fields: Full Name (required), Phone (required), Service Needed (select: Land Clearing, Forestry Mulching, Brush Clearing, Right-of-Way Clearing, Not sure yet; preselect per page), Property Size (Under 1 acre, 1 to 3 acres, 3 to 10 acres, 10+ acres, Not sure), Property Address or Area (placeholder `Street, neighborhood, or ZIP in {City}`), Notes (with a placeholder written for the service).
- Spam honeypot field `_gotcha` (hidden, `tabindex="-1"`).
- Success state ("Thanks, we've got it.") and error state (fallback: call (704) 397-3652 or email `lead_email`).
- Fine print: "No obligation. Prefer to talk? Call (704) 397-3652."

### 7.7 Price block (service pages)
- Amount: `$2,000 - $8,000 per acre` (plain hyphen in cards; `$2,000-$8,000` in prose. Never use an en/em dash or `?`.) Present it as the company's planning guide for full-acreage work.
- "What changes the price" list: density and tree size, terrain and slope, access, rocks and obstacles.
- Small lots and narrow corridors (fence lines, trails, easements): explain warmly that they're priced by equipment access, travel distance, and any hills, rocks or tight obstacles. Small-lot owners should feel welcome.
- Stump grinding and full stump removal are quoted separately.
- CTA link to `/land-clearing-cost-calculator/` (this is a block link, not a body-copy link).

### 7.8 Global header and footer
- **Full navigation spec (mega menu + mobile drawer):** `handoff-gastonia-navigation.md` (same folder). It overrides the summary below wherever they differ.
- **Header:** brand, a "Services" menu listing the 3 core pillars in silo order with every sub-service pillar under its silo, plus a "Service Areas" list of Gastonia + the Wave 1 towns (each links to that town's Land Clearing child page if built; otherwise unlinked). Also Lot Clearing Tips, Cost Calculator, call button, and an estimate CTA.
- **Footer:** brand line, phone, hours, "Serving Gastonia & Gaston County, NC", service links (3 pillars), Service Areas (Gastonia + Wave 1 towns), Resources & Legal (calculator, tips, privacy, cookies, terms). **No address.**

### 7.9 Homepage `/`
- **Role:** brand overview of all 3 services. Owns the brand term and "land clearing company Gastonia". It does **not** compete with `/land-clearing-gastonia-nc/` for "land clearing Gastonia NC"; it links to that page prominently instead.
- **Sections:** hero (H1 about Land Clearing Gastonia serving Gastonia, NC + call + estimate CTA) → 3 silo cards (each links to its core pillar and lists its subs) → process → service area (Gastonia + Wave 1 town links) → price block → FAQ (8–10) → estimate form `id="estimate-form"`.
- **Schema:** LocalBusiness + FAQPage. Title: `Land Clearing Gastonia | Forestry Mulching & Lot Clearing in Gastonia, NC`.

### 7.10 Supporting pages
- `/land-clearing-cost-calculator/`: interactive estimator based on acreage, density, terrain and access, using the §7.7 range. Ends with the estimate form.
- `/lot-clearing-tips/`: blog hub. Starter articles at `/lot-clearing-tips/{slug}/`, for example `land-clearing-cost-gaston-county`, `land-clearing-equipment-guide`, `clearing-land-near-the-catawba-river`. Each article ends with a related-service card linking to the matching sub-service pillar.
- Legal pages: footer-linked only, not in the sitemap.

---

## 8. Structured data (JSON-LD, one `@graph` per page, no address)

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "LocalBusiness",
      "@id": "https://landclearinggastonia.com/#business",
      "name": "Land Clearing Gastonia",
      "url": "https://landclearinggastonia.com/",
      "telephone": "+1-704-397-3652",
      "openingHours": "Mo-Sa 07:00-18:30",
      "areaServed": { "@type": "City", "name": "{Page City}", "containedInPlace": { "@type": "AdministrativeArea", "name": "Gaston County, North Carolina" } }
    },
    {
      "@type": "Service",
      "name": "{Service} in {City}, NC",
      "serviceType": "{Service}",
      "provider": { "@id": "https://landclearinggastonia.com/#business" },
      "areaServed": { "@type": "City", "name": "{City}", "containedInPlace": { "@type": "State", "name": "North Carolina" } },
      "url": "https://landclearinggastonia.com/{slug}/"
    },
    { "@type": "BreadcrumbList", "itemListElement": ["...per §6 breadcrumbs..."] },
    { "@type": "FAQPage", "mainEntity": ["...one Question/acceptedAnswer per visible FAQ, identical text..."] }
  ]
}
```
- **Never include** `address`, `PostalAddress`, `geo` or `hasMap`.
- `LocalBusiness.areaServed` = the page's city (on the homepage, a list: Gastonia + Wave 1 towns).
- Use the hours from §1 once the owner confirms them.

---

## 9. Sitemap rules (`sitemap.xml` at the site root)

- **Added page:** add `<url>` with `<loc>{base_url}/{slug}/</loc>`, `<lastmod>` (today) and `<priority>`.
- **Priorities:** 1.0 homepage · 0.9 core pillars · 0.8 cost calculator · 0.7 sub-service pillars · 0.6 child town pages · 0.5 tips hub and articles.
- **Deleted or renamed page:** remove or update its entry. No sitemap URL may 404.
- **Edited page:** update its `<lastmod>`.
- Don't list legal pages or noindex pages.
- `<loc>` must equal the page's canonical exactly (trailing slash).
- `robots.txt`: `User-agent: *`, `Allow: /`, `Sitemap: https://landclearinggastonia.com/sitemap.xml`.
- Write an `AGENTS.md` / `CLAUDE.md` at the repo root that repeats these rules so future agents keep the sitemap in sync.

---

## 10. Build phases and page count

Full build: `(3 cores + 22 subs) × (1 Gastonia + 6 towns) = 175` service pages.

| Phase | Build | Pages |
|---|---|---|
| 0 | Repo scaffold, page generator + config (§12), homepage, header/footer, legal pages, 404, robots, sitemap, AGENTS.md/CLAUDE.md | — |
| 1 | 3 core pillars (hand-build `/land-clearing-gastonia-nc/` first as the template, then show it to the owner) | 3 |
| 2 | 3 core services × 6 Wave 1 towns | 18 |
| 3 | 22 Gastonia sub-service pillars | 22 |
| 3b | Cost calculator + tips hub + 3 articles | 5 |
| 4 | Sub-service child town pages, only where there's demand or local proof | ongoing |
| 5 | Wave 2 towns | ongoing |

**After every phase:** convert placeholders to links on every page that references a newly built page, update the sitemap, run QA.

---

## 11. Content rules

- **Keyword ownership (one phrase = one page):**

  | Phrase | Owner |
  |---|---|
  | Brand / "land clearing company Gastonia" | `/` |
  | "land clearing Gastonia NC" | `/land-clearing-gastonia-nc/` |
  | "forestry mulching Gastonia NC" | `/forestry-mulching-gastonia-nc/` |
  | "brush clearing / brush removal Gastonia NC" | `/brush-clearing-gastonia-nc/` |
  | "{sub-service} Gastonia" | `/{sub}-gastonia-nc/` |
  | "{service} {town}" | `/{service}-{town}-nc/` |
  | "underbrush clearing" vs. "briar clearing" | Underbrush (Forestry: beneath a tree canopy) vs. Briar & Thicket (Brush: open ground and edges) |

  If two pages would answer the same question for the same person, merge them.
- **No internal links inside body paragraphs.** Internal links live only in the nav, breadcrumb, hero CTA, Where We Serve, Other Services, price block CTA, closing CTA, footer and article related-service cards. External links to official authorities are allowed in body copy: NC 811, NCDEQ, Gaston County, City of Gastonia, NC Forest Service, Duke Energy Lake Services.
- **Local proof per page (at least 1):** for example the Catawba River and South Fork Catawba River, Lake Wylie and Mountain Island Lake shorelines (Belmont / Mount Holly), Crowders Mountain and Spencer Mountain terrain, the I-85 / US-321 / US-29-74 corridors, Piedmont red clay and surface rock, older mill-village lots, and pasture and woodland in north and west Gaston County. Verify any specific claim.
- **Hedged regulatory facts.** Always add "confirm with the city or county":
  - NC requires an approved erosion and sedimentation control plan for most land disturbance over 1 acre.
  - Catawba River buffer rules can restrict clearing near Lake Wylie, Mountain Island Lake and the Catawba mainstem.
  - Duke Energy Lake Services shoreline rules govern vegetation work on its Catawba lakes.
  - Open-burning rules differ inside Gastonia city limits vs. unincorporated Gaston County. Mulching avoids burning.
  - Call NC 811 before stump grinding or any ground work.
- **Owner-approved service facts:**
  - Trees 8" or wider get a different approach from brush mulching. For heavy tree removal, the crew can bring an excavator and haul trees off.
  - No minimum pre-cleared pass width is needed; the crew works its own path in.
  - All work is mechanical; no herbicides.
  - Right-of-way: private easements and access roads are handled directly. Utility, sewer, water and pipeline corridors only as a subcontractor to the prime contractor.
- **Never:** invent reviews, ratings, testimonials, project stories, years in business or certifications; claim never-offered services (§1); mention Charlotte or Charlotte-area places; output an address.

---

## 12. Generator and tooling

Build pages from data, not by hand-copying HTML:
- `config` holds the §1 constants, §4 silos/subs and §5 towns. Nothing about the brand, phone, domain or city is hard-coded anywhere else.
- `lib`: shared renderers for head/meta/JSON-LD, header, form, trust bar, steps, Where We Serve cards, Other Services groups (§7.5 logic, with automatic link-or-placeholder based on whether the target folder has an `index.html`), FAQs + static FAQPage, closing band, footer.
- `content_*` files hold the original copy for each page (lead, steps, depth sections, reasons, FAQs, meta). One entry per page.
- `build_*` scripts render each page type.
- `sync` script: re-renders Other Services, Where We Serve placeholders → links, the header "Service Areas" list and the footer "Service Areas" list across every page.
- `build_all` script (`python tools/gen/build_all.py`): runs every `build_*` script, then `sync`. The generator is the source of truth, so a full rebuild must reproduce every page. **Never hand-edit generated HTML**; edit the generator and rebuild. Register new builders in `build_all.py`.
- Design helpers: `lib.picture()` (AVIF → WebP → JPG, placeholder-photo flagging), `lib.trust_icon()`, `flora_svg.py` (botanical line art), `make_contours.py` (topographic contour SVGs). See `design-system.md`.
- Visual QA: `powershell -ExecutionPolicy Bypass -File tools/screenshots.ps1 -Pages home, {slug}` (or `-All`) captures 1440px and true-390px screenshots into `screenshots/`.
- All files are written as **UTF-8** with `\n` line endings.

Reference implementation (structure and tooling only, **don't copy any text**): the sibling project `h:\Websites\landc\` (`tools/gen/lib.py`, `tools/qa.py`, `tools/gen/sync_other_services.py`). If you port it, move every hard-coded brand, phone, domain and city value into config.

---

## 13. QA: must pass before finishing any phase

Automated (write `tools/qa.py`):
- [ ] 0 internal `href`/`src` pointing to a missing file or folder
- [ ] 0 `data-href` placeholders whose target page now exists
- [ ] Every folder with `index.html` is in the sitemap (except legal), and every sitemap URL has a page. No duplicates.
- [ ] Every page: exactly 1 H1; canonical and og:url = `{base_url}/{folder}/`; meta description present; all JSON-LD parses
- [ ] Service pages: title matches `^.+ in .+, NC \| Land Clearing Gastonia$`
- [ ] Phone: visible = `(704) 397-3652`, `tel:` = `7043973652`, schema = `+1-704-397-3652`; no other phone numbers
- [ ] No `streetAddress`, `PostalAddress` or ZIP code anywhere
- [ ] No occurrence of "Charlotte", "Mecklenburg", or a Charlotte-area town name
- [ ] No "grading", "herbicide", "kudzu" or "invasive" claims (allowed only in explicit "we don't…" statements)
- [ ] No en/em dash or `?` inside price ranges

Per-page review:
- [ ] Sections 1–9 present in order; form above the fold
- [ ] Children: the first Where We Serve card is the correct parent
- [ ] Other Services is city-matched and follows §7.5
- [ ] FAQ count within range; FAQPage text = visible text
- [ ] Copy is original, with at least 1 local proof point; no paragraphs shared with any other page
- [ ] Visual QA per `design-system.md` §12 at 1440px and a true 390px viewport (`tools/screenshots.ps1`)
- [ ] `tools/qa.py` "OWNER TODO" list reviewed (placeholder photos still in use)

---

## 14. Kickoff prompt (paste into Claude Code)

```text
Build landclearinggastonia.com (brand "Land Clearing Gastonia"), a static-HTML local
SEO lead-gen site focused only on Gastonia, NC and nearby Gaston County towns.

1. Read H:\Websites\lcgastonia\handoff-landclearinggastonia.md in full. It's the
   build spec for structure, URLs, page relationships, page templates, schema,
   content rules and QA. Then read H:\Websites\lcgastonia\handoff-gastonia-navigation.md
   (the mega menu + mobile drawer spec). All visual design comes from
   H:\Websites\lcgastonia\design-system.md. Don't invent styling.
2. Ask me for every ASK_OWNER value (hours, lead email, form endpoint, analytics ID,
   repo path) and confirm the Wave 1 town list before writing pages.
3. Phase 0: scaffold the repo and the data-driven generator (§12), AGENTS.md/CLAUDE.md
   with the sitemap rules (§9), and the QA script (§13).
4. Phase 1: hand-build /land-clearing-gastonia-nc/ and show it to me before continuing.
5. Then go phase by phase (§10). After each phase: sync placeholders → links, update
   sitemap.xml, run QA, and reply with a short table of pages + QA result.

Hard rules: phone (704) 397-3652 / tel:7043973652 / +1-704-397-3652. No address
anywhere. Never mention Charlotte or Charlotte-area places. Original copy on every
page. No internal links in body paragraphs. Unbuilt pages are unlinked placeholders.
Never claim grading, herbicides, invasive or kudzu removal. Never invent reviews.
```
