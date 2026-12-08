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
    "title": "Land Clearing Gastonia NC | Lot, Acreage & Site Clearing",
    "meta_desc": (
        "Local land clearing in Gastonia, NC for home sites, wooded acreage, driveways & commercial lots. "
        "Josh walks your lot first for a straight quote. Free estimates: (704) 397-3652."
    ),
    "og_image": "ctl-mulcher-mountain-clearing-haul-off",
    "hero_image": "ctl-mulcher-mountain-clearing-haul-off",
    "breadcrumbs": [
        ("Home", ""),
        ("Land Clearing in Gastonia, NC", "land-clearing-gastonia-nc"),
    ],
    "eyebrow": "OWNER-OPERATED GASTON COUNTY CREW",
    "h1": "Land Clearing Gastonia NC",
    "hero_lead": [
        "Whether you are opening up a wooded home site off Robinson Road, clearing family acreage south of Chapel Grove toward Crowders Creek, or reclaiming a tight lot in Gastonia, we clear your land with care. Josh walks your lines with you first, flags every big tree you want to keep, and gives you a straight written quote.",
        "We handle home sites, multi-acre rural tracts, driveways, barn spots, and commercial lots across Gastonia, Belmont, Mount Holly, Dallas, Cramerton, Bessemer City, and Lowell. Contact us to talk through your land and what you want to do with it.",
    ],
    "hero_checks": [
        "Josh walks your land first for a straight written quote",
        "CAT forestry mulcher for brush & saplings under 8\"",
        "Excavator & haul-off for trees 8\"+ and building stumps",
        "100% mechanical clearing — zero burn piles or herbicides",
    ],
    "form_title": "Get a Free Land Clearing Quote",
    "form_sub": "Tell us where your lot is in Gastonia. Josh will meet you on site and give you a straight written quote.",
    "notes_label": "What would you like to do with your land?",
    "notes_ph": "Home site, driveway cut, open up the woods, big oak trees to keep, approximate timeline...",
    "trust_fourth": ("Built for Piedmont Red Clay", "Tracked machines & careful wet-weather timing"),
    "process_eyebrow": "HOW OUR GASTONIA CREW WORKS",
    "process_h2": "What Our Land Clearing Process Is",
    "process_intro": (
        "Every Gastonia land clearing job follows four simple steps so you know what stays, "
        "what goes, and what the job costs before we unload."
    ),
    "steps": [
        (
            "Walk Your Land With Josh",
            "Josh meets you on your Gastonia property wherever works best for you (a quick photo ahead of time helps, never required). Together you check your lines, flag big trees to keep, and look over slopes and access.",
        ),
        (
            "Straight Written Quote",
            "You get one clear written quote detailing the clearing area, how brush vs. trees 8 inches and wider will be handled, and whether stumps are coming out for construction.",
        ),
        (
            "CAT Forestry Mulching & Heavy Clearing",
            "Our compact track loader and CAT forestry mulcher cuts its own way in and clears brush and saplings, while our excavator takes down heavy trees 8 inches and wider and pulls root balls where needed.",
        ),
        (
            "Final Walk-Through",
            "Before we load up, we walk the open land with you to make sure every keeper tree and boundary looks right and the site is ready for your family or contractors.",
        ),
    ],
    "process_after": (
        "Most residential lot clearing jobs in Gastonia take one to three days. "
        "If hard rain soaks the red clay right before we start, we call you and wait for drier ground so we do not tear up your yard or roots."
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
    "depth_h2": "Complete Land Clearing Built for Gastonia Woods, Lots & Clay",
    "depth_prose_html": """            <h3>Residential Lot Clearing Across Gastonia</h3>
            <p>A big part of our work in Gastonia starts with a homeowner or builder looking at a wooded lot where you can barely see twenty feet past the road. On lots around Gardner Park, Robinwood, Armstrong Park, and off New Hope Road, the goal is clearing the house spot, septic zone, and yard cleanly while protecting neighbor fences and big shade trees. You do not need a cleared entrance first &mdash; our tracked machines cut their own way in from the street.</p>
            <p>When you are clearing land for new construction, simple brush cutting is not enough. Any stump left buried under a house pad or concrete driveway will eventually rot and sink. Across your building footprint, we take out the standing trees, pull the stumps and root balls, and leave clean ground ready for your grading contractors.</p>

            <h3>Acreage &amp; Rural Tract Clearing in Gaston County</h3>
            <p>Head south toward Chapel Grove and Crowders Creek, west toward Bessemer City, or north up US-321 toward Dallas and Pasour Mountain, and lots open up into five, ten, and forty-acre tracts. Many of these properties are old pastures or cutover woods grown up in volunteer pine, sweetgum, cedar, and tangled vines.</p>
            <p>With hands-on experience across Gaston County, we help you match the clearing method to how you want to use your land. On bigger tracts, we often combine full stumping on the house spot with CAT forestry mulching across the surrounding woods or pasture. That keeps your big shade trees, lets your family walk and enjoy the forest, and leaves fresh wood mulch on sloped red clay to help stop erosion.</p>

            <h3>Commercial Site Clearing &amp; Working With Contractors</h3>
            <p>Unlike big out-of-state land clearing companies, we are right here in Gaston County and care about sustainable clearing and land preservation. For local business owners and contractors developing lots along Franklin Boulevard, Cox Road, Wilkinson Boulevard, and US-321, we clear strictly to your staked lines, protect tree-save zones, and hand off a clean site on schedule.</p>

            <h3>Selective Clearing, Driveways, Barns &amp; Waterfront Lots</h3>
            <p>Not every project is a blank-slate build. Landowners across Gastonia contact us for five specialized clearing needs:</p>
            <ul>
              <li><span class="ui-strong">Selective Clearing &amp; Tree Preservation:</span> Clearing thick brush, volunteer saplings, and vines under your big oaks and hickories so you keep your forest and can actually walk it or camp on it.</li>
              <li><span class="ui-strong">Driveway &amp; Access Road Clearing:</span> Cutting wide, stump-free driveways and farm lanes so surveyors, well drillers, perc testers, and delivery trucks can reach the back of your land.</li>
              <li><span class="ui-strong">Pools, Barns &amp; Outbuildings:</span> Pushing back a backyard tree line or clearing a clean spot for a metal shop, pole barn, or swimming pool without tearing up your yard.</li>
              <li><span class="ui-strong">South Fork &amp; Shoreline Lots:</span> Careful low-impact clearing on sloped lots near the South Fork Catawba River where buffers and steep banks matter.</li>
              <li><span class="ui-strong">Stump Grinding &amp; Stump Removal:</span> Grinding yard stumps down for grass, or pulling full root balls with an excavator where new construction or driveways will go.</li>
            </ul>

            <h3>How We Handle Brush vs. Trees 8 Inches and Wider</h3>
            <p>Matching the right machine to the tree size keeps your cost fair and protects your ground. For thick brush, vines, and saplings under 8 inches wide, our compact track loader with a CAT forestry mulcher is fast, flat, and clean &mdash; turning undergrowth into neat wood mulch with zero burn piles or dump trucks.</p>
            <p>Trees <strong>8 inches in diameter and wider</strong> get a different approach. Rather than wasting time trying to grind big trunks from the top, we bring in an excavator to take heavy timber down safely, pull root balls where needed, and haul the logs away. All of our work is 100% mechanical &mdash; we never spray herbicides or chemicals.</p>

            <h3>Gastonia Red Clay, Hills &amp; Creek Bottoms</h3>
            <p>Anyone who has dug a hole in Gastonia knows Piedmont red clay is brick-hard in August and slick after a hard rain. Land near Crowders Mountain runs into shallow rock ledges, while lots along Duharts Creek, Long Creek, Crowders Creek, and the South Fork drop steeply toward the water. We run wide rubber-tracked machines, wait out wet days so we do not rut your land, and leave wood mulch over sloped soil.</p>

            <h3>Local Permits, Buffers &amp; Utility Checks (Confirm Locally)</h3>
            <p>Rules depend on whether your property sits inside Gastonia city limits or in unincorporated Gaston County. Always check with the city or county before clearing begins:</p>
            <ul>
              <li><span class="ui-strong">One-Acre Erosion Rule:</span> Bare-dirt clearing over one acre in North Carolina generally requires an erosion plan through <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a> or the local office before construction clearing starts.</li>
              <li><span class="ui-strong">Catawba River &amp; Creek Buffers:</span> Riparian buffer rules protect the Catawba River basin and local creeks, and lakefront lots also follow <a href="https://www.duke-energy.com/community/lakes/services" target="_blank" rel="noopener">Duke Energy Lake Services</a> rules.</li>
              <li><span class="ui-strong">No Open-Burning Hassles:</span> Burning rules differ between <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a> limits, <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a>, and <a href="https://www.ncforestservice.gov/" target="_blank" rel="noopener">NC Forest Service</a> burn permits. Mulching brush and hauling heavy logs avoids smoke and burn bans completely.</li>
              <li><span class="ui-strong">Call Before You Dig:</span> Always contact <a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a> before any stump removal or digging near utilities.</li>
            </ul>

            <h3>What Is Included in Your Land Clearing Quote</h3>
            <p>Every written quote covers Josh walking your property with you, bringing our equipment on site, 100% mechanical brush and tree clearing to your agreed finish, and a final walk-through before we load up. Stump grinding and full root-ball removal are listed clearly whenever your project needs them.</p>
            <p>We keep our scope plain and honest: we do not build house pads, do finish grading, or dig foundations; we do not offer kudzu or invasive species spray programs; and we never use herbicides. <strong>We clear your land cleanly and hand it off ready for your grading contractors.</strong></p>""",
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
