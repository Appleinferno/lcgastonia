"""Comprehensive automated QA for landclearinggastonia.com.
Enforces handoff-landclearinggastonia.md §13 and handoff-gastonia-navigation.md §9."""
import os, re, glob, json, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tools.gen import config as cfg
from tools.gen import lib

ROOT = cfg.SITE_ROOT
BASE = cfg.BASE_URL
LEGAL = cfg.LEGAL_PAGES

FORBIDDEN_PLACES = [
    "Charlotte", "Mecklenburg", "Huntersville", "Mint Hill", "Waxhaw",
    "Concord", "Mooresville", "Indian Trail", "Matthews", "Pineville", "Ballantyne",
]

REQUIRED_NAV_IDS = [
    "nav-mega-trigger", "nav-mega", "nav-drawer-toggle", "nav-drawer",
    "nav-drawer-main", "nav-drawer-back", "nav-drawer-title", "nav-drawer-close",
    "nav-panel-land", "nav-panel-forestry", "nav-panel-brush", "nav-panel-areas",
]


def resolve(page_path, href):
    href = href.split("#")[0].split("?")[0]
    if not href:
        return None
    if href.startswith("/"):
        return os.path.normpath(os.path.join(ROOT, href.lstrip("/")))
    return os.path.normpath(os.path.join(os.path.dirname(page_path), href))


def normalize_header(hdr_html, page_slug, has_est):
    prefix, brand_href, est_href = lib.page_vars(page_slug, has_estimate_id=has_est)
    h = hdr_html.replace(' aria-current="page"', "")
    h = h.replace(f'href="{est_href}"', 'href="__EST__"')
    h = h.replace(f'href="{brand_href}"', 'href="__BRAND__"')
    if prefix:
        h = h.replace(f'href="{prefix}', 'href="__PFX__')
        h = h.replace(f'src="{prefix}', 'src="__PFX__')
    else:
        h = re.sub(r'href="(?!http|tel:|mailto:|#|__)(.+?)"', r'href="__PFX__\1"', h)
        h = re.sub(r'src="(?!http|data:|__)(.+?)"', r'src="__PFX__\1"', h)
    return h


def run_qa():
    pages = sorted(glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True))
    p404 = os.path.join(ROOT, "404.html")
    all_files = pages + ([p404] if os.path.isfile(p404) else [])

    broken, stale, issues = [], [], []
    proposed = set()
    ref_norm_header = None

    # Determine built pillars, sub pillars, and town pages
    built_pillars = [cfg.pillar_slug(k) for k in cfg.SILO_ORDER if cfg.page_exists(cfg.pillar_slug(k))]
    built_subs = [
        cfg.sub_pillar_slug(s["slug"])
        for k in cfg.SILO_ORDER
        for s in cfg.SILOS[k]["subs"]
        if cfg.page_exists(cfg.sub_pillar_slug(s["slug"]))
    ]
    built_town_pages = {
        k: [
            cfg.town_page_slug(cfg.SILOS[k]["slug"], t["slug"])
            for t in cfg.WAVE_1_TOWNS + cfg.WAVE_2_TOWNS
            if cfg.page_exists(cfg.town_page_slug(cfg.SILOS[k]["slug"], t["slug"]))
        ]
        for k in cfg.SILO_ORDER
    }

    for p in all_files:
        c = open(p, encoding="utf-8").read()
        rel = os.path.relpath(p, ROOT).replace("\\", "/")
        is_404 = (rel == "404.html")
        folder = "." if rel == "index.html" else ("404.html" if is_404 else os.path.dirname(rel))

        # 1. Broken internal links & assets
        for attr, h in re.findall(r'(?<![\w-])(href|src|srcset)="([^"]*)"', c):
            if not h or h.startswith(("http", "tel:", "mailto:", "#", "data:")):
                continue
            t = resolve(p, h)
            if t is None:
                continue
            ok = os.path.isfile(t) or os.path.isfile(os.path.join(t, "index.html"))
            if not ok:
                broken.append((rel, h))

        # 2. Stale data-href placeholders
        for h in re.findall(r'data-href="([^"]+)"', c):
            t = resolve(p, h)
            proposed.add(os.path.relpath(t, ROOT).replace("\\", "/"))
            if os.path.isfile(os.path.join(t, "index.html")):
                stale.append((rel, h))

        # 2b. 404.html is served by Cloudflare Pages at the *requested* URL (e.g. /foo/bar/),
        #     so every internal asset/link on it must be root-relative ("/...").
        if is_404:
            for attr, h in re.findall(r'(?<![\w-])(href|src|srcset|data-href)="([^"]*)"', c):
                if h.startswith(("/", "http://", "https://", "tel:", "mailto:", "#", "data:")):
                    continue
                issues.append((rel, f"404.html non-root-relative {attr}: {h!r}"))

        # 2c. No photo may repeat on a page (each <picture>/<img> counts once; the hero's
        #     preload / og:image / twitter:image meta tags are not rendered images).
        pic_names = [m.group(1) for m in
                     (re.search(r'images/([\w-]+)\.(?:avif|webp|jpe?g|png)', blk)
                      for blk in re.findall(r'<picture\b.*?</picture>', c, re.S)) if m]
        no_pics = re.sub(r'<picture\b.*?</picture>', " ", c, flags=re.S)
        pic_names += [n for n in re.findall(r'<img [^>]*src="[^"]*images/([\w-]+)\.(?:avif|webp|jpe?g|png)"', no_pics)
                      if not n.startswith("logo")]
        for n in sorted({n for n in pic_names if pic_names.count(n) > 1}):
            issues.append((rel, f"image '{n}' rendered {pic_names.count(n)}x on one page"))

        # 3. H1 count, canonical, og:url, meta description, JSON-LD
        if len(re.findall(r"<h1[ >]", c)) != 1:
            issues.append((rel, f"h1 count = {len(re.findall(r'<h1[ >]', c))}"))

        if not is_404:
            want = f"{BASE}/" if folder == "." else f"{BASE}/{folder}/"
            m = re.search(r'rel="canonical" href="([^"]+)"', c)
            if not m or m.group(1) != want:
                issues.append((rel, f"canonical {m.group(1) if m else None} != {want}"))
            og = re.search(r'property="og:url" content="([^"]+)"', c)
            if not og or og.group(1) != want:
                issues.append((rel, "og:url mismatch"))

        if 'name="description"' not in c:
            issues.append((rel, "missing meta description"))
        else:
            md = re.search(r'name="description" content="([^"]+)"', c)
            if md and not md.group(1).endswith(cfg.META_DESC_SUFFIX):
                issues.append((rel, f"meta description missing suffix '{cfg.META_DESC_SUFFIX}'"))

        # 3b. Open Graph & Twitter Card metadata checks
        for og_prop in ("og:type", "og:locale", "og:site_name", "og:title", "og:description", "og:url",
                        "og:image", "og:image:secure_url", "og:image:type", "og:image:width", "og:image:height", "og:image:alt"):
            if not re.search(rf'property="{re.escape(og_prop)}" content="[^"]+"', c):
                issues.append((rel, f"missing or empty {og_prop}"))
        for tw_name in ("twitter:card", "twitter:title", "twitter:description", "twitter:image", "twitter:image:alt"):
            if not re.search(rf'name="{re.escape(tw_name)}" content="[^"]+"', c):
                issues.append((rel, f"missing or empty {tw_name}"))
        for meta_img_attr in (r'property="og:image"', r'name="twitter:image"'):
            img_m = re.search(rf'{meta_img_attr} content="([^"]+)"', c)
            if img_m:
                img_url = img_m.group(1)
                if not img_url.startswith(f"{BASE}/images/"):
                    issues.append((rel, f"social image not under {BASE}/images/: {img_url}"))
                else:
                    local_img = os.path.join(ROOT, img_url[len(BASE) + 1:].replace("/", os.sep))
                    if not os.path.isfile(local_img):
                        issues.append((rel, f"social image file missing on disk: {img_url}"))

        for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', c, re.S):
            try:
                parsed = json.loads(blk)
                dump_str = json.dumps(parsed)
                for bad_key in ("streetAddress", "PostalAddress", "postalCode", "hasMap", '"geo"'):
                    if bad_key in dump_str:
                        issues.append((rel, f"JSON-LD contains forbidden key {bad_key}"))
            except Exception as e:
                issues.append((rel, f"JSON-LD parse error: {e}"))

        # 4. Service page title & sections
        title_m = re.search(r"<title>(.*?)</title>", c, re.S)
        title = title_m.group(1) if title_m else ""
        h1_m = re.search(r"<h1[^>]*>(.*?)</h1>", c, re.S)
        h1_txt = lib.strip_tags(h1_m.group(1)).strip() if h1_m else ""
        if folder.endswith("-nc"):
            if folder.endswith("-gastonia-nc"):
                if not re.match(rf"^{re.escape(h1_txt)} \| .+$", title) or title.endswith("| Land Clearing Gastonia"):
                    issues.append((rel, f"gastonia service title format: {title}"))
            else:
                if title != f"{h1_txt} | Call {cfg.PHONE_DISPLAY}":
                    issues.append((rel, f"location service title format: {title}"))
            if 'id="estimate"' not in c:
                issues.append((rel, "missing id='estimate' on service page"))
            main_m = re.search(r"<main>(.*?)</main>", c, re.S)
            if main_m:
                m_body = re.sub(r'<div class="form-card".*?</form>', " ", main_m.group(1), flags=re.S)
                wc = len(re.sub(r"<[^>]+>", " ", m_body).split())
                if folder in {cfg.pillar_slug(k) for k in cfg.SILO_ORDER} and wc < 1800:
                    issues.append((rel, f"core pillar word count {wc} < 1800"))
                elif folder in set(built_subs) and wc < 1500:
                    issues.append((rel, f"sub-service pillar word count {wc} < 1500"))
                elif any(folder in t_list for t_list in built_town_pages.values()) and wc < 1000:
                    issues.append((rel, f"core child town word count {wc} < 1000"))
            if folder in set(built_subs) or any(folder in t_list for t_list in built_town_pages.values()):
                silo_k = lib.page_silo(folder)
                want_parent = f"../{cfg.pillar_slug(silo_k)}/"
                wws_m = re.search(r'<!-- SYNC:WHERE_WE_SERVE:START -->(.*?)<!-- SYNC:WHERE_WE_SERVE:END -->', c, re.S)
                if wws_m:
                    first_href = re.search(r'(?:href|data-href)="([^"]+)"', wws_m.group(1))
                    if not first_href or first_href.group(1) != want_parent:
                        issues.append((rel, f"child/sub first Where We Serve card {first_href.group(1) if first_href else None} != {want_parent}"))
                    if "Main Service Page" not in wws_m.group(1):
                        issues.append((rel, "child/sub Where We Serve missing 'Main Service Page' label"))

        # 5. Phone checks
        c_no_ph = re.sub(r'placeholder="[^"]*"', "", c)
        for ph in re.findall(r"\(\d{3}\)\s?\d{3}-\d{4}", c_no_ph):
            if ph != cfg.PHONE_DISPLAY:
                issues.append((rel, f"unexpected visible phone: {ph}"))
        for t_href in re.findall(r'href="tel:([^"]+)"', c):
            if f"tel:{t_href}" != cfg.PHONE_TEL:
                issues.append((rel, f"unexpected tel href: {t_href}"))
        for s_tel in re.findall(r'"telephone":\s*"([^"]+)"', c):
            if s_tel != cfg.PHONE_SCHEMA:
                issues.append((rel, f"unexpected schema telephone: {s_tel}"))

        # 6. Forbidden places (Charlotte / Mecklenburg / etc.)
        for place in FORBIDDEN_PLACES:
            if re.search(rf"\b{re.escape(place)}\b", c, re.I):
                issues.append((rel, f"forbidden place mentioned: {place}"))

        # 7. Price range dash / ? check
        for bad_price in re.findall(r"\$\d[\d,]*\s*[–—?]\s*\$\d[\d,]*", c):
            issues.append((rel, f"non-hyphen price range: {bad_price}"))

        # 8. No internal links inside .svc-prose paragraphs/lists
        for prose_blk in re.findall(r'<div class="svc-prose">(.*?)</div>', c, re.S):
            for a_href in re.findall(r'<a [^>]*href="([^"]+)"', prose_blk):
                if not a_href.startswith(("http://", "https://", "tel:", "mailto:")):
                    issues.append((rel, f"internal link inside .svc-prose: {a_href}"))

        # 9. Navigation & Header checks (handoff-gastonia-navigation.md §9)
        hdr_m = re.search(r'(  <aside class="site-topbar".*?</header>)', c, re.S)
        if not hdr_m:
            issues.append((rel, "missing header block"))
        else:
            hdr = hdr_m.group(1)
            if "data-href=" in hdr:
                issues.append((rel, "data-href placeholder found inside <header>"))
            for req_id in REQUIRED_NAV_IDS:
                cnt = len(re.findall(rf'\bid="{re.escape(req_id)}"', c))
                if cnt != 1:
                    issues.append((rel, f"id='{req_id}' count = {cnt}"))

            has_est = 'id="estimate"' in c
            p_slug = "" if folder == "." else folder
            norm = normalize_header(hdr, p_slug, has_est)
            if ref_norm_header is None:
                ref_norm_header = norm
            elif norm != ref_norm_header:
                issues.append((rel, "header drift detected vs reference header"))

            # Check built pillars & subs appear in mega and drawer
            mega_m = re.search(r'<div class="nav-mega" id="nav-mega".*?</div>\s*</div>\s*</div>', hdr, re.S)
            drawer_m = re.search(r'<div class="nav-drawer" id="nav-drawer".*?</header>', hdr, re.S)
            if mega_m and drawer_m:
                mega_txt, drawer_txt = mega_m.group(0), drawer_m.group(0)
                for bp in built_pillars + built_subs:
                    if f"{bp}/" not in mega_txt:
                        issues.append((rel, f"built pillar/sub {bp} missing from mega menu"))
                    if f"{bp}/" not in drawer_txt:
                        issues.append((rel, f"built pillar/sub {bp} missing from mobile drawer"))
                for k, t_list in built_town_pages.items():
                    panel_m = re.search(rf'id="nav-panel-{k}".*?</div>\s*(?=<div id="nav-panel-)', drawer_txt, re.S)
                    if panel_m:
                        for tp in t_list:
                            if f"{tp}/" not in panel_m.group(0):
                                issues.append((rel, f"built town page {tp} missing from nav-panel-{k}"))

            # Top-level aria-current check
            top_links = re.findall(r'<a class="site-nav__link"[^>]*>', hdr)
            curr_cnt = sum(1 for a in top_links if 'aria-current="page"' in a)
            if folder == "." and curr_cnt != 0:
                issues.append((rel, f"homepage top-level aria-current count = {curr_cnt} (expected 0)"))
            elif folder.endswith("-nc") and curr_cnt != 1:
                issues.append((rel, f"silo page top-level aria-current count = {curr_cnt} (expected 1)"))

    # 10. Sitemap sync checks
    sm_path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.isfile(sm_path):
        issues.append(("sitemap.xml", "missing sitemap.xml"))
        locs, sm_missing, sm_extra, sm_legal, dups = [], [], [], [], []
    else:
        sm = open(sm_path, encoding="utf-8").read()
        locs = re.findall(r"<loc>(.*?)</loc>", sm)
        folders = set()
        for p in pages:
            f = os.path.relpath(os.path.dirname(p), ROOT).replace("\\", "/")
            if f in LEGAL:
                continue
            folders.add(f"{BASE}/" if f == "." else f"{BASE}/{f}/")
        sm_missing = sorted(folders - set(locs))
        sm_extra = sorted(set(locs) - folders)
        sm_legal = [u for u in locs if any(f"/{l}/" in u for l in LEGAL)]
        dups = sorted({u for u in locs if locs.count(u) > 1})

    print(f"HTML pages (index.html): {len(pages)} (+ 404.html) | Sitemap URLs: {len(locs)} | Distinct proposed targets: {len(proposed)}")
    print(f"BROKEN LINKS/ASSETS: {len(broken)}")
    for b in broken:
        print("  ", b)
    print(f"STALE PROPOSED PLACEHOLDERS: {len(stale)}")
    for s in stale:
        print("  ", s)
    print(f"SITEMAP missing: {sm_missing} | extra: {sm_extra} | legal listed: {sm_legal} | dups: {dups}")
    print(f"ISSUES: {len(issues)}")
    for i in issues:
        print("  ", i)

    # Owner reminder (informational, does not fail QA): stand-in photos still in use
    ph_use = {}
    for p in all_files:
        for name in re.findall(r'data-placeholder-photo="([^"]+)"', open(p, encoding="utf-8").read()):
            ph_use.setdefault(name, set()).add(os.path.relpath(p, ROOT).replace("\\", "/"))
    if ph_use:
        print(f"OWNER TODO - PLACEHOLDER PHOTOS IN USE: {len(ph_use)} (send real photos to replace these)")
        for name, where in sorted(ph_use.items()):
            print(f"   images/{name}.* -> {', '.join(sorted(where))}")

    if broken or stale or sm_missing or sm_extra or sm_legal or dups or issues:
        sys.exit(1)


if __name__ == "__main__":
    run_qa()
