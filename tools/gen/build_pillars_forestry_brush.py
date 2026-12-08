"""Phase 1 builder: /forestry-mulching-gastonia-nc/ and /brush-clearing-gastonia-nc/ (Core Pillars #2 and #3)."""
from . import config as cfg
from . import lib

FORESTRY_PILLAR_DATA = {
    "slug": "forestry-mulching-gastonia-nc",
    "service_name": "Forestry Mulching",
    "city": "Gastonia",
    "city_slug": "gastonia-nc",
    "silo_key": "forestry",
    "form_option": "Forestry Mulching",
    "title": "Forestry Mulching Gastonia NC | Brush Removal & Site Prep",
    "meta_desc": (
        "Single-machine forestry mulching in Gastonia, NC for brush removal, trails, pastures & light site prep. "
        "No burning or haul-off. Free estimates: (704) 397-3652."
    ),
    "og_image": "forestry-mulcher-active",
    "hero_image": "forestry-mulcher-active",
    "breadcrumbs": [
        ("Home", ""),
        ("Forestry Mulching in Gastonia, NC", "forestry-mulching-gastonia-nc"),
    ],
    "eyebrow": "SINGLE-MACHINE MASTICATION IN GASTON COUNTY",
    "h1": "Forestry Mulching Gastonia NC",
    "hero_lead": [
        "When pine saplings, sweetgum thickets, privet, and thorny greenbrier swallow your woods in Gastonia, you do not need a bulldozer scraping away your topsoil or weeks of smoldering brush piles. Forestry mulching uses one high-flow tracked machine to handle heavy brush removal and vegetation management right where it stands, leaving a clean carpet of wood mulch that holds Piedmont red clay in place with zero separate debris removal.",
        "From clearing overgrown residential acreage along New Hope Road and Union Road to twenty-acre tracts near Crowders Creek, Pasour Mountain, and the South Fork Catawba River, we walk the property with you first, flag every mature hardwood tree you want to keep, and give you a firm written free quote.",
    ],
    "hero_checks": [
        "No burn piles, smoke, or haul-off trucks",
        "Mulch blanket protects red clay slopes",
        "Low-ground-pressure tracked equipment",
        "Direct line to the owner-operator",
    ],
    "form_title": "Get a Free Forestry Mulching Estimate",
    "form_sub": "Tell us about your wooded lot or acreage in Gastonia. You'll hear back from the operator who runs the mulcher.",
    "notes_label": "What kind of undergrowth do you want mulched?",
    "notes_ph": "Underbrush under oaks, overgrown pasture, ATV/walking trails, survey lines, approximate acreage...",
    "trust_fourth": ("Zero Haul-Off or Burning", "Mulched in place to protect topsoil"),
    "process_eyebrow": "HOW FORESTRY MULCHING WORKS",
    "process_h2": "What Our Forestry Mulching Process Is",
    "process_intro": (
        "Forestry mulching is the cleanest, fastest way to reclaim overgrown Gaston County woods when you do not need stumps pulled for a building foundation."
    ),
    "steps": [
        (
            "On-Site Canopy & Boundary Walk",
            "We walk the woods with you in Gastonia to check property lines, flag the oaks, hickories, and dogwoods you want saved, and identify any timber 8 inches or wider that should stay or be handled separately.",
        ),
        (
            "Written Scope & Per-Acre or Job Price",
            "You get a clear written quote specifying the exact area to be mulched, the target finish height, and any trails, fence lines, or view corridors included.",
        ),
        (
            "High-Flow Tracked Mulching",
            "Our tracked forestry mulcher cuts its own path in, grinding saplings, brush, and downed limbs down to ground level and spreading the shredded wood evenly over the soil.",
        ),
        (
            "Final Walk-Through",
            "We walk the newly opened woods or field with you before loading up so you can see the sightlines, trails, and mulch cover firsthand.",
        ),
    ],
    "process_after": (
        "Because a single tracked machine and operator perform the cutting, grinding, and spreading in one pass, "
        "most residential and small-acreage forestry mulching jobs in Gastonia wrap up in one to two days without dump trucks tearing up your driveway."
    ),
    "areas_eyebrow": "GASTON COUNTY SERVICE AREAS",
    "areas_h2": "Where We Serve",
    "areas_intro": (
        "We run forestry mulching jobs across all of Gastonia and in the surrounding Gaston County towns every week."
    ),
    "where_we_serve_cards": [
        {
            "slug": f"forestry-mulching-{t['slug']}",
            "tag": f"{t['card_meta']} · NC",
            "name": f"Forestry Mulching in {t['name']}, NC",
            "meta": t["note"],
        }
        for t in cfg.WAVE_1_TOWNS
    ],
    "depth_eyebrow": "GASTONIA FORESTRY MULCHING GUIDE",
    "depth_h2": "Why Forestry Mulching Fits Gaston County Woods & Red Clay",
    "depth_prose_html": """            <h3>How Single-Machine Forestry Mulching Works</h3>
            <p>Traditional land clearing pushes trees and brush into huge dirt-filled windrows that either have to be burned for days or loaded into dump trucks and hauled away. Forestry mulching works completely differently. A dedicated rotary drum head mounted on a compact tracked carrier feeds standing saplings, thickets, and felled limbs into carbide teeth spinning at high speed. Within seconds, an impenetrable wall of sweetgum, privet, young loblolly pine, and briars is turned into a three-to-four-inch layer of shredded bark and wood fibers sitting directly on the forest floor.</p>
            <p>For property owners in Gastonia &mdash; from wooded neighborhoods off Garrison Boulevard and Robinwood to larger rural tracts along Robinson Road and Chapel Grove &mdash; that single-machine approach means no topsoil is scraped away, no feeder roots on mature shade trees are ripped up by a root rake, and you can walk or drive a utility vehicle across the ground the same afternoon we finish.</p>

            <h3>Forestry Mulching vs. Full Lot Clearing, Bush Hogging &amp; Site Prep</h3>
            <p>The right method comes down to what happens on the ground next. If you are pouring a concrete slab, digging house footers, or cutting a graded driveway where buried wood cannot stay in the soil, you need full land clearing with stump and root-ball extraction rather than surface mulching. If your goal is light surface site prep for a pole barn or fence line, opening up the understory beneath mature hardwoods, reclaiming an old pasture, cutting walking or hunting trails, or clearing overgrown five-acre tracts so you can actually see the lay of your land, forestry mulching is almost always the smarter and more economical choice.</p>
            <p>Compared to standard bush hogging &mdash; which handles tall grass, weeds, and light woody stems up to an inch or two &mdash; a high-flow forestry mulcher chews through dense saplings, briar walls, and heavy woody vegetation in one pass without leaving jagged stalks or windrows behind. That means no separate debris removal crew and no dump trucks tearing up your driveway.</p>
            <p>We also use a clear tree diameter rule on every Gastonia job: saplings, brush, and scrub trees under 8 inches in diameter are ideal for the mulching head. <strong>Trees 8 inches in diameter and wider get a different approach.</strong> Rather than spending hours grinding large trunks from the top down, we either leave mature 8-inch-plus hardwood trees standing as part of a park-like canopy or, if you need heavy timber removal, we bring in an excavator to take those trees down and haul them off.</p>

            <h3>Specialized Forestry Mulching, Brush Removal &amp; Tree Clearing in Gastonia</h3>
            <p>Every wooded parcel in Gaston County grows back differently depending on sunlight, moisture, and past timber cuts. Our forestry mulching and brush removal work covers eight distinct property needs:</p>
            <ul>
              <li><span class="ui-strong">Underbrush &amp; Brush Removal:</span> Removing the tangled mid-story and ground layer beneath established oaks, poplars, and pines so you get open sightlines, airflow, and a walkable park-like woods.</li>
              <li><span class="ui-strong">Pasture &amp; Field Reclamation:</span> Taking back old fescue pastures and hayfields north and west of Gastonia that have been invaded by sweetgum sprouts, eastern red cedar, sumac, and volunteer pine trees.</li>
              <li><span class="ui-strong">Trail Cutting &amp; Trail Clearing:</span> Mulching smooth, four-to-twelve-foot-wide paths for walking, ATVs, side-by-sides, horses, and property maintenance access across sloped or creek-cut acreage.</li>
              <li><span class="ui-strong">Hunting Land &amp; Food Plot Clearing:</span> Opening shooting lanes, bedding edges, and sun-lit food plot clearings on rural Gaston County timber tracts without disturbing adjacent cover.</li>
              <li><span class="ui-strong">Right-of-Way &amp; Easement Clearing:</span> Clearing private driveway easements and shared access lanes directly for landowners, and supporting prime contractors as a subcontractor on utility, water, sewer, and pipeline corridors.</li>
              <li><span class="ui-strong">Survey Line &amp; Boundary Clearing:</span> Cutting clean line-of-sight corridors along boundary bearings so licensed surveyors and fence crews can set pins and string wire without fighting briars.</li>
              <li><span class="ui-strong">Woodland Thinning &amp; Vegetation Management:</span> Selectively mulching crowded, stunted pine and sapling stands so the strongest keeper trees get the water, sunlight, and root space to mature.</li>
              <li><span class="ui-strong">Firebreak &amp; Fuel Reduction:</span> Reducing dense ladder fuels, deadfall, and pine-needle-draped brush around rural home sites, barns, and timber stands. While fuel reduction lowers surface brush loads, no clearing method can guarantee fire protection.</li>
            </ul>

            <h3>Vegetation Management on Gastonia Red Clay &amp; South Fork Slopes</h3>
            <p>Gaston County terrain rarely stays flat for long. Parcels near Crowders Mountain, the South Fork Catawba River, Duharts Creek, and Long Creek drop steeply down to water over erodible Cecil red clay. When a bulldozer blades those slopes bare, the very first summer downpour cuts ruts and washes red silt straight toward the creek.</p>
            <p>Forestry mulching handles heavy vegetation management while keeping the living root mat of your keeper trees intact in the ground and laying down an immediate interlocking blanket of coarse wood shreds. That mulch layer breaks the impact of heavy rain, slows surface sheet flow, holds moisture in the soil during dry spells, and gradually breaks down into organic matter. Because our machines run on wide rubber tracks with low ground pressure &mdash; and because we wait out saturated ground after heavy rains &mdash; your slopes stay stable.</p>

            <h3>Local Burning Permits, Erosion Plans &amp; Stream Buffers (Confirm Locally)</h3>
            <p>One of the biggest headaches with conventional clearing and debris removal inside and around Gastonia is dealing with woody piles and burn permit rules. Always confirm the current permit requirements for your specific parcel with the city or county before starting work:</p>
            <ul>
              <li><span class="ui-strong">No Open-Burning Hassles:</span> Open burning of land-clearing debris is tightly restricted inside <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a> limits and subject to air-quality and <a href="https://www.ncforestservice.gov/" target="_blank" rel="noopener">NC Forest Service</a> burn permit rules in unincorporated <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a>. Forestry mulching eliminates burn piles and smoke completely.</li>
              <li><span class="ui-strong">Erosion &amp; Sedimentation Thresholds:</span> Under <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a> rules, bare-earth land disturbance over one acre generally requires an approved erosion and sedimentation control plan. Because forestry mulching leaves stumps, root systems, and a protective mulch layer in place rather than turning soil, it is far gentler on the ground &mdash; though you should always verify local permit requirements if your site prep connects to construction.</li>
              <li><span class="ui-strong">Catawba &amp; Creek Buffers:</span> Properties bordering the South Fork Catawba River, Catawba mainstem coves, or perennial streams must respect riparian buffer zones and <a href="https://www.duke-energy.com/community/lakes/services" target="_blank" rel="noopener">Duke Energy Lake Services</a> rules where applicable.</li>
              <li><span class="ui-strong">Underground Utilities:</span> Even though forestry mulching works at the surface, any stump grinding or subsurface work requires a locate call to <a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a> first.</li>
            </ul>

            <h3>What Is Included in Your Site Prep &amp; Debris Removal Quote</h3>
            <p>Every forestry mulching free quote in Gastonia includes an on-site walk-through with the operator, flagging of keeper trees and boundaries, mobilization of our tracked mulcher (no pre-cleared access lane required), <strong>100% mechanical cutting and mulching &mdash; no burn piles, no separate debris removal, and no herbicides</strong> &mdash; and a final inspection walk with you.</p>
            <p>We keep our scope honest: we handle surface vegetation removal and light site prep clearing, not finish grading, house pad prep, or foundation excavation; we do not offer invasive species or kudzu eradication programs; and we never apply herbicides or chemical treatments. Everything we do is 100% mechanical cutting and mulching.</p>""",
    "figures": [
        (
            "ctl-mulcher-mountain-clearing",
            "Tracked forestry mulcher on a freshly mulched hillside clearing in the Gaston County foothills",
            "FIELD PHOTO · Single-machine forestry mulching leaves a protective shredded wood layer over sloped red clay.",
        ),
        (
            "after-land-clearing",
            "Park-like wooded lot in Gaston County after selective underbrush mulching",
            "FIELD PHOTO · Understory opened up while mature oaks and pines remain untouched.",
        ),
    ],
    "photo_band": {
        "image": "before-land-clearing",
        "quote": "One tracked machine. No burn piles. No bare mud.",
        "sub": "Saplings and thickets shredded right where they stand so Gaston County red clay stays covered when the summer storms hit.",
    },
    "callout_title": "Ready to open up your Gastonia woods?",
    "callout_text": (
        "Tell us where the parcel is. We will walk the woods with you, mark the trees to keep, "
        "and give you a straight written price for forestry mulching."
    ),
    "other_eyebrow": "ALL SERVICES IN GASTONIA",
    "other_h2": "Other Services We Provide in Gastonia",
    "other_intro": (
        "Explore our specialized forestry mulching sub-services in Gastonia, NC below, or view our Land Clearing "
        "and Brush Clearing silos."
    ),
    "why_eyebrow": "WHY GASTONIA LANDOWNERS CHOOSE OUR MULCHING CREW",
    "why_h2": "Why Choose Us for Forestry Mulching in Gastonia",
    "reasons": [
        (
            "Direct Owner-Operator Precision",
            "In selective mulching, the operator in the cab decides every second what gets mulched and what gets spared. The owner who walks your lot with you is the one running the controls.",
        ),
        (
            "Root-Zone Care for Mature Hardwoods",
            "We stay off the critical root flares of your prized white oaks, red oaks, and hickories so opening up your woods does not stress the canopy.",
        ),
        (
            "Honest Advice on 8\"+ Trees",
            "We will never waste your budget trying to mulch large timber that should stay standing or be removed with an excavator.",
        ),
        (
            "We Cut Our Own Path In",
            "You do not need an existing trail or wide clearing for us to start. Our tracked machine mulches its own entry from the road or driveway.",
        ),
        (
            "No Burn Piles or Ash Heaps",
            "Everything is shredded into a clean, walkable mulch layer right where it stood — ideal for neighborhoods and rural tracts alike.",
        ),
        (
            "Firm Written Pricing",
            "You know the exact price before the machine unloads. No vague day-rate surprises or hidden fuel fees.",
        ),
    ],
    "why_copy": (
        "Good forestry mulching transforms a tangled, unwalkable parcel into the best-looking part of your property in a matter of hours. "
        "Whether you want to see down to the creek behind your house in Gastonia or open up ten acres of timber toward Crowders Mountain, "
        "we treat your trees and soil like our own."
    ),
    "faq_eyebrow": "FORESTRY MULCHING Q&A",
    "faq_h2": "Gastonia Forestry Mulching FAQs",
    "faqs": [
        (
            "How much does forestry mulching cost per acre in Gastonia, NC?",
            "Our planning guide for full-acreage forestry mulching in Gastonia is $2,000 - $8,000 per acre depending on sapling density, diameter, slope, surface rock, and access. Smaller residential lots, trails, and survey lines are priced as a flat job after a free on-site walk-through.",
        ),
        (
            "How thick of a tree can you forestry mulch?",
            "Forestry mulching is best suited for brush, thickets, and saplings under 8 inches in diameter. Trees 8 inches and wider get a different approach — we either leave mature hardwoods standing for shade or, if you need heavy trees removed, bring an excavator and haul them off.",
        ),
        (
            "Does forestry mulching remove stumps below the ground?",
            "A forestry mulcher grinds saplings and brush flush with the ground surface, leaving the root structure in the soil to hold the earth together. If you are building a house, pouring a driveway, or need deep stump removal, we quote stump grinding or excavator root-ball extraction separately.",
        ),
        (
            "What happens to all the wood chips and mulch left behind?",
            "The shredded wood stays right on the ground as a natural mulch blanket that suppresses erosion on Gaston County red clay and decomposes into topsoil over time. There is nothing to burn or haul away.",
        ),
        (
            "Will brush grow back after forestry mulching?",
            "Because forestry mulching is 100% mechanical and leaves soil undisturbed without chemicals, some native sprouts can return over time if a sunny area is left completely untended. Keeping a shaded hardwood canopy or mowing open areas periodically with a bush hog or tractor keeps new sprouts down naturally.",
        ),
        (
            "Do you spray herbicides after mulching?",
            "No. We never use herbicides or chemical treatments. All of our clearing and mulching is 100% mechanical.",
        ),
        (
            "Can you mulch on steep hills or near creeks in Gastonia?",
            "Yes. Our low-ground-pressure tracked machines handle typical Piedmont slopes well, and leaving a mulch layer is much safer for creek banks than bare-dirt blading. We always observe stream buffers and wait out wet weather when red clay is slick.",
        ),
        (
            "How many acres can you forestry mulch in a day?",
            "Depending on how thick the sweetgum, pine, and briars are and how steep the ground is, a single high-flow tracked mulcher typically clears between half an acre and two acres per day.",
        ),
        (
            "Can I walk or drive on the land right after forestry mulching?",
            "Yes. As soon as we finish, you can walk the property, ride an ATV or side-by-side along the new trails, or let surveyors and fence crews right in.",
        ),
        (
            "How do I get a free quote for forestry mulching in Gastonia?",
            "Call (704) 397-3652 or fill out the estimate form on this page. We will come walk your Gastonia property with you at no cost and give you a firm written quote.",
        ),
    ],
    "cta_h2": "Ready to reclaim your overgrown woods in Gastonia?",
    "cta_sub": "Call (704) 397-3652 to talk with the operator or request your free on-site forestry mulching walk-through.",
}

BRUSH_PILLAR_DATA = {
    "slug": "brush-clearing-gastonia-nc",
    "service_name": "Brush Clearing",
    "city": "Gastonia",
    "city_slug": "gastonia-nc",
    "silo_key": "brush",
    "form_option": "Brush Clearing",
    "title": "Brush Clearing in Gastonia, NC | Overgrown Lot & Brush Removal",
    "meta_desc": (
        "Mechanical brush clearing & brush removal in Gastonia, NC for overgrown lots, briars, fence lines, ponds & storm debris. "
        "Free estimates: (704) 397-3652."
    ),
    "og_image": "after-land-clearing",
    "hero_image": "after-land-clearing",
    "breadcrumbs": [
        ("Home", ""),
        ("Brush Clearing in Gastonia, NC", "brush-clearing-gastonia-nc"),
    ],
    "eyebrow": "MECHANICAL OVERGROWTH & THICKET REMOVAL",
    "h1": "Brush Clearing in Gastonia, NC",
    "hero_lead": [
        "Give a Gaston County lot two warm summers without a mower and it turns into a wall of blackberry briars, greenbrier, sumac, sweetgum sprouts, and tangled saplings. When a residential weed trimmer or lawn tractor cannot touch it anymore, our tracked brush clearing and mulching equipment takes heavy overgrowth down to the ground fast.",
        "We clear overgrown lots, briar patches, fence lines, retention ponds, drainage ditches, tall fields, and storm-downed limbs across all of Gastonia, NC — walking the property with you first so your fences, survey stakes, and keeper trees stay safe.",
    ],
    "hero_checks": [
        "100% mechanical cutting & mulching — no chemicals",
        "Overgrown lots, fence lines, ditches & ponds",
        "No pre-cleared gate path needed",
        "Direct line to the Gaston County operator",
    ],
    "form_title": "Get a Free Brush Clearing Estimate",
    "form_sub": "Tell us what has grown up on your Gastonia lot. We'll come walk it and give you a straight written price.",
    "notes_label": "Where is the brush or overgrowth?",
    "notes_ph": "Backyard tree line, overgrown vacant lot, fence row, pond bank, storm limbs, tall field...",
    "trust_fourth": ("100% Mechanical Work", "No chemical sprays or smoldering burn piles"),
    "process_eyebrow": "HOW BRUSH CLEARING WORKS",
    "process_h2": "What Our Brush Clearing Process Is",
    "process_intro": (
        "Whether we are cleaning up a quarter-acre backyard in Gastonia or opening a thousand feet of farm fence line, "
        "our four-step process keeps the job simple."
    ),
    "steps": [
        (
            "Walk the Overgrowth Together",
            "We meet you at the property in Gastonia to locate hidden fences, survey pins, septic lids, ditches, or landscaping trees buried inside the brush before any blades spin.",
        ),
        (
            "Written Scope & Flat Price",
            "You get one clear written price covering the exact areas to be cut or mulched and how the material will be finished.",
        ),
        (
            "Mechanical Brush & Thicket Clearing",
            "Using tracked rotary cutters, mulchers, or heavy bush-hog equipment matched to your terrain, we cut and shred the briars and saplings down to ground level.",
        ),
        (
            "Final Walk & Maintenance Advice",
            "We walk the cleared lot or perimeter with you so you can inspect every corner, and we share practical mechanical tips on keeping the area maintainable with standard mowing.",
        ),
    ],
    "process_after": (
        "Most residential brush clearing, fence-line, and overgrown lot cleanup jobs in Gastonia are completed in a single day once our machine unloads."
    ),
    "areas_eyebrow": "GASTON COUNTY SERVICE AREAS",
    "areas_h2": "Where We Serve",
    "areas_intro": (
        "We handle brush clearing and overgrowth cleanup throughout Gastonia and in the surrounding Gaston County communities."
    ),
    "where_we_serve_cards": [
        {
            "slug": f"brush-clearing-{t['slug']}",
            "tag": f"{t['card_meta']} · NC",
            "name": f"Brush Clearing in {t['name']}, NC",
            "meta": t["note"],
        }
        for t in cfg.WAVE_1_TOWNS
    ],
    "depth_eyebrow": "GASTONIA BRUSH CLEARING FIELD GUIDE",
    "depth_h2": "Taking Back Overgrown Lots, Edges & Problem Areas in Gastonia",
    "depth_prose_html": """            <h3>When Overgrowth Gets Too Thick for Yard Equipment</h3>
            <p>In Gastonia&rsquo;s long Piedmont growing season, an untended backyard edge, vacant infill parcel, or field perimeter does not stay grass for long. First come pokeweed, dogfennel, and tall fescue; right behind them come woody blackberry canes, woody greenbrier vines, winged sumac, privet, and thousands of thumb-thick sweetgum and pine saplings. Trying to push a residential zero-turn mower or compact tractor into that tangle bends spindles, punctures tires, and leaves waist-high stubs that hide snakes, ticks, and scrap metal.</p>
            <p>Our brush clearing equipment is built specifically for that stage of growth. With enclosed cabs, heavy steel forestry guards, low-ground-pressure rubber tracks, and high-torque cutting and mulching heads, we walk right into ten-foot-tall briar thickets and dense sapling walls and reduce them to a clean, ground-level mulch layer in a single pass.</p>

            <h3>Brush Clearing vs. Underbrush Mulching: What Is the Difference?</h3>
            <p>Homeowners often ask whether they need brush clearing or forestry mulching. While both use mechanical cutting and mulching equipment, they solve different problems on a property:</p>
            <ul>
              <li><strong>Brush Clearing</strong> focuses on open ground, lot edges, and problem areas where sunlight has fueled dense surface thickets: vacant residential lots, overgrown backyards, briar patches, fence rows, retention pond embankments, roadside ditches, tall fields, and storm-damaged tree lines.</li>
              <li><strong>Underbrush Clearing (Forestry Mulching)</strong> focuses on working beneath an existing forest canopy &mdash; weaving between mature oaks, hickories, and pines to clear the shaded mid-story without harming the standing timber.</li>
            </ul>
            <p>If your Gastonia property has both an overgrown open field and a choked woods line behind it, we handle both on the same visit with the same crew.</p>

            <h3>Seven Specialized Brush Clearing Services in Gastonia</h3>
            <p>We tailor our brush removal approach to the specific part of your property that has gotten out of hand:</p>
            <ul>
              <li><strong>Overgrown Lot Cleanup:</strong> Resetting vacant buildable lots, inherited properties, and code-enforcement parcels in Gastonia neighborhoods from Highland and Loray to Garrison Boulevard and Union Road so buyers, appraisers, and builders can walk the ground.</li>
              <li><strong>Bush Hogging:</strong> Heavy-duty rotary mowing for overgrown fields, rural acreage, meadows, and commercial holding parcels that have grown past lawn-mower height into thick weeds, tall grass, and light saplings.</li>
              <li><strong>Briar &amp; Thicket Clearing:</strong> Grinding down impenetrable blackberry, greenbrier, and thorny thicket walls on open ground and woodland edges so you can reclaim usable yard space.</li>
              <li><strong>Fence Line &amp; Property Line Clearing:</strong> Opening up overgrown wire fences, board fences, and boundary rows so you can repair fencing, see your survey stakes, and re-establish a mowable perimeter.</li>
              <li><strong>Retention &amp; Detention Pond Clearing:</strong> Cutting woody saplings, cattails, and heavy brush off dry detention basins, riprap outfalls, and dam embankments for HOAs and commercial properties along Franklin Boulevard, Cox Road, and I-85 so inspections pass and tree roots do not compromise the berm.</li>
              <li><strong>Ditch &amp; Drainage Clearing:</strong> Clearing brush-choked drainage swales, farm ditches, and intermittent creek banks so stormwater flows freely instead of backing up across your driveway or pasture.</li>
              <li><strong>Storm Debris &amp; Downed Tree Cleanup:</strong> Mulching and clearing blown-down pines, snapped hardwood tops, and tangled limb piles left behind by Piedmont thunderstorms, tropical remnants, and winter ice storms.</li>
            </ul>

            <h3>How We Handle Hidden Obstacles &amp; Larger Trees 8 Inches and Wider</h3>
            <p>Overgrown brush in older Gastonia neighborhoods and former farm tracts almost always hides surprises: old hog wire, T-posts, concrete blocks, well heads, or stacked firewood. That is why every job starts with a careful on-site walk before we unload. Where visibility is zero, we work methodically from the known clean edge inward so we protect existing fences, utilities, and survey monuments.</p>
            <p>When an overgrown lot also contains larger volunteer trees <strong>8 inches in diameter and wider</strong> that you want gone, we step up from brush mulching to heavy tree removal &mdash; bringing in an excavator to take down the larger trunks, pull root balls where needed, and haul the heavy wood off the parcel.</p>

            <h3>Local Ordinances, Stormwater Ponds &amp; Utility Rules (Confirm Locally)</h3>
            <p>Brush clearing in Gastonia often intersects with local property maintenance rules, HOA stormwater inspections, and stream buffers. Always confirm specific requirements with the city or county for your parcel:</p>
            <ul>
              <li><strong>City Nuisance &amp; Overgrowth Notices:</strong> Inside <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a> limits, tall weeds and uncontrolled brush near streets or neighboring homes can trigger nuisance abatement notices. Mechanical brush mulching brings an overgrown lot back into clean, mowable compliance in a single day without open burning.</li>
              <li><strong>Stormwater Pond Maintenance:</strong> Commercial and subdivision detention ponds in Gastonia and <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a> are required to keep embankments and outlet structures clear of woody trees whose roots can pipe water through the dam.</li>
              <li><strong>Stream &amp; Catawba Buffers:</strong> When clearing ditches vs. regulated perennial streams or South Fork Catawba tributaries, riparian buffer rules under <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a> and <a href="https://www.duke-energy.com/community/lakes/services" target="_blank" rel="noopener">Duke Energy Lake Services</a> govern how close mechanical equipment can cut to the water&rsquo;s edge.</li>
              <li><strong>Call NC 811 Before Ground Work:</strong> If your cleanup includes pulling buried posts or grinding stumps, always call <a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a> beforehand to mark underground lines.</li>
            </ul>

            <h3>What Is Included &mdash; and What We Do Not Do</h3>
            <p>Your written brush clearing price includes our on-site hazard and boundary walk, equipment transport, 100% mechanical cutting and mulching of the agreed brush areas, and a final walk-through with you when the dust settles.</p>
            <p>Please note what we never claim or offer: we do not perform finish grading, house pads, or excavation; we do not offer kudzu, vine, or invasive species eradication programs; and we never spray herbicides or chemicals. We cut and mulch mechanically down to the ground so you can take over maintenance with regular mowing.</p>""",
    "figures": [
        (
            "before-land-clearing",
            "Thick briars and sapling overgrowth on a Gastonia residential lot before mechanical brush clearing",
            "FIELD PHOTO · Heavy Piedmont briar and sapling growth along a property edge before clearing.",
        ),
        (
            "forestry-mulcher-active",
            "Compact tracked mulcher cutting through dense brush and saplings in Gastonia, NC",
            "FIELD PHOTO · Enclosed-cab tracked mulcher grinding thick briars and saplings down to ground level.",
        ),
    ],
    "photo_band": {
        "image": "full-lot-clearing",
        "quote": "From a wall of briars back to your property pins.",
        "sub": "100% mechanical brush and thicket cutting across Gastonia — fences, survey stakes, and shade trees spotted before a blade turns.",
    },
    "callout_title": "Tired of looking at a wall of briars?",
    "callout_text": (
        "Tell us where the overgrowth is in Gastonia. We will walk the lot with you and give you "
        "a straight written price to knock it down cleanly."
    ),
    "other_eyebrow": "ALL SERVICES IN GASTONIA",
    "other_h2": "Other Services We Provide in Gastonia",
    "other_intro": (
        "Browse our specialized brush clearing sub-services in Gastonia, NC below, or explore our Land Clearing "
        "and Forestry Mulching silos."
    ),
    "why_eyebrow": "WHY GASTONIA OWNERS CALL US FOR BRUSH REMOVAL",
    "why_h2": "Why Choose Us for Brush Clearing in Gastonia",
    "reasons": [
        (
            "Careful Around Fences & Pins",
            "We walk the line first to spot wire fencing, survey irons, septic risers, and cleanouts before the cutter head ever touches the brush.",
        ),
        (
            "No Brush Piles Left to Rot",
            "Instead of shoving briars into a massive heap at the back of your yard, we shred the material into a flat, tidy mulch layer.",
        ),
        (
            "100% Mechanical — Safe for Pets & Wells",
            "Because we never spray herbicides or chemicals, you do not have to worry about runoff into your well, creek, pasture, or backyard.",
        ),
        (
            "Small Lots & Tight Edges Welcome",
            "You do not need twenty acres to get our attention. Quarter-acre backyards, fence rows, and pond banks in Gastonia are core jobs for us.",
        ),
        (
            "No Pre-Cleared Gate Path Needed",
            "Even if the briars have grown completely across the entrance, our tracked machines cut their own path onto the lot.",
        ),
        (
            "Direct Owner Communication",
            "You deal straight with the operator from the first phone call at (704) 397-3652 through the final walk-through.",
        ),
    ],
    "why_copy": (
        "Letting an overgrown lot or fence line sit another summer only makes the saplings thicker and the job harder. "
        "In a single day of mechanical brush clearing, we can turn an impassable Gastonia thicket back into clean, usable ground you can maintain with a regular mower."
    ),
    "faq_eyebrow": "BRUSH CLEARING Q&A",
    "faq_h2": "Gastonia Brush Clearing FAQs",
    "faqs": [
        (
            "How much does brush clearing cost in Gastonia, NC?",
            "For full-acreage brush clearing and mulching in Gastonia, our planning range is $2,000 - $8,000 per acre depending on thickness, slope, rocks, and any larger trees. Smaller residential backyards, vacant lots, fence lines, and pond banks are priced by the job after a free on-site walk-through.",
        ),
        (
            "Do you haul brush away or mulch it on site?",
            "On most brush clearing jobs, we mulch the briars, saplings, and limbs right in place so you do not pay for dump trucks and landfill fees, and the shredded wood protects your red clay soil. If larger trees 8 inches and wider need to be removed, we can bring an excavator and haul those logs off.",
        ),
        (
            "Can you clear brush along an existing fence without tearing the fence down?",
            "Yes. We walk the fence line with you first to see where the wire or boards are, clear parallel to the fence with controlled passes, and leave a clean buffer strip you can maintain.",
        ),
        (
            "Do you offer kudzu or invasive species eradication or chemical spraying?",
            "No. We do not offer invasive species or kudzu removal programs, and we never apply herbicides or chemical treatments. Our work is strictly 100% mechanical cutting and mulching.",
        ),
        (
            "What is the difference between brush clearing and bush hogging?",
            "Bush hogging uses a heavy rotary mower for tall grass, weeds, and light one-to-two-inch sprouts in open fields and pastures. Brush clearing and forestry mulching handle heavier woody thickets, dense saplings up to 8 inches, briar walls, and rough or tighter terrain where a tractor and bush hog cannot go.",
        ),
        (
            "Can you clear overgrown retention ponds for HOAs and commercial buildings in Gastonia?",
            "Yes. We regularly clear woody saplings, briars, and heavy brush off dry detention basins, dam slopes, and outlet access areas in Gastonia so properties pass stormwater inspections.",
        ),
        (
            "Will your equipment tear up my front yard to reach the back?",
            "We run compact, low-ground-pressure rubber-tracked machines, plan the cleanest access route during our walk-through, and never work on saturated red clay after a heavy rain.",
        ),
        (
            "Can I mow the area with a regular lawn mower after you finish?",
            "Once we mulch heavy brush down to ground level and the shredded layer settles, most owners maintain the area with a heavy-duty mower or periodic bush hogging so woody saplings never get a foothold again.",
        ),
        (
            "How quickly can you come look at an overgrown lot in Gastonia?",
            "Call (704) 397-3652 or submit the form on this page. We can typically walk your Gastonia lot within a few days and give you a written price on the spot.",
        ),
    ],
    "cta_h2": "Ready to clear out the overgrowth on your Gastonia lot?",
    "cta_sub": "Call (704) 397-3652 to talk directly with the operator or send the form for a free on-site estimate.",
}


def run():
    for d in (FORESTRY_PILLAR_DATA, BRUSH_PILLAR_DATA):
        html = lib.render_service_page(d)
        out = lib.write_page(d["slug"], html)
        print(f"Built {out}")
    lib.sync_sitemap()


if __name__ == "__main__":
    run()
