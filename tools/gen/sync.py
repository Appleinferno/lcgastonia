"""Sitewide synchronization script (handoff-landclearinggastonia.md §12 & handoff-gastonia-navigation.md §8).
Re-renders headers, footers, Other Services groups, Where We Serve cards, Price Cards, Homepage blocks, and sitemap.xml."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from tools.gen import config as cfg
from tools.gen import lib
from tools.gen import build_phase0


def detect_city(slug):
    """Detect city name and city_slug from a service page folder slug."""
    for t in cfg.WAVE_1_TOWNS + cfg.WAVE_2_TOWNS:
        if slug.endswith("-" + t["slug"]):
            return t["name"], t["slug"]
    return cfg.MAIN_CITY["name"], cfg.MAIN_CITY["slug"]


def upgrade_where_we_serve_block(block_html, prefix="../"):
    """Convert any <div class="area-card area-card--proposed" data-href="../{slug}/"> whose target now exists into an <a>."""
    def repl(m):
        full, href, inner = m.group(0), m.group(1), m.group(2)
        target_slug = href.replace(prefix, "").strip("/")
        if cfg.page_exists(target_slug):
            return (f'          <a class="area-card" href="{href}">{inner}'
                    f'            <span class="area-card__link">View local guide &rarr;</span>\n'
                    f'          </a>')
        return full

    pattern = re.compile(
        r'[ \t]*<div class="area-card area-card--proposed" data-href="([^"]+)">(.*?)</div>',
        re.S,
    )
    return pattern.sub(repl, block_html)


def sync_all():
    pages = []
    for dirpath, _, filenames in os.walk(cfg.SITE_ROOT):
        for fn in filenames:
            if fn == "index.html" or (fn == "404.html" and dirpath == cfg.SITE_ROOT):
                pages.append(os.path.join(dirpath, fn))
    pages.sort()

    header_re = re.compile(r'  <aside class="site-topbar".*?</header>', re.S)
    footer_re = re.compile(r'  <footer class="site-footer".*?</aside>', re.S)
    home_silos_re = re.compile(r'<!-- SYNC:HOME_SILOS:START -->.*?<!-- SYNC:HOME_SILOS:END -->', re.S)
    home_areas_re = re.compile(r'<!-- SYNC:HOME_AREAS:START -->.*?<!-- SYNC:HOME_AREAS:END -->', re.S)
    other_svc_re = re.compile(r'<!-- SYNC:OTHER_SERVICES:START -->.*?<!-- SYNC:OTHER_SERVICES:END -->', re.S)
    price_card_re = re.compile(r'<!-- SYNC:PRICE_CARD:START -->.*?<!-- SYNC:PRICE_CARD:END -->', re.S)
    wws_re = re.compile(r'<!-- SYNC:WHERE_WE_SERVE:START -->.*?<!-- SYNC:WHERE_WE_SERVE:END -->', re.S)
    links_404_re = re.compile(r'<!-- SYNC:404_LINKS:START -->.*?<!-- SYNC:404_LINKS:END -->', re.S)
    form_action_re = re.compile(r'<form action="[^"]*" method="POST" data-estimate-form>')

    for p in pages:
        content = open(p, encoding="utf-8").read()
        rel_dir = os.path.relpath(os.path.dirname(p), cfg.SITE_ROOT).replace("\\", "/")
        if os.path.basename(p) == "404.html":
            page_slug = "404.html"
        elif rel_dir == ".":
            page_slug = ""
        else:
            page_slug = rel_dir.strip("/")

        has_est = 'id="estimate"' in content
        prefix, _, _ = lib.page_vars(page_slug, has_estimate_id=has_est)

        # 1. Sync header
        new_header = lib.render_header(page_slug, has_estimate_id=has_est)
        content = header_re.sub(lambda _: new_header, content, count=1)

        # 2. Sync footer
        new_footer = lib.render_footer(page_slug, has_estimate_id=has_est)
        content = footer_re.sub(lambda _: new_footer, content, count=1)

        # 2b. Sync estimate form action endpoint
        content = form_action_re.sub(
            f'<form action="{cfg.FORM_ENDPOINT}" method="POST" data-estimate-form>',
            content,
        )

        # 3. Sync homepage blocks
        if page_slug == "":
            content = home_silos_re.sub(lambda _: build_phase0.render_home_silos(prefix=""), content, count=1)
            content = home_areas_re.sub(lambda _: build_phase0.render_home_areas(prefix=""), content, count=1)
            content = price_card_re.sub(lambda _: lib.render_price_card(prefix=""), content, count=1)

        # 3b. Sync 404 wayfinding (service groups + town chips)
        if page_slug == "404.html":
            content = links_404_re.sub(lambda _: build_phase0.render_404_links(), content, count=1)

        # 4. Sync service page blocks
        if page_slug.endswith("-nc"):
            city, city_slug = detect_city(page_slug)
            content = other_svc_re.sub(
                lambda _: lib.render_other_services_groups(page_slug, city=city, city_slug=city_slug, prefix=prefix),
                content,
                count=1,
            )
            content = price_card_re.sub(lambda _: lib.render_price_card(prefix=prefix), content, count=1)
            content = wws_re.sub(lambda m: upgrade_where_we_serve_block(m.group(0), prefix=prefix), content, count=1)

        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)

    sm_count = lib.sync_sitemap()
    print(f"Synced {len(pages)} pages and {sm_count} sitemap URLs.")


if __name__ == "__main__":
    sync_all()
