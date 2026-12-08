"""Phase 1 builder: /land-clearing-gastonia-nc/ (Core Pillar #1)."""
from . import config as cfg
from . import lib

LAND_PILLAR_DATA = {
    "slug": "land-clearing-gastonia-nc",
    "service_name": "Land Clearing",
    "city": "Gastonia",
    "city_slug": "gastonia-nc",
    "silo_key": "land",
    "form_option": "Land Clearing",
    "title": "Land Clearing in Gastonia, NC | Lot, Acreage & Site Clearing",
    "meta_desc": (
        "Owner-operated land clearing in Gastonia, NC for home sites, acreage, driveways & builders. "
        "Boundary walk first, firm written price. Free estimates: (704) 397-3652."
    ),
    "og_image": "ctl-mulcher-mountain-clearing-haul-off",
    "hero_image": "ctl-mulcher-mountain-clearing-haul-off",
    "breadcrumbs": [
        ("Home", ""),
        ("Land Clearing in Gastonia, NC", "land-clearing-gastonia-nc"),
    ],
    "eyebrow": "OWNER-OPERATED GASTON COUNTY CREW",
    "h1": "Land Clearing in Gastonia, NC",
    "hero_lead": [
        "Whether you are preparing a wooded home site off Robinson Road, opening up family acreage south of Chapel Grove toward Crowders Creek, or clearing a tight infill lot in one of Gastonia’s older neighborhoods, we clear land the right way: we walk the property lines with you first, flag every tree you want to save, and leave the ground ready for your builder or grading contractor.",
        "We handle residential building lots, multi-acre rural tracts, driveway corridors, outbuilding footprints, and commercial parcels across every corner of Gastonia — from the US-321 corridor and Highland to Union Road, New Hope, and the ridges along the South Fork Catawba River.",
    ],
    "hero_checks": [
        "Direct line to the operator",
        "Trees 8\"+ removed with excavator & haul-off",
        "Keeper hardwoods flagged & root-zone protected",
        "100% mechanical clearing — ready for your grader",
    ],
    "form_title": "Get a Free Land Clearing Estimate",
    "form_sub": "Tell us where your lot is in Gastonia. The operator who walks and clears the property will call you back directly.",
    "notes_label": "What do you need cleared?",
    "notes_ph": "Home site, driveway cut, pine and sweetgum removal, oak trees to keep, approximate timeline...",
    "trust_fourth": ("Built for Piedmont Red Clay", "Tracked machines & wet-weather discipline"),
    "process_eyebrow": "HOW OUR GASTONIA CREW WORKS",
    "process_h2": "What Our Land Clearing Process Is",
    "process_intro": (
        "Every Gastonia land clearing job follows four clear steps so you know exactly what is coming down, "
        "what is staying, and what the job costs before we unload a machine."
    ),
    "steps": [
        (
            "On-Site Boundary & Tree Walk",
            "We meet you on the lot in Gastonia to walk the survey pins, flag the mature oaks, hickories, or poplars you want to preserve, inspect slopes and creek buffers, and check where trucks and tracked machines will enter.",
        ),
        (
            "Straight Written Scope & Price",
            "You receive one firm written price detailing the exact clearing limits, how brush and timber 8 inches or wider will be handled, whether stumps are coming out for construction, and when we can start.",
        ),
        (
            "Mechanical Clearing & Timber Removal",
            "We cut our own access path in, mulch underbrush and smaller saplings, and bring an excavator when heavy trees 8 inches and wider or root balls need to be taken down and hauled off the site.",
        ),
        (
            "Final Walk-Through & Hand-Off",
            "Before we load the machines back on the trailer, we walk the cleared footprint with you to confirm every boundary and keeper tree looks right and the site is ready to hand off to your grading contractor or builder.",
        ),
    ],
    "process_after": (
        "Most residential lot clearing jobs in Gastonia take one to three working days once equipment is on the ground. "
        "If a hard Piedmont rain soaks the red clay right before your scheduled start, we call you directly and wait a day or two for the soil to firm up so we do not rut your driveway or compact the root zones of the trees you are keeping."
    ),
    "areas_eyebrow": "GASTON COUNTY COVERAGE",
    "areas_h2": "Where We Serve",
    "areas_intro": (
        "Alongside our daily work inside Gastonia city limits, we clear residential lots and acreage in the neighboring Gaston County towns that surround us."
    ),
    "where_we_serve_cards": [
        {
            "slug": f"land-clearing-{t['slug']}",
            "tag": f"{t['card_meta']} · NC",
            "name": f"Land Clearing in {t['name']}, NC",
            "meta": t["note"],
        }
        for t in cfg.WAVE_1_TOWNS
    ],
    "depth_eyebrow": "GASTONIA LAND CLEARING FIELD GUIDE",
    "depth_h2": "Complete Land Clearing Built for Gastonia Terrain & Soils",
    "depth_prose_html": """            <h3>Residential Lot Clearing Across Gastonia</h3>
            <p>A large share of our work in Gastonia starts with a homeowner or custom builder looking at a wooded parcel where you can barely see twenty feet past the road ditch. On half-acre to two-acre residential lots around Gardner Park, Robinwood, Armstrong Park, and off New Hope Road, the challenge is clearing the house footprint, septic area, and yard cleanly while working around neighboring fences, overhead service drops, and mature shade trees. In older mill-village neighborhoods near Loray, Firestone, and West Gastonia, access is often narrow and lots sit close together. You do not need a pre-cleared lane for us to get started &mdash; our tracked machines work their own path in from the street or driveway apron without tearing up the surrounding ground.</p>
            <p>When a parcel is being cleared for a new home foundation, simple brush cutting is not enough. Any stump or decaying root ball left beneath a future footing, slab, or concrete driveway will eventually rot and settle. For building envelopes, we take out the standing timber, extract the stumps and root systems across the structural zone, and leave bare dirt ready for your grading contractor to cut the house pad.</p>

            <h3>Acreage &amp; Rural Tract Clearing in Gaston County</h3>
            <p>Once you move south toward Chapel Grove and Crowders Creek, west toward Kings Mountain and Bessemer City along US-29/74, or north up US-321 toward Pasour Mountain, parcels open up into five-acre, ten-acre, and forty-acre tracts. Many of these properties are former farm fields or timber tracts that were cut decades ago and left to grow back in dense loblolly pine, sweetgum, eastern red cedar, and thorny greenbrier. Clearing larger acreage requires a plan that matches how you actually intend to use the land so you do not overpay to strip acres that would look better thinned.</p>
            <p>On multi-acre jobs, we often combine methods on the same property: full clearing and stump removal along the driveway route and home site, paired with selective woodland thinning and forestry mulching across the surrounding woods or future pasture. That approach gives you a clean building envelope, preserves a shaded wooded buffer along the road or property line, and keeps protective organic mulch over the sloped ground so the red clay stays in place when summer thunderstorms roll off Crowders Mountain.</p>

            <h3>Commercial Site Clearing &amp; Builder Prep</h3>
            <p>For local home builders, commercial contractors, and property owners developing parcels along Franklin Boulevard, Cox Road, Wilkinson Boulevard, and the I-85 and US-321 corridors, schedule reliability and clean hand-offs matter most. We work directly from your staked clearing limits and site plans, respect flagged tree-save areas and stream buffers, and clear to the exact perimeter your erosion-control and grading crews need. Because the owner is on the machine on every job, there is no translation gap between what we walk with your superintendent and what gets cleared on site.</p>

            <h3>Selective Clearing, Driveways, Outbuildings &amp; Waterfront Lots</h3>
            <p>Not every Gastonia land clearing project is a blank-slate build. Property owners bring us in for specialized clearing jobs across the city and county:</p>
            <ul>
              <li><strong>Selective Clearing &amp; Tree Preservation:</strong> Opening up choked woods by removing scrub pine, sweetgum saplings, and deadfall while keeping mature white oaks, red oaks, hickories, and dogwoods untouched. We keep heavy tracks off critical root zones so saved trees stay healthy years after we leave.</li>
              <li><strong>Driveway &amp; Access Road Clearing:</strong> Cutting new residential driveways, farm lanes, and cul-de-sac entrances through thick timber so surveyors, well drillers,perc testers, and dump trucks can reach the back of the property.</li>
              <li><strong>Clearing for Pools, Barns &amp; Outbuildings:</strong> Pushing back a wooded tree line or clearing a dedicated footprint for a detached shop, pole barn, horse run-in, or backyard pool without disturbing the rest of your established lawn.</li>
              <li><strong>South Fork &amp; Shoreline Lot Clearing:</strong> Careful view corridors and home-site clearing on sloped parcels near the South Fork Catawba River and eastern Gaston County coves where buffer rules and steep banks demand low-impact work.</li>
              <li><strong>Stump Grinding &amp; Stump Removal:</strong> Grinding yard stumps below grade for grass and landscaping, or digging out full root balls with an excavator where structures or pavement will go.</li>
            </ul>

            <h3>How We Handle Underbrush vs. Heavy Timber 8 Inches and Wider</h3>
            <p>Matching the machine to the timber diameter is the biggest factor in keeping your clearing cost fair and your ground intact. For thickets, briars, and saplings under 8 inches in diameter, a high-flow tracked forestry mulcher is the fastest, cleanest tool: one machine cuts, shreds, and spreads the woody material into a uniform mulch blanket right where it stands, with zero burn piles and no haul-off trucks needed.</p>
            <p>Trees <strong>8 inches in diameter and wider</strong> require a different approach than brush mulching. Trying to grind mature pines or heavy hardwoods from the top down with a mulcher is slow and leaves tall, splintered stumps behind. When your Gastonia lot has timber 8 inches and wider that needs to come out, we bring in an excavator to take the trees down safely, pop the root balls out of the clay, and haul the logs and heavy debris off the property. All of our clearing is 100% mechanical cutting, mulching, and excavation &mdash; we never use herbicides or chemical sprays.</p>

            <h3>Gastonia Terrain: Piedmont Red Clay, Ridge Rock &amp; Creek Bottoms</h3>
            <p>Anyone who has dug a posthole in Gastonia knows Piedmont red clay has two moods: brick-hard in August and slick as grease after a winter rain. Most uplands around Gastonia sit on Cecil and Pacolet clay loam, while parcels closer to Crowders Mountain, the Pinnacle, and the western ridges run into shallow rocky soils and weathered granite ledges. Down along Duharts Creek, Long Creek, Crowders Creek, and the South Fork Catawba River, the ground drops into steeper ravines and soft alluvial bottoms.</p>
            <p>Stripping red clay bare on a slope without a plan invites washouts and gullies during the first heavy rain. We run low-ground-pressure tracked machines, time our work around wet weather so we do not pump mud or leave deep ruts, and leave shredded mulch cover on sloped areas that are not immediately being graded.</p>

            <h3>Permits, Buffers &amp; Rules to Know in Gastonia (Confirm Locally)</h3>
            <p>Regulations depend on whether your parcel sits inside Gastonia city limits, in another incorporated Gaston County town, or in unincorporated county jurisdiction. We always recommend that property owners confirm specific requirements with the city or county before work begins:</p>
            <ul>
              <li><strong>One-Acre Land Disturbance Rule:</strong> In North Carolina, disturbing more than one acre of land generally requires an approved Sedimentation and Erosion Control Plan through <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a> or the applicable local program before bare-earth clearing and grading start.</li>
              <li><strong>Catawba River &amp; Stream Buffers:</strong> Ripariang buffer rules protect the Catawba River basin, and properties bordering regulated streams or coves must observe vegetative buffer zones. Waterfront parcels on impounded Catawba lakes are also subject to <a href="https://www.duke-energy.com/community/lakes/services" target="_blank" rel="noopener">Duke Energy Lake Services</a> shoreline management guidelines.</li>
              <li><strong>Open Burning vs. Mulching &amp; Hauling:</strong> Open-burning regulations differ inside <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a> limits compared with unincorporated <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a> and <a href="https://www.ncforestservice.gov/" target="_blank" rel="noopener">NC Forest Service</a> burn-permit rules. Mulching underbrush in place and hauling off larger timber avoids smoke, burn bans, and leftover ash piles altogether.</li>
              <li><strong>Call Before You Dig:</strong> Before any stump removal, root-ball excavation, or ground disturbance, underground utilities must be located through <a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a>.</li>
            </ul>

            <h3>What Is Included &mdash; and What We Do Not Do</h3>
            <p>When you hire Land Clearing Gastonia, your written price covers our on-site boundary and tree walk, equipment mobilization, 100% mechanical brush and tree clearing to the agreed finish, and a final walk-through with you before we load up. Stump grinding and full stump/root-ball removal are itemized clearly whenever your project requires them.</p>
            <p>To keep our work focused and straightforward, there are several things we never claim or offer: we do not perform house pads, finish grading, or foundation excavation; we do not offer kudzu, vine, or invasive species eradication programs; and we never apply herbicides or chemical treatments. <strong>We clear, then hand off to your grading contractor.</strong></p>""",
    "figures": [
        (
            "full-lot-clearing",
            "Cleared residential home site in Gastonia, NC with mature hardwood trees preserved along the boundary",
            "FIELD PHOTO · Home site cleared to dirt with keeper hardwoods protected along the lot line.",
        ),
        (
            "ctl-mulcher-cleared-lot-excavator",
            "Tracked forestry mulcher and excavator on a cleared Gaston County hillside tract",
            "FIELD PHOTO · Tracked mulcher for brush and saplings paired with an excavator for 8-inch-plus timber and root balls.",
        ),
    ],
    "photo_band": {
        "image": "finished-site-prep",
        "quote": "Cleared to bare red clay where you build. Kept shaded where you live.",
        "sub": "Stumps and root balls pulled clean out of the build footprint and driveway, with your flagged perimeter oaks left standing.",
    },
    "callout_title": "Want us to walk your Gastonia lot?",
    "callout_text": (
        "Send us the road or parcel location. We will meet you on site, flag the trees you want to keep, "
        "and give you one firm written price."
    ),
    "other_eyebrow": "EVERY SERVICE WE OFFER IN GASTONIA",
    "other_h2": "Other Services We Provide in Gastonia",
    "other_intro": (
        "Browse our specialized land clearing sub-services in Gastonia, NC below, or explore our Forestry Mulching "
        "and Brush Clearing silos."
    ),
    "why_eyebrow": "WHY GASTONIA PROPERTY OWNERS CALL US",
    "why_h2": "Why Choose Land Clearing Gastonia",
    "reasons": [
        (
            "You Talk Directly to the Operator",
            "No out-of-state call centers and no commission salespeople. The person who answers (704) 397-3652 is the person who walks your Gastonia lot and runs the machine.",
        ),
        (
            "Right Equipment for 8\"+ Timber",
            "We do not try to force a brush mulcher through mature timber. When trees 8 inches and wider need to come down, we bring an excavator and haul the logs off.",
        ),
        (
            "No Pre-Cleared Access Needed",
            "If your lot is grown up solid to the road ditch, you do not have to hire someone else to open a gate first. Our crew cuts its own path in.",
        ),
        (
            "Keeper Trees Flagged Together",
            "We walk the parcel with you before starting and mark every oak, hickory, or dogwood you want saved, keeping heavy tracks off their root zones.",
        ),
        (
            "Clean Hand-Off to Your Grader",
            "We clear to the exact footprint your builder or grading contractor needs — pulling root balls where structures go — so the next trade can roll right in.",
        ),
        (
            "Respect for Red Clay & Weather",
            "We know Gaston County clay. If a downpour soaks your lot, we wait until the ground can support the tracks without tearing up your yard or street.",
        ),
    ],
    "why_copy": (
        "Plenty of folks with a skid steer can knock down saplings, but proper land clearing in Gastonia takes local judgment: "
        "knowing when to mulch in place to hold a red-clay bank, when to bring an excavator to pull root balls for a footer, "
        "and how to leave the saved hardwoods standing healthy for decades. That is how we treat every lot we step onto on this side of the Catawba."
    ),
    "faq_eyebrow": "GASTONIA LAND CLEARING Q&A",
    "faq_h2": "Gastonia Land Clearing FAQs",
    "faqs": [
        (
            "How much does land clearing cost per acre in Gastonia, NC?",
            "Our planning guide for full-acreage land clearing in Gastonia is $2,000 - $8,000 per acre depending on brush density, how many trees are 8 inches or wider, slope, surface rock, and access. Stump grinding and full stump removal are quoted separately. Smaller city lots and narrow corridors are priced by the job after a free on-site walk-through.",
        ),
        (
            "How do you handle trees 8 inches and wider on a Gastonia building lot?",
            "Trees 8 inches in diameter and wider get a different approach from underbrush mulching. For heavy tree removal, we bring an excavator to take down the trees, dig out the root balls where a foundation or driveway will sit, and haul the logs off the property.",
        ),
        (
            "Do you do house pads, finish grading, or excavation?",
            "No. We do not build house pads, perform finish grading, or dig foundations. We clear the trees, brush, and stumps across your building footprint and hand a clean site off to your grading contractor.",
        ),
        (
            "Can you clear a lot in Gastonia without burning brush piles?",
            "Yes. Between mulching smaller growth in place and hauling off heavy timber 8 inches and wider, we clear residential and commercial parcels in Gastonia without open burning or leaving smoldering brush piles behind.",
        ),
        (
            "Do I need to clear a path before you can get your machines onto my property?",
            "No minimum pre-cleared pass width is required. As long as you have legal access from the road or an easement, our tracked equipment works its own path into overgrown lots and thick woods.",
        ),
        (
            "Do you use herbicides or chemical sprays to kill brush?",
            "Never. Every job we do is 100% mechanical cutting, mulching, and tree/stump removal. We do not apply herbicides or chemicals of any kind.",
        ),
        (
            "Do I need a permit to clear my lot in Gastonia, NC?",
            "Land-disturbing activity over one acre in North Carolina generally requires an approved erosion and sedimentation control plan, and buffers apply along the South Fork Catawba River and regulated creeks. Commercial developments inside Gastonia city limits may also have tree-save or landscaping requirements on their site plan. Always confirm the exact rules for your parcel with the City of Gastonia or Gaston County before clearing starts.",
        ),
        (
            "Can you save the big oak trees on my lot and just clear the pines and underbrush?",
            "Yes. Selective clearing is a big part of our work in Gastonia neighborhoods like Gardner Park, Robinwood, and Union Road. We walk the lot with you first, flag every tree you want kept, and protect their root zones while clearing the surrounding pine and sweetgum.",
        ),
        (
            "Are stump grinding and stump removal included in land clearing?",
            "Stump grinding and full stump or root-ball removal are quoted as separate line items so you only pay for what your project needs. For a home foundation or paved driveway, we pull the whole root ball out; for lawn and pasture areas, grinding or flush cutting is often more cost-effective.",
        ),
        (
            "What happens if it rains heavily right before my clearing date?",
            "Soaked Piedmont red clay ruts easily under heavy equipment. If a hard rain hits Gastonia before or during your job, we pause a day or two until the ground firms up so we protect your soil, saved trees, and street frontage.",
        ),
        (
            "How soon can you walk my property in Gastonia for an estimate?",
            "We can usually meet you on site in Gastonia within a few days of your call. Call (704) 397-3652 or submit the form at the top of this page to set up a time.",
        ),
    ],
    "cta_h2": "Ready to walk your Gastonia lot?",
    "cta_sub": "Talk directly with the operator at (704) 397-3652 or send the form for a free on-site land clearing estimate.",
}


def run():
    html = lib.render_service_page(LAND_PILLAR_DATA)
    out = lib.write_page(LAND_PILLAR_DATA["slug"], html)
    lib.sync_sitemap()
    print(f"Built {out}")


if __name__ == "__main__":
    run()
