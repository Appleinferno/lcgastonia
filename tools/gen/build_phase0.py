"""Phase 0 builder: Homepage (/), Legal pages (/privacy-policy/, /cookies-policy/, /terms-and-conditions/), and 404.html."""
import os
from . import config as cfg
from . import lib
from . import flora_svg


def render_home_silos(prefix=""):
    """Render the 3 core service silo cards on the homepage with categorized sub-groups and link-or-placeholder logic."""
    cards = []
    for key in cfg.SILO_ORDER:
        silo = cfg.SILOS[key]
        p_slug = cfg.pillar_slug(key)
        p_href = f"{prefix}{p_slug}/"
        p_live = cfg.page_exists(p_slug)

        grouped = []
        group_map = {}
        for sub in silo["subs"]:
            g_name = sub.get("group", "Services")
            if g_name not in group_map:
                group_map[g_name] = []
                grouped.append((g_name, group_map[g_name]))
            group_map[g_name].append(sub)

        group_blocks = []
        for g_name, g_subs in grouped:
            sub_chips = []
            for sub in g_subs:
                sp_slug = cfg.sub_pillar_slug(sub["slug"])
                sp_href = f"{prefix}{sp_slug}/"
                if cfg.page_exists(sp_slug):
                    sub_chips.append(f'                  <a class="svc-chip" href="{sp_href}">{sub["name"]}</a>')
                else:
                    sub_chips.append(f'                  <div class="svc-chip svc-chip--proposed" data-href="{sp_href}">{sub["name"]}</div>')
            chips_html = "\n".join(sub_chips)
            group_blocks.append(f'''                <div class="silo-card__group">
                  <h4 class="silo-card__group-label">{g_name.replace("&", "&amp;")}</h4>
                  <div class="silo-card__subs">
{chips_html}
                  </div>
                </div>''')
        groups_html = "\n".join(group_blocks)

        if p_live:
            title_html = f'<h3 class="silo-card__title"><a href="{p_href}" style="color:inherit">{silo["name"]} in Gastonia, NC</a></h3>'
            cta_html = f'<a class="silo-card__cta" href="{p_href}">Explore {silo["name"]} in Gastonia&nbsp;&rarr;</a>'
        else:
            title_html = f'<h3 class="silo-card__title">{silo["name"]} in Gastonia, NC</h3>'
            cta_html = f'<div class="silo-card__cta silo-card__cta--proposed" data-href="{p_href}">{silo["name"]} in Gastonia</div>'

        cards.append(f'''          <article class="silo-card" style="--silo-accent:{silo['accent']}">
            <div class="silo-card__media" style="background:{silo['tone']}">
              {lib.picture(silo["home_photo"], alt=f"{silo['name']} in Gastonia, NC", lazy=True, hero=False, prefix=prefix)}
              <span class="silo-card__badge" style="background:{silo['accent']}">CORE SERVICE</span>
            </div>
            <div class="silo-card__body">
              <div class="silo-card__head">
                {title_html}
                {lib.silo_icon(key)}
              </div>
              <p class="silo-card__blurb">{silo["home_blurb"]}</p>
              <div class="silo-card__groups" role="group" aria-label="{silo['name']} services">
{groups_html}
              </div>
              {cta_html}
            </div>
          </article>''')

    return "<!-- SYNC:HOME_SILOS:START -->\n        <div class=\"home-silo-grid\">\n" + "\n".join(cards) + "\n        </div>\n<!-- SYNC:HOME_SILOS:END -->"


def render_home_areas(prefix=""):
    """Render Gastonia + Wave 1 town cards on the homepage with link-or-placeholder logic."""
    cards = []
    # Main city card (Gastonia -> Land Clearing pillar)
    g_slug = cfg.pillar_slug("land")
    g_href = f"{prefix}{g_slug}/"
    g_note = "Groves to Firestone, Garrison Boulevard to Union Road, Robinson Road, and rural tracts across the city."
    if cfg.page_exists(g_slug):
        cards.append(f'''          <a class="area-card" href="{g_href}">
            <span class="area-card__tag">PRIMARY SERVICE AREA &middot; NC</span>
            <span class="area-card__name">Gastonia</span>
            <span class="area-card__meta">{g_note}</span>
            <span class="area-card__link">Land clearing in Gastonia &rarr;</span>
          </a>''')
    else:
        cards.append(f'''          <div class="area-card area-card--proposed" data-href="{g_href}">
            <span class="area-card__tag">PRIMARY SERVICE AREA &middot; NC</span>
            <span class="area-card__name">Gastonia</span>
            <span class="area-card__meta">{g_note}</span>
          </div>''')

    for t in cfg.WAVE_1_TOWNS:
        t_target = lib.town_link_for_nav(t["slug"])
        default_slug = cfg.town_page_slug("land-clearing", t["slug"])
        if t_target:
            t_href = f"{prefix}{t_target}/"
            cards.append(f'''          <a class="area-card" href="{t_href}">
            <span class="area-card__tag">{t["card_meta"]} &middot; NC</span>
            <span class="area-card__name">{t["name"]}</span>
            <span class="area-card__meta">{t["note"]}</span>
            <span class="area-card__link">Land clearing in {t["name"]} &rarr;</span>
          </a>''')
        else:
            t_href = f"{prefix}{default_slug}/"
            cards.append(f'''          <div class="area-card area-card--proposed" data-href="{t_href}">
            <span class="area-card__tag">{t["card_meta"]} &middot; NC</span>
            <span class="area-card__name">{t["name"]}</span>
            <span class="area-card__meta">{t["note"]}</span>
          </div>''')

    return "<!-- SYNC:HOME_AREAS:START -->\n        <div class=\"svc-areas-grid\">\n" + "\n".join(cards) + "\n        </div>\n<!-- SYNC:HOME_AREAS:END -->"


HOME_FAQS = [
    (
        "How much does land clearing cost in Gaston County?",
        "Full-acreage land clearing and forestry mulching in Gaston County typically ranges from $2,000 - $8,000 per acre depending on brush density, how many trees are 8 inches or wider, slope, surface rock, and equipment access. Stump grinding and full stump removal are quoted separately. Smaller residential lots, fence lines, and trails are priced after a free on-site walk-through so you get one firm written number before we unload a machine.",
    ),
    (
        "What is the difference between land clearing, forestry mulching, and brush clearing?",
        "Land clearing prepares a site for construction, a driveway, or a new use by removing trees, brush, and — when needed — stumps and root balls down to bare dirt so your grading contractor can take over. Forestry mulching uses one tracked machine to grind saplings and underbrush into a protective mulch layer right where they stand, with no burning or hauling. Brush clearing knocks down thick briars, overgrown lots, fence lines, ditch banks, and storm debris.",
    ),
    (
        "Are you licensed and insured to work in Gastonia, NC?",
        "Yes. We carry full commercial liability insurance for land clearing, forestry mulching, and heavy tree work across Gaston County, and we are glad to provide a certificate of insurance before any equipment rolls onto your property.",
    ),
    (
        "How do you handle larger trees that are 8 inches or wider?",
        "Trees 8 inches in diameter and wider require a different approach than standard underbrush mulching. When a job calls for heavy tree removal, we bring an excavator to take down the timber, pull root balls where needed, and haul the logs and debris off the property.",
    ),
    (
        "Can you clear underbrush and scrub trees while saving mature hardwoods?",
        "Yes. Selective clearing is one of the main reasons Gaston County homeowners and acreage buyers call us. We walk the lot with you before work starts, flag the oaks, hickories, and shade trees you want to keep, and stay off their critical root zones while clearing everything else.",
    ),
    (
        "Do I need a pre-cleared path or wide gate for your equipment to get in?",
        "No pre-cleared path is required. As long as there is a legal access point onto the parcel, our tracked machines cut their own path into thick woods or overgrown lots.",
    ),
    (
        "Can you work right after a heavy Piedmont rain?",
        "Red clay and heavy tracked equipment do not mix when the ground is saturated. After a hard soaking rain in Gaston County, we wait a day or two for the clay to firm up so we do not rut your yard, compact tree roots, or track mud onto the road.",
    ),
    (
        "Do you offer finish grading, house pads, or chemical spraying?",
        "No. We focus strictly on 100% mechanical cutting, mulching, tree removal, and stump work. We do not apply herbicides or chemicals, and we do not perform finish grading or foundation excavation — we clear the land cleanly and hand the site off ready for your grading contractor or builder.",
    ),
    (
        "Do I need a permit to clear land in Gastonia or Gaston County?",
        "In North Carolina, land-disturbing work over one acre generally requires an approved erosion and sedimentation control plan, and shoreline buffers apply along the Catawba River, Lake Wylie, Mountain Island Lake, and the South Fork. Open-burning rules also differ inside Gastonia city limits versus unincorporated Gaston County, which is why many owners prefer forestry mulching. Always confirm specific permit rules with the City of Gastonia or Gaston County before work begins.",
    ),
]


def build_homepage():
    title = "Land Clearing Gastonia | Forestry Mulching & Lot Clearing in Gastonia, NC"
    meta_desc = (
        "Owner-operated land clearing, forestry mulching & brush clearing in Gastonia and Gaston County, NC. "
        "We walk your lot first and give a firm price. Free estimates: (704) 397-3652."
    )
    ld_graph = [
        lib.ld_business(all_cities=True),
        lib.ld_faq(HOME_FAQS),
    ]
    head_html = lib.render_head(title=title, meta_desc=meta_desc, page_slug="", og_image="crowders-mountain", ld_graph=ld_graph)
    header_html = lib.render_header("", has_estimate_id=False)
    footer_html = lib.render_footer("", has_estimate_id=False)

    silos_html = render_home_silos(prefix="")
    areas_html = render_home_areas(prefix="")
    price_html = lib.render_price_card(prefix="")
    form_html = lib.render_form_card(
        form_id="estimate-form",
        title="Request Your Free On-Site Estimate",
        sub="Takes about a minute. You'll hear back from the operator who will actually walk and clear your Gaston County property.",
        selected_option="Land Clearing",
        city="Gastonia",
        notes_label="Anything we should know? (optional)",
        notes_ph="Mostly pine and sweetgum, want to keep the big oaks by the road, need driveway access opened...",
    )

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
        for i, (q, a) in enumerate(HOME_FAQS)
    )

    html = f'''{head_html}{header_html}

  <main>
    <!-- HERO -->
    <section class="svc-hero svc-hero--home" aria-labelledby="home-title">
      <div class="svc-hero__bg">
        {lib.picture("crowders-mountain", alt="", lazy=False, hero=True, prefix="")}
      </div>
      <div class="svc-hero__overlay" aria-hidden="true"></div>
      <div class="container svc-hero__inner svc-hero__inner--home">
        <div class="svc-hero__copy">
          <div class="eyebrow-group">
            <span class="eyebrow eyebrow--gold">LOT CLEARING &middot; FORESTRY MULCHING &middot; BRUSH CLEARING</span>
            <span class="eyebrow-rule" aria-hidden="true"></span>
          </div>
          <h1 class="svc-hero__title svc-hero__title--home" id="home-title">Land Clearing Gastonia</h1>
          <p class="svc-hero__tagline">by folks from here.</p>
          <div class="svc-hero__lead">
            <p>Overgrown lots, thick pine stands, briar-choked fence lines, and wooded home sites. Land Clearing Gastonia clears properties across Gastonia, NC and Gaston County for homeowners, builders, and acreage owners &mdash; and we walk the lot with you first so we agree on what stays and what goes.</p>
          </div>
          <div class="svc-hero__actions">
            <a class="btn btn--primary btn--lg" href="#estimate-form">Request Free Estimate</a>
            <a class="btn btn--ghost-light btn--lg" href="{cfg.PHONE_TEL}">Call {cfg.PHONE_DISPLAY}</a>
          </div>
          <ul class="svc-hero__checks">
            <li class="svc-hero__check"><span class="check-badge" aria-hidden="true">&#10003;</span><span>Fully insured</span></li>
            <li class="svc-hero__check"><span class="check-badge" aria-hidden="true">&#10003;</span><span>Free on-site estimates</span></li>
            <li class="svc-hero__check"><span class="check-badge" aria-hidden="true">&#10003;</span><span>Gaston County locals</span></li>
            <li class="svc-hero__check"><span class="check-badge" aria-hidden="true">&#10003;</span><span>Direct line to the operator</span></li>
          </ul>
        </div>

        <figure class="hero-rig">
          <div class="hero-rig__main">
            {lib.picture("ctl-mulcher-mountain-clearing", alt="Tracked forestry mulcher parked on a freshly mulched hillside clearing", lazy=False, prefix="", priority=True)}
          </div>
          <figcaption class="hero-rig__caption">
            <span class="hero-rig__label">The machine that shows up</span>
            <span>One tracked mulcher that cuts its own way in &mdash; no burn piles, no haul-off trucks for brush.</span>
          </figcaption>
        </figure>
      </div>
    </section>

    <!-- 3 CORE SILOS -->
    <section class="section section--cream" id="services" aria-labelledby="services-title">
      <div class="container">
        <div class="section-head section-head--center">
          <span class="eyebrow eyebrow--clay eyebrow--underlined">WHAT WE DO IN GASTON COUNTY</span>
          <h2 class="section-title" id="services-title">What we clear, from Belmont to Bessemer City</h2>
          <p class="section-lead">Land clearing, forestry mulching, and brush clearing &mdash; and every job starts with a boundary walk. Whether it&rsquo;s a half-acre infill lot in Gastonia or twenty wooded acres out past Dallas, you&rsquo;ll know exactly what&rsquo;s coming down before a machine unloads.</p>
        </div>
{silos_html}
      </div>
    </section>

    <!-- PRICE BLOCK + ESTIMATE FORM -->
    <section class="section section--light" aria-labelledby="quote-title">
      <div class="container">
        <div class="svc-split">
          <div style="display:flex;flex-direction:column;gap:24px">
            <div class="eyebrow-group">
              <span class="eyebrow eyebrow--clay">FREE ON-SITE ESTIMATE</span>
              <h2 class="section-title" id="quote-title">Tell us about the lot. Josh will come walk it.</h2>
            </div>
            <p class="section-lead">Whether you need a residential lot cleared down to dirt for your grading contractor, underbrush mulched through the woods, or an overgrown fence line opened up, we price every job after seeing the ground in person.</p>
{price_html}
          </div>
          <div>
{form_html}
          </div>
        </div>
      </div>
    </section>

    <!-- PHOTO BAND -->
    <section class="photo-band">
      <div class="photo-band__bg">
        {lib.picture("finished-site-prep", alt="", lazy=True, hero=False, prefix="")}
      </div>
      <div class="container photo-band__inner">
        <p class="photo-band__quote">We walk it first. Then we clear it.</p>
        <p class="photo-band__sub">Keeper oaks flagged, property pins found, and the plan agreed on before the tracks ever touch your ground.</p>
      </div>
    </section>

    <!-- PROCESS -->
    <section class="section section--dark" aria-labelledby="process-title">
      <div class="container">
        <div class="section-head section-head--split">
          <div>
            <span class="eyebrow eyebrow--gold">HOW A JOB GOES</span>
            <h2 class="section-title section-title--light" id="process-title">Four steps. No surprises.</h2>
          </div>
          <p class="section-lead section-lead--light">Plain talk, a straight written number, and a lot that looks the way we said it would.</p>
        </div>
        <ol class="svc-steps">
          <li class="svc-step">
            <span class="svc-step__num">01</span>
            <h3 class="svc-step__title">Call or send the form</h3>
            <p class="svc-step__desc">Tell us where the property is in Gaston County and what you want done. We call you back directly &mdash; not a call center or dispatcher.</p>
          </li>
          <li class="svc-step">
            <span class="svc-step__num">02</span>
            <h3 class="svc-step__title">Josh walks the lot with you</h3>
            <p class="svc-step__desc">We check boundary pins, flag the hardwood trees you want to keep, look at slopes and creeks, and plan where the equipment comes in.</p>
          </li>
          <li class="svc-step">
            <span class="svc-step__num">03</span>
            <h3 class="svc-step__title">You get a straight number</h3>
            <p class="svc-step__desc">One written price for the scope we agreed on. If anything changes once we&rsquo;re on site, we talk with you before doing it.</p>
          </li>
          <li class="svc-step">
            <span class="svc-step__num">04</span>
            <h3 class="svc-step__title">We clear it &amp; walk it again</h3>
            <p class="svc-step__desc">When the clearing or mulching is finished, we walk the ground together one more time so it&rsquo;s ready for your builder, grader, or fence crew.</p>
          </li>
        </ol>
      </div>
    </section>

    <!-- FIELD GUIDE / LOCAL VEGETATION -->
    <section class="section section--cream" aria-labelledby="flora-title">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow eyebrow--clay">GASTON COUNTY FIELD GUIDE</span>
          <h2 class="section-title" id="flora-title">What&rsquo;s growing on your Gaston County lot</h2>
          <p class="section-lead">Piedmont red clay and foothill ridges grow four kinds of cover faster than anything else. All of our clearing is 100% mechanical cutting, mulching, and tree removal &mdash; never chemicals or herbicides.</p>
        </div>
        <div class="flora-grid">
          <article class="flora-card">
            <div class="flora-card__top" style="background:#1F3A2B">
              {flora_svg.pine()}
              <span class="flora-card__latin">Pinus taeda</span>
              <span class="flora-card__name">Loblolly Pine</span>
            </div>
            <div class="flora-card__body">
              <p class="flora-card__desc">First volunteer tree on old Gaston County pasture and timber tracts. Young thickets choke out views; trunks 8&Prime; and wider require excavator removal and haul-off for building sites.</p>
              <span class="flora-card__fix">Best fix: Lot clearing or woodland thinning</span>
            </div>
          </article>
          <article class="flora-card">
            <div class="flora-card__top" style="background:#8E3B26">
              {flora_svg.sweetgum()}
              <span class="flora-card__latin">Liquidambar styraciflua</span>
              <span class="flora-card__name">Sweetgum</span>
            </div>
            <div class="flora-card__body">
              <p class="flora-card__desc">Fast-growing saplings with spiky gumballs and shallow roots that take over untended fields, pond banks, and wooded edges across Gastonia and Dallas in just a few summers.</p>
              <span class="flora-card__fix">Best fix: Forestry mulching or selective clearing</span>
            </div>
          </article>
          <article class="flora-card">
            <div class="flora-card__top" style="background:#3D3A33">
              {flora_svg.cedar()}
              <span class="flora-card__latin">Juniperus virginiana</span>
              <span class="flora-card__name">Eastern Red Cedar</span>
            </div>
            <div class="flora-card__body">
              <p class="flora-card__desc">Dense, low-branching evergreens common along rocky ridges toward Bessemer City and old fence rows. They block sightlines and crowd out desirable oak and hickory canopy.</p>
              <span class="flora-card__fix">Best fix: Selective clearing &amp; mulching</span>
            </div>
          </article>
          <article class="flora-card">
            <div class="flora-card__top" style="background:#5E7A3A">
              {flora_svg.briar()}
              <span class="flora-card__latin">Rubus &amp; Smilax</span>
              <span class="flora-card__name">Blackberry &amp; Greenbrier</span>
            </div>
            <div class="flora-card__body">
              <p class="flora-card__desc">Thorny briar walls that lock up property lines, survey stakes, and creek banks along the South Fork and Catawba corridors so you cannot walk your own land.</p>
              <span class="flora-card__fix">Best fix: Mechanical brush &amp; thicket clearing</span>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- SERVICE AREAS -->
    <section class="section section--sand" id="areas" aria-labelledby="areas-title">
      <div class="container">
        <div class="section-head section-head--split">
          <div>
            <span class="eyebrow eyebrow--clay">SERVICE AREAS</span>
            <h2 class="section-title" id="areas-title">Gastonia &amp; neighboring Gaston County towns</h2>
          </div>
          <p class="section-lead">From the Catawba and South Fork river towns on the east side to the rocky ridges out west. If you can see Crowders Mountain from your road, we&rsquo;re nearby.</p>
        </div>
{areas_html}
      </div>
    </section>

    <!-- FAQ -->
    <section class="section section--light" id="faq" aria-labelledby="faq-title">
      <div class="container container--narrow">
        <div class="section-head">
          <span class="eyebrow eyebrow--clay">STRAIGHT ANSWERS</span>
          <h2 class="section-title" id="faq-title">Questions folks ask us in Gastonia</h2>
        </div>
        <div class="svc-faq">
{faq_items}
        </div>
      </div>
    </section>

    <!-- COVERAGE MAP (CROWDERS MOUNTAIN & KINGS PINNACLE SILHOUETTE) -->
    <section class="section section--dark coverage-map" id="coverage-map" aria-labelledby="coverage-map-title">
      <div class="container">
        <div class="section-head section-head--center">
          <span class="eyebrow eyebrow--gold eyebrow--underlined">GASTON COUNTY COVERAGE MAP</span>
          <h2 class="section-title section-title--light" id="coverage-map-title">Proudly serving Gastonia &amp; Gaston County</h2>
          <p class="section-lead section-lead--light">Shaped after the twin ridgeline of Kings Pinnacle and Crowders Mountain on our western skyline &mdash; our tracked equipment clears lots and acreage from Belmont and Mount Holly across Gastonia to Bessemer City and Dallas.</p>
        </div>
        <div class="map-ridge">
          <div class="map-ridge__legend" aria-hidden="true">
            <span class="map-ridge__peak-tag">KINGS PINNACLE &middot; 1,705&prime;</span>
            <span class="map-ridge__peak-tag map-ridge__peak-tag--main">CROWDERS MTN &middot; 1,625&prime;</span>
          </div>
          <div class="map-ridge__frame">
            <div class="map-ridge__viewport">
              <iframe title="Service Area Map of Gastonia and Gaston County, North Carolina" src="https://maps.google.com/maps?q=Gastonia,+North+Carolina&amp;z=11&amp;output=embed" width="600" height="420" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
            </div>
          </div>
        </div>
        <div class="coverage-map__actions">
          <a class="btn btn--primary btn--lg" href="#estimate-form">Request Free On-Site Estimate</a>
          <a class="btn btn--ghost-light btn--lg" href="{cfg.PHONE_TEL}">Call {cfg.PHONE_DISPLAY}</a>
        </div>
      </div>
    </section>
  </main>

{footer_html}
  <script src="site.js"></script>
</body>
</html>
'''
    lib.write_page("", html)


def build_legal_pages():
    pages = [
        (
            "privacy-policy",
            f"Privacy Policy | {cfg.BRAND}",
            f"Privacy Policy for {cfg.BRAND} ({cfg.DOMAIN}). Learn how we handle estimate requests in Gastonia, NC. {cfg.META_DESC_SUFFIX}",
            "Privacy Policy",
            f"""<p><strong>Effective Date:</strong> January 1, 2026</p>
            <p>{cfg.BRAND} (&ldquo;we,&rdquo; &ldquo;our,&rdquo; or &ldquo;us&rdquo;) respects your privacy. This Privacy Policy explains what information we collect when you use <strong>{cfg.DOMAIN}</strong> or contact us for land clearing, forestry mulching, or brush clearing services in {cfg.MAIN_CITY['name']} and {cfg.COUNTY}, North Carolina.</p>
            <h3>1. Information You Provide</h3>
            <p>When you submit our on-site estimate request form or call us at <a href="{cfg.PHONE_TEL}">{cfg.PHONE_DISPLAY}</a>, we collect the details you choose to share: your name, phone number, email address (if provided), the town or street location of the property in {cfg.COUNTY}, approximate acreage, and notes about the clearing work needed.</p>
            <h3>2. How We Use Your Information</h3>
            <p>We use your contact and property details solely to return your call, schedule an on-site property walk-through, prepare a written estimate, and perform the work you request. We never sell, rent, or trade your personal information or phone number to lead brokers or third-party marketers.</p>
            <h3>3. Service Providers &amp; Analytics</h3>
            <p>Our website may use basic form-routing and traffic analytics tools to deliver your estimate request and understand which Gaston County service pages visitors find helpful. These providers process data only on our behalf.</p>
            <h3>4. Your Choices &amp; Contact</h3>
            <p>You may ask us to update or delete your contact details at any time by calling <a href="{cfg.PHONE_TEL}">{cfg.PHONE_DISPLAY}</a> or emailing <a href="mailto:{cfg.LEAD_EMAIL}">{cfg.LEAD_EMAIL}</a>.</p>""",
        ),
        (
            "cookies-policy",
            f"Cookies Policy | {cfg.BRAND}",
            f"Cookies Policy for {cfg.BRAND} ({cfg.DOMAIN}) serving Gastonia and Gaston County, NC. {cfg.META_DESC_SUFFIX}",
            "Cookies Policy",
            f"""<p><strong>Effective Date:</strong> January 1, 2026</p>
            <p>This Cookies Policy explains how <strong>{cfg.DOMAIN}</strong> uses cookies and similar browser storage technologies when you browse our site.</p>
            <h3>1. What Are Cookies?</h3>
            <p>Cookies are small text files stored by your web browser that help a website remember basic preferences and measure anonymous site performance.</p>
            <h3>2. Cookies We Use</h3>
            <ul>
              <li><strong>Essential Operation:</strong> Basic technical cookies required for security, spam protection on estimate forms, and page delivery via Cloudflare Pages.</li>
              <li><strong>Performance &amp; Analytics:</strong> Optional first-party analytics cookies that help us see aggregate traffic patterns (such as which Gastonia or Gaston County service pages are visited) without identifying you personally.</li>
            </ul>
            <h3>3. Managing Cookies</h3>
            <p>You can block or delete cookies at any time through your browser settings. Blocking cookies will not prevent you from viewing our service guides or calling us directly at <a href="{cfg.PHONE_TEL}">{cfg.PHONE_DISPLAY}</a>.</p>""",
        ),
        (
            "terms-and-conditions",
            f"Terms & Conditions | {cfg.BRAND}",
            f"Website Terms and Conditions for {cfg.BRAND} ({cfg.DOMAIN}) in Gastonia and Gaston County, NC. {cfg.META_DESC_SUFFIX}",
            "Terms &amp; Conditions",
            f"""<p><strong>Effective Date:</strong> January 1, 2026</p>
            <p>By accessing <strong>{cfg.DOMAIN}</strong>, you agree to these website Terms &amp; Conditions.</p>
            <h3>1. Informational Content &amp; Planning Ranges</h3>
            <p>All content, local field guides, and per-acre price ranges ($2,000 - $8,000 per acre) on this website are provided for general planning purposes only. Every property in {cfg.COUNTY} has unique vegetation density, tree diameters, slope, rock, and access conditions. A binding price is provided only in a written scope after an on-site property walk-through.</p>
            <h3>2. Scope of Services &amp; Exclusions</h3>
            <p>{cfg.BRAND} performs mechanical land clearing, forestry mulching, brush clearing, heavy tree removal, and stump grinding/removal. We do not perform finish grading, house pad compaction, foundation excavation, invasive species or vine eradication programs, or herbicide/chemical applications.</p>
            <h3>3. Permits &amp; Property Lines</h3>
            <p>Property owners are responsible for identifying accurate boundary lines and confirming any applicable City of Gastonia, Gaston County, NCDEQ erosion control, or Catawba River / Duke Energy Lake Services buffer requirements prior to clearing.</p>
            <h3>4. Contact</h3>
            <p>Questions regarding these terms may be directed to <a href="{cfg.PHONE_TEL}">{cfg.PHONE_DISPLAY}</a> or <a href="mailto:{cfg.LEAD_EMAIL}">{cfg.LEAD_EMAIL}</a>.</p>""",
        ),
    ]

    for slug, title, meta_desc, h1, body_html in pages:
        ld_graph = [lib.ld_business(all_cities=False)]
        head_html = lib.render_head(title=title, meta_desc=meta_desc, page_slug=slug, ld_graph=ld_graph, noindex=True)
        header_html = lib.render_header(slug, has_estimate_id=False)
        footer_html = lib.render_footer(slug, has_estimate_id=False)
        html = f'''{head_html}{header_html}
  <main>
    <section class="page-header" aria-labelledby="page-title">
      <div class="container container--narrow page-header__inner">
        <span class="eyebrow eyebrow--gold">LEGAL INFORMATION</span>
        <h1 class="page-header__title" id="page-title">{h1}</h1>
      </div>
    </section>
    <section class="section section--cream">
      <div class="container container--narrow">
        <div class="svc-prose">
          {body_html}
        </div>
      </div>
    </section>
  </main>
{footer_html}
  <script src="../site.js"></script>
</body>
</html>
'''
        lib.write_page(slug, html)


def render_404_links():
    """Wayfinding blocks for 404.html: the 3 core-service groups (+ sub-service chips) and a
    'Where we serve' town chip group. Links are allowed here per AGENTS rule 6 (Other Services
    groups/chips). All paths are root-relative because 404.html is served at any URL.
    Re-rendered by sync.py between the SYNC:404_LINKS markers."""
    services_html = lib.render_other_services_groups("404.html", city=cfg.MAIN_CITY["name"],
                                                     city_slug=cfg.MAIN_CITY["slug"], prefix="/")
    services_html = (services_html.replace("<!-- SYNC:OTHER_SERVICES:START -->\n", "")
                     .replace("\n<!-- SYNC:OTHER_SERVICES:END -->", ""))

    chips = []
    land_p = cfg.pillar_slug("land")
    g_label = f'{cfg.MAIN_CITY["name"]}, {cfg.MAIN_CITY["state"]}'
    if cfg.page_exists(land_p):
        chips.append(f'            <a class="svc-chip" href="/{land_p}/">{g_label}</a>')
    else:
        chips.append(f'            <div class="svc-chip svc-chip--proposed" data-href="/{land_p}/">{g_label}</div>')
    for t in cfg.WAVE_1_TOWNS:
        label = f'{t["name"]}, {cfg.MAIN_CITY["state"]}'
        target = lib.town_link_for_nav(t["slug"])
        if target:
            chips.append(f'            <a class="svc-chip" href="/{target}/">{label}</a>')
        else:
            default_slug = cfg.town_page_slug("land-clearing", t["slug"])
            chips.append(f'            <div class="svc-chip svc-chip--proposed" data-href="/{default_slug}/">{label}</div>')
    chips_html = "\n".join(chips)

    return f'''<!-- SYNC:404_LINKS:START -->
{services_html}
        <div class="svc-group" style="margin-top:22px">
          <div class="svc-group__head">
            <div class="svc-group__head-text">
              <span class="svc-group__tag">WHERE WE SERVE</span>
              <span class="svc-group__title">{cfg.MAIN_CITY["name"]} &amp; {cfg.COUNTY} towns</span>
              <span class="svc-group__desc">From the Crowders Mountain foothills to the South Fork and Catawba River towns.</span>
            </div>
          </div>
          <div class="svc-chips">
{chips_html}
          </div>
        </div>
<!-- SYNC:404_LINKS:END -->'''


def build_404():
    title = f"Page Not Found | {cfg.BRAND}"
    meta_desc = f"The page you requested could not be found on {cfg.DOMAIN}. {cfg.META_DESC_SUFFIX}"
    head_html = lib.render_head(title=title, meta_desc=meta_desc, page_slug="404.html", noindex=True)
    header_html = lib.render_header("404.html", has_estimate_id=False)
    footer_html = lib.render_footer("404.html", has_estimate_id=False)
    html = f'''{head_html}{header_html}
  <main>
    <section class="page-header" aria-labelledby="page-title">
      <div class="container container--narrow page-header__inner">
        <span class="eyebrow eyebrow--gold">404 &middot; OFF THE TRAIL</span>
        <h1 class="page-header__title" id="page-title">We couldn&rsquo;t find that page</h1>
        <p class="page-header__lead">That link may have moved, or the page hasn&rsquo;t been cleared yet. Pick a service or town below, head back to the homepage, or give us a ring directly.</p>
        <div class="svc-hero__actions" style="margin-top:24px">
          <a class="btn btn--primary" href="/">Back to Homepage</a>
          <a class="btn btn--ghost-light" href="{cfg.PHONE_TEL}">Call {cfg.PHONE_DISPLAY}</a>
        </div>
      </div>
    </section>
    <section class="section section--light" aria-labelledby="lost-title">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow eyebrow--clay">FIND YOUR WAY BACK</span>
          <h2 class="section-title" id="lost-title">What can we clear for you?</h2>
          <p class="section-lead">Every service we run across Gastonia and Gaston County, NC, grouped the same way the operator quotes them: land clearing, forestry mulching, and brush clearing.</p>
        </div>
{render_404_links()}
      </div>
    </section>
  </main>
{footer_html}
  <script src="/site.js"></script>
</body>
</html>
'''
    lib.write_page("404.html", html)


def run():
    build_homepage()
    build_legal_pages()
    build_404()
    lib.sync_sitemap()
    print("Built Phase 0: Homepage (/), 3 Legal pages, 404.html, robots.txt, and sitemap.xml.")


if __name__ == "__main__":
    run()
