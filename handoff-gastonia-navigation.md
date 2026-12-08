# BUILD SPEC: Navigation (mega menu + mobile menu) for landclearinggastonia.com

> **Audience:** an LLM coding agent (Claude Code).
> **Companion to:** `handoff-landclearinggastonia.md` in the same folder (the site build spec). Its §1 constants, §4 service inventory and §5 service area are the **only** data sources for the menus.
> **Scope:** menu structure, content, link logic, per-page state, interaction behavior, accessibility, generator integration and QA.
> **Out of scope:** all visual design and styling (colors, spacing, typography, icons, animation, breakpoint values). These come from **`design-system.md`** (same folder). This spec describes **what** each element is and **how** it behaves; the design system decides **how it looks**.
> **Reference implementation (behavior only, don't copy its text or styling):** `h:\Websites\landc\tools\gen\nav_partial.html`, `h:\Websites\landc\tools\gen\apply_nav.py`, `h:\Websites\landc\charlotte-land-clearing\site.js` (lines 8–143).

---

## 0. Rules

1. **One source of truth.** The header (announcement bar + desktop nav + mega menu + mobile drawer) is generated from config by one partial/renderer and applied identically to **every** page, including `404.html`. Never hand-edit the header on individual pages.
   - *Known issue in the reference:* its `nav_partial.html` drifted from the live pages (the live pages have a "Cost Calculator" link the partial lacks). Avoid this by always regenerating every page from the partial.
2. **Gastonia only.** Menus list only Gastonia and the Gaston County Wave 1 towns from the site spec §5. No Charlotte-area places.
3. **Phone everywhere in the header:** visible `(704) 397-3652`, links `tel:7043973652`. **No address** anywhere in the header or menus.
4. **Menus link only to built pages.** If a target page has no `index.html` yet, **omit that item from the menus** (don't show placeholders in navigation). The generator checks file existence at build time. Re-apply the header sitewide after every build phase.
5. **No JS needed for links.** Every link is a real `<a href>` in the static HTML. JS only opens and closes panels. With JS disabled, the drawer and mega menu must still be reachable (see §6.4).
6. **JS hooks use IDs and `data-nav-*` attributes, never styling classes**, so the design system can rename classes freely.

---

## 1. Data the renderer needs (from site config)

```yaml
brand: "Land Clearing Gastonia"
phone_display: "(704) 397-3652"
phone_tel: "tel:7043973652"
announcement: "Serving Gastonia & Gaston County, NC"
main_city: { name: "Gastonia", slug: "gastonia-nc" }
silo_order: [land, forestry, brush]
silos:            # name, slug, subs[] (slug + name) from site spec §4
  land:     { menu_desc: "Residential lots, acreage, selective clearing & driveways" }
  forestry: { menu_desc: "Underbrush, pastures, trails & woodland thinning" }
  brush:    { menu_desc: "Overgrown lots, briars, fence lines, ponds & storm debris" }
wave_1_towns:     # name, slug, card_meta from site spec §5 (Belmont, Mount Holly, Dallas, Cramerton, Bessemer City, Lowell)
most_requested:   # 6 quick-link tiles in the mobile drawer (§4.2), in this order
  - { sub: "lot-clearing",          label: "Residential Lot Clearing" }
  - { sub: "underbrush-clearing",   label: "Underbrush Clearing" }
  - { sub: "overgrown-lot-cleanup", label: "Overgrown Lot Cleanup" }
  - { sub: "acreage-clearing",      label: "Acreage Clearing" }
  - { sub: "pasture-clearing",      label: "Pasture Clearing" }        # the reference mislabeled this tile "Fence Line & Pastures". Keep label = target.
  - { sub: "storm-debris-cleanup",  label: "Storm Debris Cleanup" }
supporting:
  tips:       { slug: "lot-clearing-tips",              label: "Lot Clearing Tips" }
  calculator: { slug: "land-clearing-cost-calculator",  label: "Cost Calculator" }
```

URL helpers (used everywhere below):
- `pillar(silo)` = `/{silo.slug}-gastonia-nc/`
- `sub_pillar(sub)` = `/{sub.slug}-gastonia-nc/`
- `town_page(silo, town)` = `/{silo.slug}-{town.slug}/`

---

## 2. Per-page variables (computed by the renderer for each page)

| Variable | Homepage `/` | 1-level page `/{slug}/` | 2-level page `/lot-clearing-tips/{article}/` | `404.html` |
|---|---|---|---|---|
| `PREFIX` (relative path to root) | `""` | `"../"` | `"../../"` | `"/"` |
| `BRAND_HREF` | `"./"` | `"../"` | `"../../"` | `"/"` |
| `ESTIMATE_HREF` | `"#estimate-form"` | `"#estimate"` if the page contains `id="estimate"`, else `"../#estimate-form"` | `"../../#estimate-form"` | `"/#estimate-form"` |

All internal menu hrefs = `PREFIX + slug + "/"`.

### `aria-current="page"` rules
1. Any menu link (desktop, mega, drawer) whose href resolves to the **current page** gets `aria-current="page"`.
2. The **top-level desktop silo link** (Land Clearing / Forestry Mulching / Brush Clearing) gets `aria-current="page"` when the current page belongs to that silo: its pillar, its core town pages, its sub-service pillars, or its sub-service town pages. Silo membership: page slug starts with `{silo.slug}-`, or page slug = `{sub.slug}-{city-slug}` for a sub in that silo.
3. The "Lot Clearing Tips" link gets `aria-current="page"` on `/lot-clearing-tips/` and on every article under it.
4. The "Cost Calculator" link gets `aria-current="page"` on the calculator page.

---

## 3. Header anatomy (desktop and mobile share one `<header>`)

```
[Announcement bar]  (an <aside>, above <header>)
  left:  short badge "Fast Response" + announcement text ("Serving Gastonia & Gaston County, NC")
  right: "Direct Owner Line:" + phone link · "Get Free Estimate" link → ESTIMATE_HREF

<header>
  [Brand link] → BRAND_HREF (logo per design system; alt = "Land Clearing Gastonia")
  <nav aria-label="Main Navigation">          ← desktop only (hidden at the mobile breakpoint)
    1. [All Services ▾]  button → opens MEGA MENU (§4.1)
    2. Land Clearing       → pillar(land)
    3. Forestry Mulching   → pillar(forestry)
    4. Brush Clearing      → pillar(brush)
    5. Lot Clearing Tips   → /lot-clearing-tips/          (omit until built)
    6. Cost Calculator     → /land-clearing-cost-calculator/  (omit until built)
  [Action zone]
    - "Free On-Site Estimate" button → ESTIMATE_HREF       ← desktop only
    - Phone icon button → tel:7043973652, aria-label "Call (704) 397-3652"   ← mobile only
    - Hamburger toggle button → opens MOBILE DRAWER (§4.2)  ← mobile only
  [Mobile drawer]  (inside <header>, after the bar)       ← mobile only
</header>
```

**Breakpoint:** a single breakpoint switches desktop nav ↔ mobile controls. This site uses **`max-width: 1024px`** (`design-system.md` §10); the reference used 960px. At the mobile breakpoint, the desktop `<nav>` and the desktop estimate button are hidden, and the phone icon and hamburger are shown. The mega menu is never shown on mobile, and the drawer is never shown on desktop.

**Separate from the header:** the mobile sticky bottom CTA bar (Call + Free Estimate) is part of each page's closing section (site spec §7.1), not the menu.

---

## 4. Menu content trees

### 4.1 Desktop mega menu (opened by "All Services")

```
MEGA MENU  (id="nav-mega", role="region", aria-label="All Services and Service Areas", hidden by default)
├── Column × 3 (silo_order: Land, Forestry, Brush)
│   ├── Pillar link (block link) → pillar(silo)
│   │     tag:   "Core Service"
│   │     title: "{Silo Name} in Gastonia, NC →"   (arrow is decorative, aria-hidden)
│   │     desc:  silo.menu_desc
│   └── List of sub-service links (every sub in silo order) → sub_pillar(sub), text = sub.name
└── Footer row
    ├── "Service Areas:" label
    │     + one link per place: "Gastonia, NC" → pillar(land); then each Wave 1 town "{Town}, NC" → town_page(land, town)
    │       (fallback if the town's Land Clearing page isn't built: use its Forestry, then Brush page; omit the town if none exist)
    └── CTA group: phone link "(704) 397-3652" (tel) + "Free On-Site Estimate" link → ESTIMATE_HREF
```

Full build counts: 3 pillar links + 22 sub links + 7 place links + 2 CTAs.

### 4.2 Mobile drawer (opened by the hamburger)

The drawer is a **two-level, slide-over panel system**: one MAIN VIEW and four SUB-PANELS. Only one view is visible at a time.

```
MOBILE DRAWER  (id="nav-drawer", aria-hidden="true" when closed)
├── Sticky top bar (always visible while the drawer is open)
│   ├── Title text "Main Menu"            (id="nav-drawer-title"; visible on MAIN VIEW only)
│   ├── Back button "‹ Main Menu"         (id="nav-drawer-back"; hidden on MAIN VIEW, visible in sub-panels)
│   └── Close button ×                    (id="nav-drawer-close", aria-label="Close navigation menu")
│
├── MAIN VIEW (id="nav-drawer-main")
│   ├── Section heading "Services"
│   ├── Panel row button: "Land Clearing"      + sub-line "Lots, acreage, driveways & stumps ({n})"  → opens panel-land
│   ├── Panel row button: "Forestry Mulching"  + sub-line "Underbrush, pastures, trails & woods ({n})" → opens panel-forestry
│   ├── Panel row button: "Brush Clearing"     + sub-line "Overgrown lots, briars, ponds & storm ({n})" → opens panel-brush
│   │     ({n} = number of built sub-service pillars in that silo)
│   ├── "Most-Requested Jobs" block: up to 6 tile links (most_requested) → sub_pillar(sub)   (omit unbuilt tiles; omit the block if 0)
│   ├── Panel row button: "Service Areas" + "(Gastonia + {k} Towns)"  → opens panel-areas
│   ├── Row link: "Land Clearing Cost Calculator" → calculator (omit until built)
│   ├── Row link: "Lot Clearing Tips & Cost Guides" → tips (omit until built)
│   ├── Section heading "Helpful Links"
│   ├── Row link: "Request Free On-Site Estimate" → ESTIMATE_HREF
│   └── Row link: "Call Owner: (704) 397-3652" → tel:7043973652
│
├── SUB-PANEL ×3: panel-land / panel-forestry / panel-brush (id="nav-panel-{silo}", hidden by default)
│   ├── Pillar banner link: tag "Core Service Overview", title "{Silo Name} in Gastonia, NC →" → pillar(silo)
│   ├── Section heading "{Silo Name} Services"
│   ├── Row link per built sub → sub_pillar(sub)
│   ├── Section heading "{Silo Name} by Town"   (omit heading + grid if no town pages are built)
│   └── Town link per built core town page: "{Town}, NC →" → town_page(silo, town)
│
└── SUB-PANEL: panel-areas (id="nav-panel-areas", hidden by default)
    ├── Section heading "Gastonia & Gaston County"
    ├── Row link: "Gastonia, NC" + sub-line "Gaston County" → pillar(land)
    └── Row link per Wave 1 town: "{Town}, NC" + sub-line town.card_meta → town_page(land, town) (same fallback as §4.1)
```

Each panel-row button carries `data-nav-panel="nav-panel-{key}"`, `aria-controls="nav-panel-{key}"`, `aria-expanded="false"`.

### 4.3 Reference HTML skeleton (structure + hooks only; add design-system classes)

```html
<aside aria-label="Announcement & Direct Contact">…</aside>
<header data-nav-root>
  <a href="{BRAND_HREF}">…logo…</a>
  <nav aria-label="Main Navigation">
    <ul>
      <li data-nav-mega-item>
        <button type="button" id="nav-mega-trigger" aria-expanded="false" aria-controls="nav-mega">All Services</button>
        <div id="nav-mega" role="region" aria-label="All Services and Service Areas" hidden>…§4.1…</div>
      </li>
      <li><a href="{PREFIX}land-clearing-gastonia-nc/">Land Clearing</a></li>
      <li><a href="{PREFIX}forestry-mulching-gastonia-nc/">Forestry Mulching</a></li>
      <li><a href="{PREFIX}brush-clearing-gastonia-nc/">Brush Clearing</a></li>
      <li><a href="{PREFIX}lot-clearing-tips/">Lot Clearing Tips</a></li>
      <li><a href="{PREFIX}land-clearing-cost-calculator/">Cost Calculator</a></li>
    </ul>
  </nav>
  <div>
    <a href="{ESTIMATE_HREF}" data-nav-desktop-only>Free On-Site Estimate</a>
    <a href="tel:7043973652" aria-label="Call (704) 397-3652" data-nav-mobile-only>…icon…</a>
    <button type="button" id="nav-drawer-toggle" aria-label="Open navigation menu"
            aria-expanded="false" aria-controls="nav-drawer" data-nav-mobile-only>…</button>
  </div>
  <div id="nav-drawer" aria-hidden="true" data-nav-mobile-only>
    <div><!-- sticky top bar -->
      <span id="nav-drawer-title">Main Menu</span>
      <button type="button" id="nav-drawer-back" hidden>Main Menu</button>
      <button type="button" id="nav-drawer-close" aria-label="Close navigation menu">×</button>
    </div>
    <div id="nav-drawer-main">
      <button type="button" data-nav-panel="nav-panel-land" aria-controls="nav-panel-land" aria-expanded="false">…</button>
      …
    </div>
    <div id="nav-panel-land" data-nav-subpanel hidden>…</div>
    <div id="nav-panel-forestry" data-nav-subpanel hidden>…</div>
    <div id="nav-panel-brush" data-nav-subpanel hidden>…</div>
    <div id="nav-panel-areas" data-nav-subpanel hidden>…</div>
  </div>
</header>
```

---

## 5. Behavior specs

### 5.1 Mega menu state machine

| Event | Result |
|---|---|
| Pointer enters the mega `<li>` | After **150 ms** hover intent → OPEN (cancel if the pointer leaves first) |
| Pointer leaves the mega `<li>` (trigger + panel) | After **150 ms** → CLOSED (cancel if the pointer re-enters) |
| Click/tap or Enter/Space on the trigger | Toggle OPEN/CLOSED immediately (cancels pending hover timers) |
| Focus moves outside the mega `<li>` (`focusout` with `relatedTarget` outside) | CLOSED |
| Click anywhere outside the mega `<li>` | CLOSED |
| Click any link inside the mega menu | CLOSED (then navigate) |
| `Escape` while OPEN | CLOSED and focus returns to the trigger |
| Viewport crosses into the mobile breakpoint while OPEN | CLOSED |

OPEN = `trigger[aria-expanded="true"]` + `mega.hidden = false`. CLOSED = the reverse.

### 5.2 Mobile drawer state machine

States: `CLOSED` → `OPEN_MAIN` ⇄ `OPEN_PANEL(key)`.

| Event | Result |
|---|---|
| Tap hamburger while CLOSED | `OPEN_MAIN`: drawer visible, toggle `aria-expanded="true"` and `aria-label="Close navigation menu"`, drawer `aria-hidden="false"`, focus → first focusable in the main view |
| Tap hamburger while open | CLOSED |
| Tap a panel-row button | `OPEN_PANEL(key)`: main view hidden, only that sub-panel visible; that row `aria-expanded="true"` (others `false`); title hidden, back button shown; drawer scrolls to top; focus → the panel's first link (the pillar banner, or the first row in panel-areas) |
| Tap Back | `OPEN_MAIN`: all sub-panels hidden, main view shown, all rows `aria-expanded="false"`, back hidden, title shown, scroll to top, focus → the row button that opened the panel |
| Tap Close (×) | CLOSED, focus → hamburger |
| `Escape` while open | CLOSED, focus → hamburger |
| Tap any link in the drawer | CLOSED (then navigate; same-page `#estimate` links must also close it) |
| Tap outside the drawer and the hamburger | CLOSED |
| Viewport crosses into the desktop breakpoint while open | CLOSED |
| Any transition to CLOSED | Reset to MAIN VIEW so the next open starts at "Main Menu" |

**Improvements over the reference (required):**
- **Focus containment:** while open, Tab/Shift+Tab cycle within the drawer (top bar + visible view). The reference has no focus trap.
- **Background scroll lock:** while open, set `data-nav-open` on `<html>`. The design system's CSS uses that attribute to stop page scrolling. The drawer itself scrolls independently, with a sticky top bar and a max height of viewport minus header height.
- **Inert content:** while open, set `inert` on `<main>` and `<footer>`; remove it on close.

### 5.3 Debug/QA query parameters (keep from the reference)
- `?mega=1` opens the mega menu on load.
- `?drawer=1` opens the drawer on load.
- `?drawer={land|forestry|brush|areas}` opens the drawer straight to that sub-panel.

These exist so screenshot tooling can capture each menu state. They have no SEO effect (canonical tags ignore query strings).

---

## 6. Accessibility requirements

1. The mega trigger and the drawer toggle are `<button type="button">` with `aria-expanded` + `aria-controls`. Panel rows are buttons; destination rows are `<a>`.
2. Decorative icons, chevrons and arrows are `aria-hidden="true"`. Icon-only controls have an `aria-label` (phone button, hamburger, close).
3. Visible focus indicators on every interactive element (styling per the design system).
4. **No-JS fallback:** if JS fails, `nav-drawer` and `nav-mega` stay hidden, but every destination is still reachable: the desktop top-level links cover the pillars, and the footer lists pillars, service areas, tips, calculator and legal. Optional: add a `<noscript>` style that un-hides the drawer's main view.
5. Tap targets meet the design system's minimum size (44×44 px recommended).
6. One `<nav aria-label="Main Navigation">` for the desktop menu. If the drawer is also wrapped in `<nav>`, label it `aria-label="Mobile Navigation"`.
7. `aria-current="page"` per §2. Never put `aria-current` on a button.

---

## 7. Reference JS (vanilla, put it in the shared `site.js`)

```js
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var html = document.documentElement;

  // ---------- Mega menu ----------
  var megaItem = document.querySelector('[data-nav-mega-item]');
  var megaBtn = $('nav-mega-trigger'), mega = $('nav-mega'), hoverT = null;
  function setMega(open) {
    if (!megaBtn || !mega) return;
    clearTimeout(hoverT);
    megaBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    mega.hidden = !open;
  }
  if (megaItem && megaBtn && mega) {
    megaItem.addEventListener('mouseenter', function () { clearTimeout(hoverT); hoverT = setTimeout(function () { setMega(true); }, 150); });
    megaItem.addEventListener('mouseleave', function () { clearTimeout(hoverT); hoverT = setTimeout(function () { setMega(false); }, 150); });
    megaBtn.addEventListener('click', function (e) { e.stopPropagation(); setMega(megaBtn.getAttribute('aria-expanded') !== 'true'); });
    megaItem.addEventListener('focusout', function (e) { if (!megaItem.contains(e.relatedTarget)) setMega(false); });
    mega.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { setMega(false); }); });
    document.addEventListener('click', function (e) { if (!megaItem.contains(e.target)) setMega(false); });
  }

  // ---------- Mobile drawer ----------
  var toggle = $('nav-drawer-toggle'), drawer = $('nav-drawer'), main = $('nav-drawer-main');
  var back = $('nav-drawer-back'), title = $('nav-drawer-title'), closeBtn = $('nav-drawer-close');
  var lastRow = null;
  function focusables(root) {
    return Array.prototype.filter.call(
      root.querySelectorAll('a[href], button:not([disabled])'),
      function (el) { return el.offsetParent !== null; });
  }
  function showPanel(id) {
    var panels = drawer.querySelectorAll('[data-nav-subpanel]');
    var rows = drawer.querySelectorAll('[data-nav-panel]');
    var target = id ? $(id) : null;
    main.hidden = !!target;
    panels.forEach(function (p) { p.hidden = p !== target; });
    rows.forEach(function (r) { r.setAttribute('aria-expanded', target && r.getAttribute('data-nav-panel') === id ? 'true' : 'false'); });
    if (back) back.hidden = !target;
    if (title) title.hidden = !!target;
    drawer.scrollTop = 0;
    var f = focusables(target || main)[0];
    if (target && f) f.focus();
    else if (!target && lastRow) { lastRow.focus(); lastRow = null; }
  }
  function setInert(on) {
    ['main', 'footer'].forEach(function (sel) {
      var el = document.querySelector(sel);
      if (el) { if (on) el.setAttribute('inert', ''); else el.removeAttribute('inert'); }
    });
  }
  function setDrawer(open, returnFocus) {
    if (!toggle || !drawer) return;
    drawer.setAttribute('aria-hidden', open ? 'false' : 'true');
    drawer.toggleAttribute('data-open', open);           // design system shows the drawer via [data-open]
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Close navigation menu' : 'Open navigation menu');
    html.toggleAttribute('data-nav-open', open);         // design system locks page scroll via this
    setInert(open);
    if (open) { showPanel(null); var f = focusables(main)[0]; if (f) f.focus(); }
    else { lastRow = null; showPanel(null); if (returnFocus) toggle.focus(); }
  }
  var isOpen = function () { return drawer && drawer.hasAttribute('data-open'); };
  if (toggle && drawer && main) {
    toggle.addEventListener('click', function (e) { e.stopPropagation(); setDrawer(!isOpen(), false); });
    if (closeBtn) closeBtn.addEventListener('click', function (e) { e.stopPropagation(); setDrawer(false, true); });
    if (back) back.addEventListener('click', function (e) { e.stopPropagation(); showPanel(null); });
    drawer.querySelectorAll('[data-nav-panel]').forEach(function (row) {
      row.addEventListener('click', function (e) { e.stopPropagation(); lastRow = row; showPanel(row.getAttribute('data-nav-panel')); });
    });
    drawer.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { setDrawer(false, false); }); });
    document.addEventListener('click', function (e) { if (isOpen() && !drawer.contains(e.target) && !toggle.contains(e.target)) setDrawer(false, false); });
    drawer.addEventListener('keydown', function (e) {                       // focus trap
      if (e.key !== 'Tab') return;
      var f = focusables(drawer); if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
  }

  // ---------- Global ----------
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape' && e.key !== 'Esc') return;
    if (megaBtn && megaBtn.getAttribute('aria-expanded') === 'true') { setMega(false); megaBtn.focus(); }
    if (isOpen()) setDrawer(false, true);
  });
  var mq = window.matchMedia('(max-width: 1024px)');                       // design-system.md §10 breakpoint
  (mq.addEventListener ? mq.addEventListener.bind(mq, 'change') : mq.addListener.bind(mq))(function () {
    setMega(false); if (isOpen()) setDrawer(false, false);
  });

  // ---------- QA query params ----------
  var q = location.search;
  if (q.indexOf('mega=1') !== -1) setMega(true);
  var m = q.match(/drawer=(1|land|forestry|brush|areas)/);
  if (m) { setDrawer(true, false); if (m[1] !== '1') showPanel('nav-panel-' + m[1]); }
})();
```

---

## 8. Generator integration

- **`render_header(page_path)`** builds the full header from config for one page: computes §2 variables, includes only built targets (rule 0.4), sets `aria-current` (§2), and computes counts `{n}`/`{k}`.
- **`apply_header --all`** replaces the region from `<aside aria-label="Announcement…">` through `</header>` on every `index.html` and `404.html`, and makes sure `site.js` is loaded once before `</body>`. Run it:
  - after every build phase,
  - whenever a page is added, removed or renamed,
  - whenever the service inventory or town list changes.
- Page renderers call `render_header()` directly, so newly generated pages are correct from the start.

---

## 9. QA checklist (add these checks to `tools/qa.py`)

Automated:
- [ ] The header block is **byte-identical across pages** after normalizing `PREFIX`, `BRAND_HREF`, `ESTIMATE_HREF` and `aria-current` (detects drift).
- [ ] Every menu `href` resolves to an existing file (0 broken); no `data-href` placeholders inside `<header>`.
- [ ] Every built core pillar and sub-service pillar appears in **both** the mega menu and the drawer.
- [ ] Every built core town page appears in its silo's drawer panel "by Town" list.
- [ ] The Service Areas lists (mega footer + panel-areas) contain Gastonia + every Wave 1 town that has at least one built page, and nothing else. No Charlotte-area names.
- [ ] Phone: only `(704) 397-3652` / `tel:7043973652` in the header. No address strings.
- [ ] Exactly one `aria-current="page"` top-level silo link on silo pages; none on the homepage. `aria-current` matches the current URL in the mega and drawer.
- [ ] IDs `nav-mega-trigger`, `nav-mega`, `nav-drawer-toggle`, `nav-drawer`, `nav-drawer-main`, `nav-drawer-back`, `nav-drawer-title`, `nav-drawer-close`, `nav-panel-{land,forestry,brush,areas}` each appear exactly once per page.
- [ ] `ESTIMATE_HREF` on service pages = `#estimate`, and that page has `id="estimate"`.

Manual (desktop and mobile viewport, e.g. 1440 and 390 wide; use the §5.3 query params for screenshots):
- [ ] Mega: hover opens after a short delay, click toggles, Esc closes and refocuses the trigger, tabbing out closes, an outside click closes.
- [ ] Drawer: open → panel → back → close; Esc; outside tap; tapping `Request Free On-Site Estimate` on a service page closes the drawer and scrolls to the hero form.
- [ ] Focus stays inside the open drawer; the page behind doesn't scroll; focus returns to the hamburger on close.
- [ ] Resizing across the breakpoint closes any open menu.
- [ ] With JS disabled, every pillar, the tips hub, the calculator and the service-area pages are still reachable via the header links and the footer.

---

## 10. Rollout by build phase

| Site phase | Mega menu shows | Drawer shows |
|---|---|---|
| 1 (3 pillars) | 3 pillar links; sub lists empty (omit the `<ul>`); Service Areas: Gastonia only | 3 panel rows; panels show the pillar banner only; Most-Requested block omitted; panel-areas: Gastonia only |
| 2 (+18 town pages) | + 6 towns in Service Areas | + "by Town" lists in each silo panel; panel-areas: Gastonia + 6 towns |
| 3 (+22 sub pillars) | Full sub lists | Full sub rows; Most-Requested tiles appear |
| 3b (calculator, tips) | Top-level Tips + Cost Calculator links appear | Calculator + Tips rows appear |
| 4–5 | Unchanged (sub-service town pages aren't listed in menus); Wave 2 towns are added to Service Areas when built | Wave 2 towns added to "by Town" and panel-areas when built |

Sub-service town pages (Phase 4) are **never** listed in the menus. They're reached through each page's Where We Serve section and the Other Services sections.
