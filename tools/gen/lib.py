"""Shared building blocks and HTML/JSON-LD renderers for Land Clearing Gastonia.
Follows handoff-landclearinggastonia.md and handoff-gastonia-navigation.md."""
import os, re, json
from datetime import date
from . import config as cfg


def strip_tags(s):
    return (re.sub(r"<[^>]+>", "", s)
            .replace("&amp;", "&")
            .replace("&rsquo;", "’")
            .replace("&ldquo;", "“")
            .replace("&rdquo;", "”")
            .replace("&Prime;", "″")
            .replace("&middot;", "·")
            .replace("&rarr;", "→"))


def page_vars(page_slug, has_estimate_id=True):
    """Compute §2 per-page variables (PREFIX, BRAND_HREF, ESTIMATE_HREF)."""
    if page_slug == "404.html":
        # Cloudflare Pages serves 404.html at the *requested* URL (e.g. /foo/bar/),
        # so every asset/link on it must be root-relative or it renders unstyled.
        return "/", "/", "/#estimate-form"
    if not page_slug or page_slug in (".", "index.html"):
        return "", "./", "#estimate-form"
    clean = page_slug.strip("/")
    depth = len([p for p in clean.split("/") if p])
    prefix = "../" * depth
    brand_href = prefix
    est_href = "#estimate" if has_estimate_id else f"{prefix}#estimate-form"
    return prefix, brand_href, est_href


def page_silo(page_slug):
    """Return silo key ('land', 'forestry', 'brush') if page_slug belongs to a silo, else None."""
    if not page_slug or page_slug in (".", "index.html", "404.html"):
        return None
    clean = page_slug.strip("/")
    if "/" in clean:
        return None
    for key in cfg.SILO_ORDER:
        silo = cfg.SILOS[key]
        if clean.startswith(silo["slug"] + "-"):
            return key
        for sub in silo["subs"]:
            if clean.startswith(sub["slug"] + "-"):
                return key
    return None


def town_link_for_nav(town_slug):
    """Per nav spec §4.1: link to town's Land Clearing page; fallback to Forestry, then Brush; None if none exist."""
    for key in cfg.SILO_ORDER:
        cand = cfg.town_page_slug(cfg.SILOS[key]["slug"], town_slug)
        if cfg.page_exists(cand):
            return cand
    return None


def all_active_towns():
    """Return list of towns (Wave 1 + any built Wave 2) that have at least one built page."""
    out = []
    for t in cfg.WAVE_1_TOWNS + cfg.WAVE_2_TOWNS:
        target = town_link_for_nav(t["slug"])
        if target:
            out.append((t, target))
    return out


def render_header(page_slug, has_estimate_id=True):
    """Build the complete announcement bar + header + mega menu + mobile drawer from config."""
    prefix, brand_href, est_href = page_vars(page_slug, has_estimate_id)
    clean = "" if page_slug in (None, "", ".", "index.html") else page_slug.strip("/")
    active_silo = page_silo(clean)

    def aria_curr(target_slug):
        return ' aria-current="page"' if clean == target_slug.strip("/") else ""

    # Desktop top-level nav links (only include built pages per nav spec §0.4)
    top_links = []
    for key in cfg.SILO_ORDER:
        p_slug = cfg.pillar_slug(key)
        if cfg.page_exists(p_slug):
            curr = ' aria-current="page"' if active_silo == key else ""
            top_links.append(f'          <li><a class="site-nav__link" href="{prefix}{p_slug}/"{curr}>{cfg.SILOS[key]["name"]}</a></li>')

    tips_slug = cfg.SUPPORTING["tips"]["slug"]
    if cfg.page_exists(tips_slug):
        curr = ' aria-current="page"' if (clean == tips_slug or clean.startswith(tips_slug + "/")) else ""
        top_links.append(f'          <li><a class="site-nav__link" href="{prefix}{tips_slug}/"{curr}>{cfg.SUPPORTING["tips"]["label"]}</a></li>')

    calc_slug = cfg.SUPPORTING["calculator"]["slug"]
    if cfg.page_exists(calc_slug):
        curr = ' aria-current="page"' if clean == calc_slug else ""
        top_links.append(f'          <li><a class="site-nav__link" href="{prefix}{calc_slug}/"{curr}>{cfg.SUPPORTING["calculator"]["label"]}</a></li>')

    top_links_html = "\n".join(top_links)

    # Mega menu columns (3 silos in SILO_ORDER)
    mega_cols = []
    for key in cfg.SILO_ORDER:
        silo = cfg.SILOS[key]
        p_slug = cfg.pillar_slug(key)
        if cfg.page_exists(p_slug):
            p_curr = aria_curr(p_slug)
            pillar_html = f'''                <a class="nav-mega__pillar" href="{prefix}{p_slug}/"{p_curr} style="--silo-accent:{silo["accent"]}">
                  <span class="nav-mega__pillar-text">
                    <span class="nav-mega__tag">CORE SERVICE</span>
                    <span class="nav-mega__title">{silo["name"]} in {cfg.MAIN_CITY["name"]}, {cfg.MAIN_CITY["state"]}</span>
                    <span class="nav-mega__desc">{silo["menu_desc"]}</span>
                  </span>
                  <span class="nav-mega__arrow" aria-hidden="true">&rarr;</span>
                </a>'''
        else:
            pillar_html = f'''                <div class="nav-mega__pillar nav-mega__pillar--unbuilt" style="--silo-accent:{silo["accent"]}">
                  <span class="nav-mega__pillar-text">
                    <span class="nav-mega__tag">CORE SERVICE</span>
                    <span class="nav-mega__title">{silo["name"]} in {cfg.MAIN_CITY["name"]}, {cfg.MAIN_CITY["state"]}</span>
                    <span class="nav-mega__desc">{silo["menu_desc"]}</span>
                  </span>
                </div>'''

        built_subs = []
        for sub in silo["subs"]:
            sp_slug = cfg.sub_pillar_slug(sub["slug"])
            if cfg.page_exists(sp_slug):
                s_curr = aria_curr(sp_slug)
                built_subs.append(f'                  <li><a class="nav-mega__sublink" href="{prefix}{sp_slug}/"{s_curr}>{sub["name"]}</a></li>')
        subs_ul = ""
        if built_subs:
            subs_ul = "\n                <ul class=\"nav-mega__sublist\">\n" + "\n".join(built_subs) + "\n                </ul>"

        mega_cols.append(f'''              <div class="nav-mega__col">
{pillar_html}{subs_ul}
              </div>''')
    mega_cols_html = "\n".join(mega_cols)

    # Mega menu footer Service Areas
    area_pills = []
    land_p = cfg.pillar_slug("land")
    if cfg.page_exists(land_p):
        area_pills.append(f'                <a class="nav-mega__area-pill" href="{prefix}{land_p}/"{aria_curr(land_p)}>{cfg.MAIN_CITY["name"]}, {cfg.MAIN_CITY["state"]}</a>')
    active_towns = all_active_towns()
    for t, t_target in active_towns:
        area_pills.append(f'                <a class="nav-mega__area-pill" href="{prefix}{t_target}/"{aria_curr(t_target)}>{t["name"]}, {cfg.MAIN_CITY["state"]}</a>')
    area_pills_html = "\n".join(area_pills)

    # Mobile drawer main view: 3 silo panel buttons with built sub counts {n}
    drawer_silo_rows = []
    for key in cfg.SILO_ORDER:
        silo = cfg.SILOS[key]
        n_built = sum(1 for sub in silo["subs"] if cfg.page_exists(cfg.sub_pillar_slug(sub["slug"])))
        drawer_silo_rows.append(f'''        <button type="button" class="nav-drawer__row" data-nav-panel="nav-panel-{key}" aria-controls="nav-panel-{key}" aria-expanded="false">
          <span class="nav-drawer__badge" style="border-bottom-color:{silo["accent"]}" aria-hidden="true">{silo["abbr"]}</span>
          <span class="nav-drawer__row-text">
            <span class="ui-strong">{silo["name"]}</span>
            <span class="nav-drawer__row-sub">{silo["drawer_sub"]} ({n_built})</span>
          </span>
          <span class="nav-drawer__chev" aria-hidden="true">&rsaquo;</span>
        </button>''')
    drawer_silo_rows_html = "\n".join(drawer_silo_rows)

    # Mobile drawer Most-Requested Jobs block (omit unbuilt tiles; omit block if 0)
    built_tiles = []
    for item in cfg.MOST_REQUESTED:
        sp_slug = cfg.sub_pillar_slug(item["sub"])
        if cfg.page_exists(sp_slug):
            built_tiles.append(f'''            <a class="nav-drawer__tile" href="{prefix}{sp_slug}/"{aria_curr(sp_slug)}>
              <span class="nav-drawer__tile-code" style="border-bottom-color:{item["accent"]}" aria-hidden="true">{item["code"]}</span>
              <span class="nav-drawer__tile-label">{item["label"]}</span>
            </a>''')
    most_req_html = ""
    if built_tiles:
        most_req_html = f'''
        <div class="nav-drawer__section-label">MOST-REQUESTED JOBS</div>
        <div class="nav-drawer__tiles">
{chr(10).join(built_tiles)}
        </div>'''

    # Service areas count {k}
    k_towns = len(active_towns)
    areas_sub_label = f"({cfg.MAIN_CITY['name']} + {k_towns} Towns)"

    # Supporting row links in mobile drawer (omit until built)
    drawer_supporting = []
    if cfg.page_exists(calc_slug):
        drawer_supporting.append(f'''        <a class="nav-drawer__row" href="{prefix}{calc_slug}/"{aria_curr(calc_slug)}>
          <span class="nav-drawer__row-text"><span class="ui-strong">Land Clearing Cost Calculator</span></span>
          <span class="nav-drawer__chev" aria-hidden="true">&rsaquo;</span>
        </a>''')
    if cfg.page_exists(tips_slug):
        t_curr = ' aria-current="page"' if (clean == tips_slug or clean.startswith(tips_slug + "/")) else ""
        drawer_supporting.append(f'''        <a class="nav-drawer__row" href="{prefix}{tips_slug}/"{t_curr}>
          <span class="nav-drawer__row-text"><span class="ui-strong">Lot Clearing Tips &amp; Cost Guides</span></span>
          <span class="nav-drawer__chev" aria-hidden="true">&rsaquo;</span>
        </a>''')
    drawer_supporting_html = ("\n" + "\n".join(drawer_supporting)) if drawer_supporting else ""

    # Mobile drawer 3 silo sub-panels
    sub_panels = []
    for key in cfg.SILO_ORDER:
        silo = cfg.SILOS[key]
        p_slug = cfg.pillar_slug(key)
        banner_html = ""
        if cfg.page_exists(p_slug):
            banner_html = f'''        <a class="nav-drawer__pillar-banner" href="{prefix}{p_slug}/"{aria_curr(p_slug)} style="border-left-color:{silo["accent"]}">
          <span class="nav-drawer__pillar-tag">CORE SERVICE OVERVIEW</span>
          <span class="nav-drawer__pillar-title">{silo["name"]} in {cfg.MAIN_CITY["name"]}, {cfg.MAIN_CITY["state"]} <span aria-hidden="true">&rarr;</span></span>
          <span class="nav-drawer__pillar-desc">{silo["menu_desc"]}</span>
        </a>'''

        sub_rows = []
        for sub in silo["subs"]:
            sp_slug = cfg.sub_pillar_slug(sub["slug"])
            if cfg.page_exists(sp_slug):
                sub_rows.append(f'        <a class="nav-drawer__subrow" href="{prefix}{sp_slug}/"{aria_curr(sp_slug)}><span>{sub["name"]}</span><span aria-hidden="true">&rsaquo;</span></a>')
        subs_block = ""
        if sub_rows:
            subs_block = f'\n        <div class="nav-drawer__section-label">{silo["name"].upper()} SERVICES</div>\n' + "\n".join(sub_rows)

        town_Links = []
        for t in cfg.WAVE_1_TOWNS + cfg.WAVE_2_TOWNS:
            tp_slug = cfg.town_page_slug(silo["slug"], t["slug"])
            if cfg.page_exists(tp_slug):
                town_Links.append(f'          <a class="nav-drawer__town-pill" href="{prefix}{tp_slug}/"{aria_curr(tp_slug)}>{t["name"]}, {cfg.MAIN_CITY["state"]} <span aria-hidden="true">&rarr;</span></a>')
        towns_block = ""
        if town_Links:
            towns_block = f'\n        <div class="nav-drawer__section-label">{silo["name"].upper()} BY TOWN</div>\n        <div class="nav-drawer__town-grid">\n' + "\n".join(town_Links) + "\n        </div>"

        sub_panels.append(f'''      <div id="nav-panel-{key}" class="nav-drawer__subpanel" data-nav-subpanel hidden>
{banner_html}{subs_block}{towns_block}
      </div>''')
    sub_panels_html = "\n\n".join(sub_panels)

    # Mobile drawer panel-areas
    area_rows = []
    if cfg.page_exists(land_p):
        area_rows.append(f'''        <a class="nav-drawer__row" href="{prefix}{land_p}/"{aria_curr(land_p)}>
          <span class="nav-drawer__row-text">
            <span class="ui-strong">{cfg.MAIN_CITY["name"]}, {cfg.MAIN_CITY["state"]}</span>
            <span class="nav-drawer__row-sub">{cfg.COUNTY}</span>
          </span>
          <span class="nav-drawer__chev" aria-hidden="true">&rsaquo;</span>
        </a>''')
    for t, t_target in active_towns:
        area_rows.append(f'''        <a class="nav-drawer__row" href="{prefix}{t_target}/"{aria_curr(t_target)}>
          <span class="nav-drawer__row-text">
            <span class="ui-strong">{t["name"]}, {cfg.MAIN_CITY["state"]}</span>
            <span class="nav-drawer__row-sub">{t["card_meta"]}</span>
          </span>
          <span class="nav-drawer__chev" aria-hidden="true">&rsaquo;</span>
        </a>''')
    area_rows_html = "\n".join(area_rows)

    return f'''  <aside class="site-topbar" aria-label="Announcement &amp; Direct Contact">
    <div class="site-topbar__inner">
      <div class="site-topbar__left">
        <span class="site-topbar__badge">INSURED &middot; LOCAL CREW</span>
        <span class="site-topbar__text">{cfg.ANNOUNCEMENT_TEXT}</span>
      </div>
      <div class="site-topbar__right">
        <span>Direct Owner Line:</span>
        <a class="site-topbar__phone" href="{cfg.PHONE_TEL}">{cfg.PHONE_DISPLAY}</a>
        <span class="site-topbar__dot" aria-hidden="true">&bull;</span>
        <a class="site-topbar__estimate" href="{est_href}">Get Free Estimate</a>
      </div>
    </div>
  </aside>

  <header class="site-header" data-nav-root>
    <div class="site-header__inner">
      <a class="site-header__brand" href="{brand_href}">
        <img class="site-header__logo" src="{prefix}images/logo-header.avif" alt="{cfg.BRAND}" width="148" height="80">
      </a>

      <nav class="site-nav" aria-label="Main Navigation">
        <ul class="site-nav__list">
          <li class="site-nav__mega-item" data-nav-mega-item>
            <button type="button" class="site-nav__mega-trigger" id="nav-mega-trigger" aria-expanded="false" aria-controls="nav-mega">
              All Services <span class="site-nav__caret" aria-hidden="true">&#9662;</span>
            </button>
            <div class="nav-mega" id="nav-mega" role="region" aria-label="All Services and Service Areas" hidden>
              <div class="nav-mega__inner">
                <div class="nav-mega__grid">
{mega_cols_html}
                </div>
                <div class="nav-mega__footer">
                  <div class="nav-mega__areas">
                    <span class="nav-mega__areas-label">SERVICE AREAS:</span>
{area_pills_html}
                  </div>
                  <div class="nav-mega__ctas">
                    <a class="nav-mega__phone" href="{cfg.PHONE_TEL}">{cfg.PHONE_DISPLAY}</a>
                    <a class="btn btn--primary btn--sm" href="{est_href}">Free On-Site Estimate</a>
                  </div>
                </div>
              </div>
            </div>
          </li>
{top_links_html}
        </ul>
      </nav>

      <div class="site-header__actions">
        <a class="btn btn--primary site-header__cta-desktop" href="{est_href}" data-nav-desktop-only>Free On-Site Estimate</a>
        <a class="site-header__mobile-call" href="{cfg.PHONE_TEL}" aria-label="Call {cfg.PHONE_DISPLAY}" data-nav-mobile-only>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>
        </a>
        <button type="button" class="site-header__mobile-toggle" id="nav-drawer-toggle" aria-label="Open navigation menu" aria-expanded="false" aria-controls="nav-drawer" data-nav-mobile-only>
          <span class="site-header__bar" aria-hidden="true"></span>
          <span class="site-header__bar" aria-hidden="true"></span>
          <span class="site-header__bar" aria-hidden="true"></span>
        </button>
      </div>
    </div>

    <div class="nav-drawer" id="nav-drawer" aria-hidden="true" data-nav-mobile-only>
      <div class="nav-drawer__topbar">
        <span class="nav-drawer__title" id="nav-drawer-title">Main Menu</span>
        <button type="button" class="nav-drawer__back" id="nav-drawer-back" hidden>
          <span aria-hidden="true">&lsaquo;</span> Main Menu
        </button>
        <button type="button" class="nav-drawer__close" id="nav-drawer-close" aria-label="Close navigation menu">
          <span aria-hidden="true">&times;</span>
        </button>
      </div>

      <div class="nav-drawer__main" id="nav-drawer-main">
        <div class="nav-drawer__section-label">SERVICES</div>
{drawer_silo_rows_html}{most_req_html}
        <button type="button" class="nav-drawer__row" data-nav-panel="nav-panel-areas" aria-controls="nav-panel-areas" aria-expanded="false">
          <span class="nav-drawer__row-text">
            <span class="ui-strong">Service Areas <span class="nav-drawer__row-inline-sub">{areas_sub_label}</span></span>
          </span>
          <span class="nav-drawer__chev" aria-hidden="true">&rsaquo;</span>
        </button>{drawer_supporting_html}
        <div class="nav-drawer__section-label">HELPFUL LINKS</div>
        <a class="nav-drawer__row" href="{est_href}">
          <span class="nav-drawer__row-text"><span class="ui-strong">Request Free On-Site Estimate</span></span>
          <span class="nav-drawer__chev" aria-hidden="true">&rsaquo;</span>
        </a>
        <a class="nav-drawer__row" href="{cfg.PHONE_TEL}">
          <span class="nav-drawer__row-text"><span class="ui-strong">Call Owner: {cfg.PHONE_DISPLAY}</span></span>
          <span class="nav-drawer__chev" aria-hidden="true">&rsaquo;</span>
        </a>
      </div>

{sub_panels_html}

      <div id="nav-panel-areas" class="nav-drawer__subpanel" data-nav-subpanel hidden>
        <div class="nav-drawer__section-label">GASTONIA &amp; GASTON COUNTY</div>
{area_rows_html}
      </div>
    </div>
  </header>'''


def render_footer(page_slug, has_estimate_id=True):
    """Build global footer + mobile sticky CTA bar from config. No physical address."""
    prefix, _, est_href = page_vars(page_slug, has_estimate_id)

    # Services column
    svc_items = []
    for key in cfg.SILO_ORDER:
        silo = cfg.SILOS[key]
        p_slug = cfg.pillar_slug(key)
        href = f"{prefix}{p_slug}/"
        if cfg.page_exists(p_slug):
            svc_items.append(f'            <li><a class="site-footer__link" href="{href}">{silo["name"]} in {cfg.MAIN_CITY["name"]}</a></li>')
        else:
            svc_items.append(f'            <li><span class="site-footer__link site-footer__link--proposed" data-href="{href}">{silo["name"]} in {cfg.MAIN_CITY["name"]}</span></li>')
    svc_html = "\n".join(svc_items)

    # Service areas column (Gastonia + Wave 1 towns)
    area_items = []
    land_p = cfg.pillar_slug("land")
    g_href = f"{prefix}{land_p}/"
    if cfg.page_exists(land_p):
        area_items.append(f'            <li><a class="site-footer__link" href="{g_href}">{cfg.MAIN_CITY["name"]}, {cfg.MAIN_CITY["state"]}</a></li>')
    else:
        area_items.append(f'            <li><span class="site-footer__link site-footer__link--proposed" data-href="{g_href}">{cfg.MAIN_CITY["name"]}, {cfg.MAIN_CITY["state"]}</span></li>')

    for t in cfg.WAVE_1_TOWNS:
        t_target = town_link_for_nav(t["slug"])
        default_slug = cfg.town_page_slug("land-clearing", t["slug"])
        if t_target:
            area_items.append(f'            <li><a class="site-footer__link" href="{prefix}{t_target}/">{t["name"]}, {cfg.MAIN_CITY["state"]}</a></li>')
        else:
            area_items.append(f'            <li><span class="site-footer__link site-footer__link--proposed" data-href="{prefix}{default_slug}/">{t["name"]}, {cfg.MAIN_CITY["state"]}</span></li>')
    areas_html = "\n".join(area_items)

    # Resources & Legal column
    res_items = []
    for k in ("calculator", "tips"):
        sp = cfg.SUPPORTING[k]
        href = f"{prefix}{sp['slug']}/"
        if cfg.page_exists(sp["slug"]):
            res_items.append(f'            <li><a class="site-footer__link" href="{href}">{sp["label"]}</a></li>')
        else:
            res_items.append(f'            <li><span class="site-footer__link site-footer__link--proposed" data-href="{href}">{sp["label"]}</span></li>')

    legal_labels = [
        ("privacy-policy", "Privacy Policy"),
        ("cookies-policy", "Cookies Policy"),
        ("terms-and-conditions", "Terms &amp; Conditions"),
    ]
    for l_slug, l_label in legal_labels:
        href = f"{prefix}{l_slug}/"
        if cfg.page_exists(l_slug):
            res_items.append(f'            <li><a class="site-footer__link" href="{href}">{l_label}</a></li>')
        else:
            res_items.append(f'            <li><span class="site-footer__link site-footer__link--proposed" data-href="{href}">{l_label}</span></li>')
    res_html = "\n".join(res_items)

    return f'''  <footer class="site-footer" data-footer-root>
    <div class="site-footer__inner">
      <div class="site-footer__grid">
        <div class="site-footer__brand-col">
          <img class="site-footer__logo" src="{prefix}images/logo-footer.avif" alt="{cfg.BRAND}" width="211" height="75" loading="lazy">
          <p class="site-footer__blurb">Owner-operated land clearing, forestry mulching, and brush clearing across {cfg.MAIN_CITY["name"]} and {cfg.COUNTY}, NC. Fully insured.</p>
          <p class="site-footer__meta">
            <span class="ui-strong">Service Area:</span> {cfg.MAIN_CITY["name"]} &amp; {cfg.COUNTY}, NC<br>
            <span class="ui-strong">Hours:</span> {cfg.HOURS_DISPLAY}
          </p>
        </div>

        <div class="site-footer__col">
          <h3 class="site-footer__heading">CORE SERVICES</h3>
          <ul class="site-footer__list">
{svc_html}
          </ul>
        </div>

        <div class="site-footer__col">
          <h3 class="site-footer__heading">SERVICE AREAS</h3>
          <ul class="site-footer__list site-footer__list--two-col">
{areas_html}
          </ul>
        </div>

        <div class="site-footer__col">
          <h3 class="site-footer__heading">DIRECT LINE</h3>
          <a class="site-footer__phone" href="{cfg.PHONE_TEL}">{cfg.PHONE_DISPLAY}</a>
          <span class="site-footer__area-tag">{cfg.MAIN_CITY["name"]}, NC &middot; {cfg.COUNTY}</span>
          <a class="btn btn--primary btn--sm site-footer__cta" href="{est_href}">Free On-Site Estimate</a>
          <h3 class="site-footer__heading site-footer__heading--sub">RESOURCES &amp; LEGAL</h3>
          <ul class="site-footer__list">
{res_html}
          </ul>
        </div>
      </div>

      <div class="site-footer__bottom">
        <span>&copy; 2026 {cfg.BRAND} &middot; {cfg.DOMAIN}</span>
        <span>Made on this side of the Catawba.</span>
      </div>
    </div>
  </footer>

  <aside class="mobile-sticky-cta" aria-label="Mobile Quick Action Bar">
    <div class="mobile-sticky-cta__inner">
      <a href="{cfg.PHONE_TEL}" class="mobile-sticky-cta__call" aria-label="Call Operator {cfg.PHONE_DISPLAY}">
        <svg class="mobile-sticky-cta__icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>
        <span>Call Operator</span>
      </a>
      <a href="{est_href}" class="mobile-sticky-cta__quote">Free Estimate</a>
    </div>
  </aside>'''


def ld_organization():
    """Build sitewide Organization JSON-LD node (no physical address per §8)."""
    return {
        "@type": "Organization",
        "@id": f"{cfg.BASE_URL}/#organization",
        "name": cfg.BRAND,
        "url": f"{cfg.BASE_URL}/",
        "telephone": cfg.PHONE_SCHEMA,
        "logo": {
            "@type": "ImageObject",
            "@id": f"{cfg.BASE_URL}/#logo",
            "url": f"{cfg.BASE_URL}/images/logo-header.avif",
            "width": 148,
            "height": 80,
        },
        "areaServed": {
            "@type": "AdministrativeArea",
            "name": "Gaston County, North Carolina",
        },
    }


def ld_website():
    """Build sitewide WebSite JSON-LD node linked to Organization."""
    return {
        "@type": "WebSite",
        "@id": f"{cfg.BASE_URL}/#website",
        "url": f"{cfg.BASE_URL}/",
        "name": cfg.BRAND,
        "publisher": {"@id": f"{cfg.BASE_URL}/#organization"},
    }


def ld_image(page_url, img_name, caption):
    """Build ImageObject JSON-LD node for a page's primary hero/feature photo."""
    w, h = cfg.IMG_SIZES.get(img_name, (1600, 900))
    return {
        "@type": "ImageObject",
        "@id": f"{page_url}#primaryimage",
        "url": f"{cfg.BASE_URL}/images/{img_name}.jpg",
        "width": w,
        "height": h,
        "caption": strip_tags(caption),
    }


def ld_webpage(page_url, name, description, breadcrumb_id=None, has_primary_image=True):
    """Build WebPage JSON-LD node linked to WebSite and business."""
    node = {
        "@type": "WebPage",
        "@id": f"{page_url}#webpage",
        "url": page_url,
        "name": strip_tags(name),
        "description": strip_tags(description),
        "isPartOf": {"@id": f"{cfg.BASE_URL}/#website"},
        "about": {"@id": f"{cfg.BASE_URL}/#business"},
    }
    if has_primary_image:
        node["primaryImageOfPage"] = {"@id": f"{page_url}#primaryimage"}
    if breadcrumb_id:
        node["breadcrumb"] = {"@id": breadcrumb_id}
    return node


def ld_business(city=None, all_cities=False):
    """Build LocalBusiness / HomeAndConstructionBusiness JSON-LD node (no address anywhere per §8)."""
    if all_cities:
        places = [{"@type": "City", "name": cfg.MAIN_CITY["name"], "containedInPlace": {"@type": "AdministrativeArea", "name": "Gaston County, North Carolina"}}]
        for t in cfg.WAVE_1_TOWNS:
            places.append({"@type": "City", "name": t["name"], "containedInPlace": {"@type": "AdministrativeArea", "name": "Gaston County, North Carolina"}})
        area_served = places
    else:
        c_name = city or cfg.MAIN_CITY["name"]
        area_served = {
            "@type": "City",
            "name": c_name,
            "containedInPlace": {"@type": "AdministrativeArea", "name": "Gaston County, North Carolina"},
        }
    return {
        "@type": ["LocalBusiness", "HomeAndConstructionBusiness"],
        "@id": f"{cfg.BASE_URL}/#business",
        "name": cfg.BRAND,
        "url": f"{cfg.BASE_URL}/",
        "telephone": cfg.PHONE_SCHEMA,
        "openingHours": cfg.HOURS_SCHEMA,
        "areaServed": area_served,
        "parentOrganization": {"@id": f"{cfg.BASE_URL}/#organization"},
    }


def ld_service(service_name, city, slug):
    return {
        "@type": "Service",
        "name": f"{service_name} in {city}, NC",
        "serviceType": service_name,
        "provider": {"@id": f"{cfg.BASE_URL}/#business"},
        "areaServed": {
            "@type": "City",
            "name": city,
            "containedInPlace": {"@type": "State", "name": "North Carolina"},
        },
        "url": f"{cfg.BASE_URL}/{slug.strip('/')}/",
    }


def ld_breadcrumbs(items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": strip_tags(name), "item": url}
            for i, (name, url) in enumerate(items, 1)
        ],
    }


def ld_faq(faqs):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": strip_tags(q),
                "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)},
            }
            for q, a in faqs
        ],
    }


def ld_script(graph):
    payload = {"@context": "https://schema.org", "@graph": graph}
    txt = json.dumps(payload, indent=2, ensure_ascii=False)
    indented = "\n".join("  " + line for line in txt.splitlines())
    return f'  <script type="application/ld+json">\n{indented}\n  </script>'


def render_head(title, meta_desc, page_slug, og_image="crowders-mountain", ld_graph=None, extra_css=None, og_type="website", noindex=False, og_image_alt=None):
    prefix, _, _ = page_vars(page_slug)
    clean = "" if page_slug in (None, "", ".", "index.html") else page_slug.strip("/")
    canonical = f"{cfg.BASE_URL}/" if not clean or page_slug == "404.html" else f"{cfg.BASE_URL}/{clean}/"
    t_esc = title.replace('"', "&quot;")
    m_esc = meta_desc.replace('"', "&quot;")
    og_img_url = f"{cfg.BASE_URL}/images/{og_image}.jpg"
    og_w, og_h = cfg.IMG_SIZES.get(og_image, (1600, 900))
    alt_esc = (og_image_alt or title).replace('"', "&quot;")

    ga_block = ""
    if cfg.ANALYTICS_ID:
        ga_block = f'''  <script async src="https://www.googletagmanager.com/gtag/js?id={cfg.ANALYTICS_ID}"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', '{cfg.ANALYTICS_ID}');
  </script>\n'''

    robots_meta = '  <meta name="robots" content="noindex, follow">\n' if noindex else ""
    extra_links = ""
    if extra_css:
        for css_file in extra_css:
            extra_links += f'  <link rel="stylesheet" href="{prefix}{css_file}">\n'

    ld_html = (ld_script(ld_graph) + "\n") if ld_graph else ""

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
{ga_block}  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{m_esc}">
{robots_meta}  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:locale" content="en_US">
  <meta property="og:site_name" content="{cfg.BRAND}">
  <meta property="og:title" content="{t_esc}">
  <meta property="og:description" content="{m_esc}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{og_img_url}">
  <meta property="og:image:secure_url" content="{og_img_url}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="{og_w}">
  <meta property="og:image:height" content="{og_h}">
  <meta property="og:image:alt" content="{alt_esc}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{t_esc}">
  <meta name="twitter:description" content="{m_esc}">
  <meta name="twitter:image" content="{og_img_url}">
  <meta name="twitter:image:alt" content="{alt_esc}">
  <link rel="icon" href="{prefix}favicon.ico" sizes="any">
  <link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png">
  <link rel="preload" href="{prefix}fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{prefix}fonts/font-21-ef5e9715.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{prefix}fonts/fonts.css">
  <link rel="stylesheet" href="{prefix}style.css">
  <script>document.documentElement.classList.add('js');</script>
{extra_links}{ld_html}</head>
<body>
'''


PLACEHOLDER_IMG_PREFIX = "placeholder-"


def placeholder_notice(img_name):
    """HTML comment flagging a stand-in photo so the owner knows to send a real one.
    `python tools/qa.py` also lists every placeholder photo still in use."""
    return (f'<!-- TODO(OWNER): PLACEHOLDER PHOTO "{img_name}". This is a stand-in studio image. '
            f'Please send a real photo of YOUR machine / crew on a Gaston County job to replace it '
            f'(save as images/{img_name}.jpg/.webp/.avif or rename it and update the generator). -->')


def picture(img_name, alt="", lazy=True, hero=False, prefix="../", priority=False):
    """<picture> with AVIF (when the .avif file exists) -> WebP -> JPG fallback."""
    w, h = cfg.IMG_SIZES.get(img_name, (1600, 900))
    alt_attr = ' alt="" aria-hidden="true"' if hero else f' alt="{alt}"'
    lazy_attr = ' loading="lazy"' if (lazy and not hero and not priority) else ""
    prio_attr = ' fetchpriority="high"' if (hero or priority) else ""
    img_dir = os.path.join(cfg.SITE_ROOT, "images")
    sources = ""
    if os.path.isfile(os.path.join(img_dir, f"{img_name}.avif")):
        sources += f'<source type="image/avif" srcset="{prefix}images/{img_name}.avif">'
    if os.path.isfile(os.path.join(img_dir, f"{img_name}.webp")):
        sources += f'<source type="image/webp" srcset="{prefix}images/{img_name}.webp">'
    notice = placeholder_notice(img_name) if img_name.startswith(PLACEHOLDER_IMG_PREFIX) else ""
    return (f'{notice}<picture data-placeholder-photo="{img_name}">' if notice else '<picture>') + (
            f'{sources}'
            f'<img src="{prefix}images/{img_name}.jpg"{alt_attr}{lazy_attr}{prio_attr} width="{w}" height="{h}">'
            f'</picture>')


# Thin line icons for the trust bar (decorative, aria-hidden)
TRUST_ICONS = [
    # owner / person
    '<circle cx="12" cy="8" r="3.6"/><path d="M4.5 20c.9-3.9 4-6 7.5-6s6.6 2.1 7.5 6"/>',
    # shield with check
    '<path d="M12 3l7 2.8v5.4c0 4.4-3 8-7 9.8-4-1.8-7-5.4-7-9.8V5.8z"/><path d="M8.8 12.2l2.2 2.2 4.3-4.6"/>',
    # clipboard
    '<rect x="5.5" y="4.5" width="13" height="16" rx="2"/><path d="M9 4.5V3.5h6v1M8.8 11h6.4M8.8 15h4.4"/>',
    # leaf
    '<path d="M5 19c0-8 5-13.5 14-14-0.3 9-5.8 14-14 14z"/><path d="M5 19c3-4 6-6.5 9.5-8.5"/>',
]


def trust_icon(i):
    return (f'<svg class="svc-trust__icon" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
            f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{TRUST_ICONS[i % len(TRUST_ICONS)]}</svg>')


SILO_ICONS = {
    "land": (
        '<path d="M12 13.5V20M3.5 20h17"/>'
        '<path d="M7.8 13.5a4.2 4.2 0 0 1-.5-8.3 5 5 0 0 1 9.4 0 4.2 4.2 0 0 1-.5 8.3Z"/>'
        '<path d="M12 9.5l-2.2 2M12 11.2l2.3-1.8"/>'
    ),
    "forestry": (
        '<rect x="2.5" y="15.5" width="13.5" height="4.5" rx="2.25"/>'
        '<circle cx="5.5" cy="17.75" r="0.9"/><circle cx="9.25" cy="17.75" r="0.9"/><circle cx="13" cy="17.75" r="0.9"/>'
        '<path d="M5 15.5l1.2-6.5h6.3l1.8 6.5M4 9h9.5M13.8 11.5l4.2 2.2M18 10.5h3v7.5h-3z"/>'
    ),
    "brush": (
        '<path d="M4 20c2.2-6.8 7.2-11.8 15.5-14"/>'
        '<path d="M8.2 13.8l-2.6-.7M12.2 10l-.6-2.5M16 7.8l2.1 1.5"/>'
        '<path d="M19 12v8M14 14.5V20M3 20h18"/>'
    ),
}


def silo_icon(silo_key):
    svg_inner = SILO_ICONS.get(silo_key, SILO_ICONS["land"])
    return (f'<span class="silo-card__icon" aria-hidden="true">'
            f'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" '
            f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{svg_inner}</svg>'
            f'</span>')


def render_form_card(form_id="estimate", title="Get a Free On-Site Estimate", sub="Tell us about your lot. You'll hear back directly from the operator who walks and clears the property.", selected_option="Land Clearing", city="Gastonia", notes_label="Anything we should know about the lot?", notes_ph="Pine and sweetgum, trees to save, driveway access, timeline..."):
    opts = ["Land Clearing", "Forestry Mulching", "Brush Clearing", "Right-of-Way Clearing", "Not sure yet"]
    opts_html = "\n".join(f'              <option{" selected" if x == selected_option else ""}>{x}</option>' for x in opts)
    return f'''        <div class="form-card" id="{form_id}">
          <h2 class="form-card__title">{title}</h2>
          <p class="form-card__sub">{sub}</p>
          <form action="{cfg.FORM_ENDPOINT}" method="POST" data-estimate-form>
            <div class="form-card__grid">
              <div class="form-card__field">
                <label class="form-card__label" for="f-name">Full Name <span class="form-card__req" aria-hidden="true">*</span></label>
                <input class="form-card__input" id="f-name" name="name" type="text" autocomplete="name" placeholder="First and last name" required>
              </div>
              <div class="form-card__field">
                <label class="form-card__label" for="f-phone">Phone <span class="form-card__req" aria-hidden="true">*</span></label>
                <input class="form-card__input" id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="(704) 555-0199" required>
              </div>
              <div class="form-card__field">
                <label class="form-card__label" for="f-service">Service Needed</label>
                <select class="form-card__select" id="f-service" name="service">
{opts_html}
                </select>
              </div>
              <div class="form-card__field">
                <label class="form-card__label" for="f-size">Property Size</label>
                <select class="form-card__select" id="f-size" name="size">
                  <option>Under 1 acre</option>
                  <option>1 to 3 acres</option>
                  <option>3 to 10 acres</option>
                  <option>10+ acres</option>
                  <option>Not sure</option>
                </select>
              </div>
              <div class="form-card__field form-card__field--full">
                <label class="form-card__label" for="f-address">Property Address or Area</label>
                <input class="form-card__input" id="f-address" name="address" type="text" autocomplete="street-address" placeholder="Street, road, or neighborhood in {city}">
              </div>
              <div class="form-card__field form-card__field--full">
                <label class="form-card__label" for="f-notes">{notes_label}</label>
                <textarea class="form-card__textarea" id="f-notes" name="notes" rows="3" placeholder="{notes_ph}"></textarea>
              </div>
            </div>
            <div class="form-card__hp" aria-hidden="true">
              <label>Leave this field empty <input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label>
            </div>
            <button class="btn btn--primary btn--block form-card__submit" type="submit">Request Free On-Site Estimate</button>
            <p class="form-card__fine">No obligation. Prefer to talk? Call <a href="{cfg.PHONE_TEL}">{cfg.PHONE_DISPLAY}</a>.</p>
          </form>
          <div class="form-card__success" role="status" hidden>
            <span class="form-card__check" aria-hidden="true">&#10003;</span>
            <h3>Thanks, we&rsquo;ve got it.</h3>
            <p>Keep your phone handy &mdash; we&rsquo;ll call you from <a href="{cfg.PHONE_TEL}">{cfg.PHONE_DISPLAY}</a> to set up your lot walk-through.</p>
          </div>
          <div class="form-card__error" role="alert" hidden>
            <p><strong>Sorry, your request didn&rsquo;t go through.</strong> Please call <a href="{cfg.PHONE_TEL}">{cfg.PHONE_DISPLAY}</a> or email <a href="mailto:{cfg.LEAD_EMAIL}">{cfg.LEAD_EMAIL}</a>.</p>
          </div>
        </div>'''


def render_price_card(prefix="../", small_lot_note="Clearing a quarter-acre backyard, fence line, trail, or private easement? Smaller jobs and narrow corridors are welcome and are priced by equipment access, travel distance, and any slopes, surface rock, or tight obstacles."):
    calc_slug = cfg.SUPPORTING["calculator"]["slug"]
    calc_href = f"{prefix}{calc_slug}/"
    if cfg.page_exists(calc_slug):
        cta_html = f'<a class="price-card__cta" href="{calc_href}">Try the Interactive Cost Calculator &rarr;</a>'
    else:
        cta_html = f'<div class="price-card__cta price-card__cta--proposed" data-href="{calc_href}">Cost Calculator (Coming Soon)</div>'

    return f'''<!-- SYNC:PRICE_CARD:START -->
            <div class="price-card" aria-label="Per-Acre Price Guide">
              <span class="price-card__badge">GASTON COUNTY PRICE GUIDE</span>
              <span class="price-card__amount">$2,000 - $8,000 <span>per acre</span></span>
              <p class="price-card__sub">Planning range for full-acreage work across Gaston County. Stump grinding and full stump and root ball removal are quoted separately.</p>
              <span class="price-card__label">WHAT CHANGES THE PRICE:</span>
              <ul class="price-card__list">
                <li><span class="ui-strong">Density &amp; tree size:</span> Light saplings and brush vs. dense woodland or trees 8&Prime; and wider that require excavator removal and haul-off.</li>
                <li><span class="ui-strong">Terrain &amp; slope:</span> Flat pasture vs. steep South Fork bluffs, gullies, or foothill ridges.</li>
                <li><span class="ui-strong">Equipment access:</span> Wide gate or road frontage vs. tight backyard or infill lot entry.</li>
                <li><span class="ui-strong">Rocks &amp; obstacles:</span> Piedmont granite outcrops, wet bottoms, fences, or outbuildings to work around.</li>
              </ul>
              <p class="price-card__small-note">{small_lot_note}</p>
              {cta_html}
            </div>
<!-- SYNC:PRICE_CARD:END -->'''


def sub_pillar_wws_cards(silo_key, sub_slug, sub_name):
    """Per §7.3: first card = parent core pillar (labeled 'Main Service Page'), then 6 Wave 1 town child cards."""
    silo = cfg.SILOS[silo_key]
    p_slug = cfg.pillar_slug(silo_key)
    cards = [
        {
            "slug": p_slug,
            "tag": "Main Service Page",
            "name": f"{silo['name']} in {cfg.MAIN_CITY['name']}, {cfg.MAIN_CITY['state']}",
            "meta": f"Complete {silo['name'].lower()} overview, methods, and Gaston County pricing guide.",
        }
    ]
    for t in cfg.WAVE_1_TOWNS:
        cards.append(
            {
                "slug": f"{sub_slug}-{t['slug']}",
                "tag": f"{t['card_meta']} · NC",
                "name": f"{sub_name} in {t['name']}, NC",
                "meta": t["note"],
            }
        )
    return cards


def core_child_wws_cards(silo_key, current_town_slug):
    """Per §7.4: first card = parent core pillar (labeled 'Main Service Page'),
    then the same core service in every other Wave 1 town (siblings)."""
    silo = cfg.SILOS[silo_key]
    p_slug = cfg.pillar_slug(silo_key)
    cards = [
        {
            "slug": p_slug,
            "tag": "Main Service Page",
            "name": f"{silo['name']} in {cfg.MAIN_CITY['name']}, {cfg.MAIN_CITY['state']}",
            "meta": f"Complete {silo['name'].lower()} overview, methods, and Gaston County pricing guide.",
        }
    ]
    for t in cfg.WAVE_1_TOWNS:
        if t["slug"] == current_town_slug:
            continue
        cards.append(
            {
                "slug": cfg.town_page_slug(silo["slug"], t["slug"]),
                "tag": f"{t['card_meta']} · NC",
                "name": f"{silo['name']} in {t['name']}, NC",
                "meta": t["note"],
            }
        )
    return cards


def render_where_we_serve_cards(cards, prefix="../"):
    """Render location cards for Where We Serve.
    Each item in `cards` is a dict: {slug, tag, name, meta}."""
    out = []
    for c in cards:
        href = f"{prefix}{c['slug'].strip('/')}/"
        if cfg.page_exists(c["slug"]):
            out.append(f'''          <a class="area-card" href="{href}">
            <span class="area-card__tag">{c["tag"]}</span>
            <span class="area-card__name">{c["name"]}</span>
            <span class="area-card__meta">{c["meta"]}</span>
            <span class="area-card__link">View local guide &rarr;</span>
          </a>''')
        else:
            out.append(f'''          <div class="area-card area-card--proposed" data-href="{href}">
            <span class="area-card__tag">{c["tag"]}</span>
            <span class="area-card__name">{c["name"]}</span>
            <span class="area-card__meta">{c["meta"]}</span>
          </div>''')
    return "<!-- SYNC:WHERE_WE_SERVE:START -->\n        <div class=\"svc-areas-grid\">\n" + "\n".join(out) + "\n        </div>\n<!-- SYNC:WHERE_WE_SERVE:END -->"


def render_other_services_groups(current_slug, city="Gastonia", city_slug="gastonia-nc", prefix="../"):
    """Build §7.5 Other Services groups in fixed order: Land -> Forestry -> Brush.
    All links are city-matched to `city_slug` and omit `current_slug`."""
    clean_curr = current_slug.strip("/")
    groups = []
    for key in cfg.SILO_ORDER:
        silo = cfg.SILOS[key]
        core_slug = f"{silo['slug']}-{city_slug}"
        omit_head = (core_slug == clean_curr)
        head_href = f"{prefix}{core_slug}/"

        if omit_head:
            head_html = ""
        elif cfg.page_exists(core_slug):
            head_html = f'''          <a class="svc-group__head" href="{head_href}" style="--silo-accent:{silo["accent"]}">
            <div class="svc-group__head-text">
              <span class="svc-group__tag">CORE SERVICE</span>
              <span class="svc-group__title">{silo["name"]} in {city}, NC</span>
              <span class="svc-group__desc">{silo["menu_desc"]}</span>
            </div>
            <span class="svc-group__arrow" aria-hidden="true">&rarr;</span>
          </a>\n'''
        else:
            head_html = f'''          <div class="svc-group__head svc-group__head--proposed" data-href="{head_href}" style="--silo-accent:{silo["accent"]}">
            <div class="svc-group__head-text">
              <span class="svc-group__tag">CORE SERVICE</span>
              <span class="svc-group__title">{silo["name"]} in {city}, NC</span>
              <span class="svc-group__desc">{silo["menu_desc"]}</span>
            </div>
          </div>\n'''

        chips = []
        for sub in silo["subs"]:
            sub_slug = f"{sub['slug']}-{city_slug}"
            if sub_slug == clean_curr:
                continue
            c_href = f"{prefix}{sub_slug}/"
            if cfg.page_exists(sub_slug):
                chips.append(f'            <a class="svc-chip" href="{c_href}">{sub["name"]}</a>')
            else:
                chips.append(f'            <div class="svc-chip svc-chip--proposed" data-href="{c_href}">{sub["name"]}</div>')

        chips_str = "\n".join(chips)
        groups.append(f'''        <div class="svc-group">
{head_html}          <div class="svc-chips">
{chips_str}
          </div>
        </div>''')

    return "<!-- SYNC:OTHER_SERVICES:START -->\n        <div class=\"svc-groups\">\n" + "\n\n".join(groups) + "\n        </div>\n<!-- SYNC:OTHER_SERVICES:END -->"


def sync_sitemap():
    """Rebuild sitemap.xml and robots.txt at SITE_ROOT per §9 rules."""
    today = date.today().isoformat()
    entries = []

    # Discover all index.html files under SITE_ROOT
    for dirpath, _, filenames in os.walk(cfg.SITE_ROOT):
        if "index.html" not in filenames:
            continue
        rel = os.path.relpath(dirpath, cfg.SITE_ROOT).replace("\\", "/")
        if rel == ".":
            slug = ""
        else:
            slug = rel.strip("/")

        # Exclude legal pages
        if slug in cfg.LEGAL_PAGES:
            continue

        # Determine priority per §9
        if slug == "":
            prio = "1.0"
            order_key = (0, "")
        elif slug in {cfg.pillar_slug(k) for k in cfg.SILO_ORDER}:
            prio = "0.9"
            order_key = (1, slug)
        elif slug == cfg.SUPPORTING["calculator"]["slug"]:
            prio = "0.8"
            order_key = (2, slug)
        elif any(slug == cfg.sub_pillar_slug(s["slug"]) for k in cfg.SILO_ORDER for s in cfg.SILOS[k]["subs"]):
            prio = "0.7"
            order_key = (3, slug)
        elif slug == cfg.SUPPORTING["tips"]["slug"] or slug.startswith(cfg.SUPPORTING["tips"]["slug"] + "/"):
            prio = "0.5"
            order_key = (5, slug)
        else:
            prio = "0.6"
            order_key = (4, slug)

        loc = f"{cfg.BASE_URL}/" if slug == "" else f"{cfg.BASE_URL}/{slug}/"
        entries.append((order_key, loc, today, prio))

    entries.sort(key=lambda x: x[0])

    url_blocks = []
    for _, loc, lastmod, prio in entries:
        url_blocks.append(f'''  <url>
    <loc>{loc}</loc>
    <lastmod>{lastmod}</lastmod>
    <priority>{prio}</priority>
  </url>''')

    sm_xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(url_blocks) + "\n</urlset>\n"
    with open(os.path.join(cfg.SITE_ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(sm_xml)

    robots_txt = f"User-agent: *\nAllow: /\n\nSitemap: {cfg.BASE_URL}/sitemap.xml\n"
    with open(os.path.join(cfg.SITE_ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(robots_txt)

    return len(entries)


def render_breadcrumbs(crumbs, prefix="../"):
    """Render visible breadcrumb nav. Last item is current page (span), earlier items are links if built."""
    items = []
    for i, (label, slug) in enumerate(crumbs):
        is_last = (i == len(crumbs) - 1)
        if is_last:
            items.append(f'          <li class="svc-breadcrumb__item"><span aria-current="page">{label}</span></li>')
        else:
            href = prefix if slug == "" else f"{prefix}{slug.strip('/')}/"
            if slug == "" or cfg.page_exists(slug):
                items.append(f'          <li class="svc-breadcrumb__item"><a href="{href}">{label}</a></li>')
            else:
                items.append(f'          <li class="svc-breadcrumb__item"><span data-href="{href}">{label}</span></li>')
    return '''        <nav class="svc-breadcrumb" aria-label="Breadcrumb">
          <ol class="svc-breadcrumb__list">
''' + "\n".join(items) + '''
          </ol>
        </nav>'''


def render_service_page(d):
    """Render a complete 9-section service page per handoff-landclearinggastonia.md §7.1."""
    slug = d["slug"].strip("/")
    city = d.get("city", cfg.MAIN_CITY["name"])
    city_slug = d.get("city_slug", cfg.MAIN_CITY["slug"])
    service_name = d["service_name"]
    prefix = "../"

    # Build JSON-LD @graph (§8)
    crumb_ld_items = []
    for label, c_slug in d["breadcrumbs"]:
        c_url = f"{cfg.BASE_URL}/" if c_slug == "" else f"{cfg.BASE_URL}/{c_slug.strip('/')}/"
        crumb_ld_items.append((label, c_url))

    page_url = f"{cfg.BASE_URL}/{slug}/"
    og_img = d.get("og_image", d.get("hero_image", "full-lot-clearing"))
    og_alt = d.get("og_image_alt", f"{service_name} in {city}, NC — {cfg.BRAND}")
    bc_node = ld_breadcrumbs(crumb_ld_items)
    bc_node["@id"] = f"{page_url}#breadcrumb"

    ld_graph = [
        ld_organization(),
        ld_website(),
        ld_business(city=city, all_cities=False),
        ld_image(page_url=page_url, img_name=og_img, caption=og_alt),
        ld_webpage(page_url=page_url, name=d["title"], description=d["meta_desc"], breadcrumb_id=bc_node["@id"]),
        ld_service(service_name=service_name, city=city, slug=slug),
        bc_node,
        ld_faq(d["faqs"]),
    ]

    head_html = render_head(
        title=d["title"],
        meta_desc=d["meta_desc"],
        page_slug=slug,
        og_image=d.get("og_image", d.get("hero_image", "full-lot-clearing")),
        ld_graph=ld_graph,
        og_image_alt=d.get("og_image_alt", f"{service_name} in {city}, NC — {cfg.BRAND}"),
    )
    header_html = render_header(slug, has_estimate_id=True)
    footer_html = render_footer(slug, has_estimate_id=True)

    # 2. Hero
    breadcrumb_html = render_breadcrumbs(d["breadcrumbs"], prefix=prefix)
    lead_paras = "\n".join(f"            <p>{p}</p>" for p in d["hero_lead"])
    checks_html = "\n".join(
        f'            <li class="svc-hero__check"><span class="check-badge" aria-hidden="true">&#10003;</span><span>{chk}</span></li>'
        for chk in d["hero_checks"]
    )
    form_html = render_form_card(
        form_id="estimate",
        title=d.get("form_title", f"Get a Free {service_name} Estimate"),
        sub=d.get("form_sub", f"Tell us about your {city} property. You'll hear back directly from the operator who walks the lot."),
        selected_option=d.get("form_option", "Land Clearing"),
        city=city,
        notes_label=d.get("notes_label", "What do you need cleared?"),
        notes_ph=d.get("notes_ph", "Trees, underbrush, driveway access, trees to keep, timeline..."),
    )

    # 3. Trust bar (3 fixed items + 1 service/town specific item + required HTML comment)
    t4_strong, t4_sub = d["trust_fourth"]
    trust_items = [
        ("Josh Walks Every Lot", "He meets you on site for your written quote"),
        ("Licensed &amp; Insured", "COI provided before work starts"),
        ("Free On-Site Estimates", "Straight written quote after a boundary walk"),
        (t4_strong, t4_sub),
    ]
    trust_li = "\n".join(
        f'''        <li class="svc-trust__item">
          {trust_icon(i)}
          <div class="svc-trust__text">
            <span class="svc-trust__title">{st}</span>
            <span>{sb}</span>
          </div>
        </li>'''
        for i, (st, sb) in enumerate(trust_items)
    )

    # 4. Process
    steps_li = "\n".join(
        f'''          <li class="svc-step">
            <span class="svc-step__num">{idx:02d}</span>
            <h3 class="svc-step__title">{st_t}</h3>
            <p class="svc-step__desc">{st_d}</p>
          </li>'''
        for idx, (st_t, st_d) in enumerate(d["steps"], 1)
    )
    process_after = f'\n        <div class="svc-process__after">\n          <p>{d["process_after"]}</p>\n        </div>' if d.get("process_after") else ""

    # 5. Where We Serve
    wws_cards_html = render_where_we_serve_cards(d["where_we_serve_cards"], prefix=prefix)

    # 6. Depth copy + figures + price block + callout
    figs_html = "\n".join(
        f'''            <figure class="svc-figure">
              {picture(img, alt=alt, lazy=True, hero=False, prefix=prefix)}
              <figcaption>{cap}</figcaption>
            </figure>'''
        for img, alt, cap in d.get("figures", [])
    )
    price_html = render_price_card(
        prefix=prefix,
        small_lot_note=d.get(
            "small_lot_note",
            "Clearing a smaller residential lot, backyard, fence line, trail, or private easement? Small lots and narrow corridors are always welcome and are priced by equipment access, travel distance, and any hills, surface rock, or tight obstacles.",
        ),
    )

    # Optional decorative photo band between section 6 (depth copy) and section 7 (other services)
    photo_band_html = ""
    if d.get("photo_band"):
        pb = d["photo_band"]
        photo_band_html = f'''
    <!-- PHOTO BAND -->
    <section class="photo-band">
      <div class="photo-band__bg">
        {picture(pb["image"], alt="", lazy=True, hero=False, prefix=prefix)}
      </div>
      <div class="container photo-band__inner">
        <p class="photo-band__quote">{pb["quote"]}</p>
        <p class="photo-band__sub">{pb["sub"]}</p>
      </div>
    </section>
'''

    # 7. Other Services
    other_html = render_other_services_groups(slug, city=city, city_slug=city_slug, prefix=prefix)

    # 8. Why Choose Us
    reasons_cards = "\n".join(
        f'''          <div class="svc-reason">
            <span class="svc-reason__num" aria-hidden="true">{i:02d}</span>
            <h3 class="svc-reason__title">{rt}</h3>
            <p class="svc-reason__desc">{rd}</p>
          </div>'''
        for i, (rt, rd) in enumerate(d["reasons"], 1)
    )

    # 9. FAQs (<details><summary>)
    faq_items = "\n".join(
        f'''          <details class="svc-faq__item"{' open' if i == 0 else ''}>
            <summary class="svc-faq__q">
              <span>{q}</span>
              <span class="svc-faq__icon" aria-hidden="true"></span>
            </summary>
            <div class="svc-faq__a">
              <p>{a}</p>
            </div>
          </details>'''
        for i, (q, a) in enumerate(d["faqs"])
    )

    return f'''{head_html}{header_html}

  <main>
    <!-- 2. HERO -->
    <section class="svc-hero" aria-labelledby="page-title">
      <div class="svc-hero__bg">
        {picture(d.get("hero_image", "crowders-mountain"), alt="", lazy=False, hero=True, prefix=prefix)}
      </div>
      <div class="svc-hero__overlay" aria-hidden="true"></div>
      <div class="container svc-hero__inner">
        <div class="svc-hero__copy">
{breadcrumb_html}
          <div class="eyebrow-group">
            <span class="eyebrow eyebrow--gold">{d["eyebrow"]}</span>
            <span class="eyebrow-rule" aria-hidden="true"></span>
          </div>
          <h1 class="svc-hero__title" id="page-title">{d["h1"]}</h1>
          <div class="svc-hero__lead">
{lead_paras}
          </div>
          <div class="svc-hero__actions">
            <a class="btn btn--primary btn--lg" href="#estimate">Request Free Estimate</a>
            <a class="btn btn--ghost-light btn--lg" href="{cfg.PHONE_TEL}">Call {cfg.PHONE_DISPLAY}</a>
          </div>
          <ul class="svc-hero__checks">
{checks_html}
          </ul>
        </div>

{form_html}
      </div>
    </section>

    <!-- 3. TRUST BAR -->
    <!-- TODO: real Google rating -->
    <section class="svc-trust" aria-label="Why customers trust us">
      <ul class="container svc-trust__list">
{trust_li}
      </ul>
    </section>

    <!-- 4. PROCESS -->
    <section class="section section--dark" aria-labelledby="process-title">
      <div class="container">
        <div class="section-head section-head--split">
          <div>
            <span class="eyebrow eyebrow--gold">{d.get("process_eyebrow", "HOW A JOB GOES")}</span>
            <h2 class="section-title section-title--light" id="process-title">{d["process_h2"]}</h2>
          </div>
          <p class="section-lead section-lead--light">{d["process_intro"]}</p>
        </div>
        <ol class="svc-steps">
{steps_li}
        </ol>{process_after}
      </div>
    </section>

    <!-- 5. WHERE WE SERVE -->
    <section class="section section--sand" aria-labelledby="areas-title">
      <div class="container">
        <div class="section-head section-head--split">
          <div>
            <span class="eyebrow eyebrow--clay">{d.get("areas_eyebrow", "SERVICE AREA")}</span>
            <h2 class="section-title" id="areas-title">{d["areas_h2"]}</h2>
          </div>
          <p class="section-lead">{d["areas_intro"]}</p>
        </div>
{wws_cards_html}
      </div>
    </section>

    <!-- 6. DEPTH COPY -->
    <section class="section section--cream" aria-labelledby="depth-title">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow eyebrow--clay">{d["depth_eyebrow"]}</span>
          <h2 class="section-title" id="depth-title">{d["depth_h2"]}</h2>
        </div>
        <div class="svc-split">
          <div class="svc-prose">
{d["depth_prose_html"]}
          </div>
          <aside class="svc-split__sidebar" aria-label="Photos and pricing guide">
{figs_html}
{price_html}
            <div class="svc-callout">
              <span class="eyebrow eyebrow--gold">FREE ON-SITE WALK-THROUGH</span>
              <h3 class="svc-callout__title">{d.get("callout_title", f"Want Josh to walk your {city} lot?")}</h3>
              <p class="svc-callout__text">{d.get("callout_text", "Tell us where your property is and what you want done. A quick photo helps us get our bearings (never required), and Josh meets you where you choose to give a straight written quote.")}</p>
              <div class="svc-callout__actions">
                <a class="btn btn--primary" href="#estimate">Get Free Estimate</a>
                <a class="btn btn--ghost-light" href="{cfg.PHONE_TEL}">{cfg.PHONE_DISPLAY}</a>
              </div>
            </div>
          </aside>
        </div>
      </div>
    </section>
{photo_band_html}
    <!-- 7. OTHER SERVICES -->
    <section class="section section--light" aria-labelledby="other-title">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow eyebrow--clay">{d.get("other_eyebrow", f"ALL SERVICES IN {city.upper()}")}</span>
          <h2 class="section-title" id="other-title">{d.get("other_h2", f"Other Services We Provide in {city}")}</h2>
          <p class="section-lead">{d.get("other_intro", f"Every land clearing, forestry mulching, and brush clearing service we offer in {city}, NC, grouped by category.")}</p>
        </div>
{other_html}
      </div>
    </section>

    <!-- 8. WHY CHOOSE US -->
    <section class="section section--cream" aria-labelledby="why-title">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow eyebrow--clay">{d.get("why_eyebrow", "WHY FOLKS CALL US")}</span>
          <h2 class="section-title" id="why-title">{d["why_h2"]}</h2>
        </div>
        <div class="svc-reasons">
{reasons_cards}
        </div>
        <div class="svc-why-summary">
          <p>{d["why_copy"]}</p>
        </div>
      </div>
    </section>

    <!-- 9. FAQS -->
    <section class="section section--light" id="faq" aria-labelledby="faq-title">
      <div class="container container--narrow">
        <div class="section-head">
          <span class="eyebrow eyebrow--clay">{d.get("faq_eyebrow", "STRAIGHT ANSWERS")}</span>
          <h2 class="section-title" id="faq-title">{d["faq_h2"]}</h2>
        </div>
        <div class="svc-faq">
{faq_items}
        </div>
      </div>
    </section>

    <!-- CLOSING CTA BAND -->
    <section class="svc-cta" aria-label="Request an estimate">
      <div class="container svc-cta__inner">
        <div class="svc-cta__copy">
          <span class="eyebrow eyebrow--gold">DIRECT LINE TO THE OPERATOR</span>
          <h2 class="svc-cta__title">{d.get("cta_h2", f"Ready to clear your {city} property?")}</h2>
          <p class="svc-cta__sub">{d.get("cta_sub", "Josh walks the lot with you first, agrees on what stays and what goes, and gives you a straight written quote.")}</p>
        </div>
        <div class="svc-cta__actions">
          <a class="btn btn--primary btn--lg" href="#estimate">Request Free Estimate</a>
          <a class="btn btn--ghost-light btn--lg" href="{cfg.PHONE_TEL}">Call {cfg.PHONE_DISPLAY}</a>
        </div>
      </div>
    </section>
  </main>

{footer_html}
  <script src="{prefix}site.js"></script>
</body>
</html>
'''


def write_page(slug, html):
    """Write UTF-8 HTML with LF line endings to SITE_ROOT/{slug}/index.html (or 404.html)."""
    if slug == "404.html":
        out_path = os.path.join(cfg.SITE_ROOT, "404.html")
    elif not slug or slug in (".", "index.html"):
        out_path = os.path.join(cfg.SITE_ROOT, "index.html")
    else:
        parts = [p for p in slug.strip("/").split("/") if p]
        folder = os.path.join(cfg.SITE_ROOT, *parts)
        os.makedirs(folder, exist_ok=True)
        out_path = os.path.join(folder, "index.html")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    return out_path

