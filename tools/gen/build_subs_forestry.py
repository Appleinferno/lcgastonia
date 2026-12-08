"""Phase 3 builder (Forestry Mulching Sub-Service Pillars x3):
- /underbrush-clearing-gastonia-nc/ (Underbrush Clearing)
- /pasture-clearing-gastonia-nc/ (Pasture & Field Reclamation)
- /trail-cutting-gastonia-nc/ (Trail Cutting)
"""
from . import config as cfg
from . import lib

UNDERBRUSH_CLEARING_DATA = {
    "slug": "underbrush-clearing-gastonia-nc",
    "service_name": "Underbrush Clearing",
    "city": "Gastonia",
    "city_slug": "gastonia-nc",
    "silo_key": "forestry",
    "form_option": "Forestry Mulching",
    "title": "Underbrush Clearing in Gastonia, NC | Wooded Lots & Understory Mulching",
    "meta_desc": (
        "Underbrush clearing & understory forestry mulching beneath mature trees in Gastonia, NC. "
        "Keep your oaks, lose the brush. Free estimates: (704) 397-3652."
    ),
    "og_image": "before-land-clearing",
    "hero_image": "before-land-clearing",
    "breadcrumbs": [
        ("Home", ""),
        ("Forestry Mulching in Gastonia, NC", "forestry-mulching-gastonia-nc"),
        ("Underbrush Clearing in Gastonia, NC", "underbrush-clearing-gastonia-nc"),
    ],
    "eyebrow": "UNDERSTORY MULCHING BENEATH MATURE CANOPIES",
    "h1": "Underbrush Clearing in Gastonia, NC",
    "hero_lead": [
        "Most wooded lots in Gastonia have great mature white oaks, red oaks, hickories, and pines overhead — you just cannot see or walk between them because the understory is choked with sweetgum saplings, Chinese privet, American holly, and greenbrier. Underbrush clearing uses a compact tracked forestry mulcher to grind out that tangled mid-story beneath your tree canopy while leaving every keeper hardwood untouched.",
        "From half-acre wooded backyards in Gardner Park, Robinwood, and off New Hope Road to multi-acre hardwood stands near Crowders Creek and the South Fork Catawba River, we walk the woods with you first, flag what stays, and turn an impenetrable thicket into an open, park-like forest floor.",
    ],
    "hero_checks": [
        "Clears beneath your tree canopy without harming mature oaks",
        "Zero burn piles, zero haul-off trucks, zero bare mud",
        "Low-ground-pressure rubber tracks protect feeder roots",
        "100% mechanical understory mulching — no chemicals",
    ],
    "form_title": "Get a Free Underbrush Clearing Estimate",
    "form_sub": "Tell us about your wooded lot or backyard in Gastonia. The operator will walk the canopy with you and give you a firm written price.",
    "notes_label": "Describe the wooded area & underbrush",
    "notes_ph": "Wooded backyard, acreage under mature oaks, privet/sweetgum thickness, approximate size...",
    "trust_fourth": ("Park-Like Canopy Finish", "Understory gone, mature shade trees kept healthy"),
    "process_eyebrow": "HOW UNDERBRUSH MULCHING WORKS",
    "process_h2": "What Our Underbrush Clearing Process Is",
    "process_intro": (
        "Working underneath a living hardwood canopy requires a lighter touch and better visibility than open-field clearing. "
        "Here is how we clear underbrush in Gastonia."
    ),
    "steps": [
        (
            "Walk the Woods & Flag Keeper Trees",
            "We walk beneath the canopy with you in Gastonia to tie ribbon on any young dogwoods, redbuds, oaks, or ferny creek banks you want spared while identifying the scrub growth to mulch.",
        ),
        (
            "Straight Written Price",
            "You get one firm written quote covering the exact wooded zone to be mulched and any deadfall or 8-inch-plus cull trees that need separate handling.",
        ),
        (
            "Selective Understory Mulching",
            "Our compact tracked mulcher weaves between your mature tree trunks, grinding saplings, privet, and briars under 8 inches into a clean mulch carpet without scraping bark or compacting root flares.",
        ),
        (
            "Final Canopy Walk-Through",
            "We walk the opened woods with you so you can check the sightlines from your house or porch all the way to the back boundary pins.",
        ),
    ],
    "process_after": (
        "On most wooded residential lots in Gastonia, one day of selective underbrush mulching opens up views and yard space "
        "you have not been able to see in ten or twenty years."
    ),
    "areas_eyebrow": "GASTON COUNTY UNDERBRUSH CLEARING",
    "areas_h2": "Where We Serve",
    "areas_intro": (
        "Return to our main Gastonia forestry mulching guide or explore underbrush clearing across surrounding Gaston County towns."
    ),
    "where_we_serve_cards": lib.sub_pillar_wws_cards("forestry", "underbrush-clearing", "Underbrush Clearing"),
    "depth_eyebrow": "UNDERSTORY CLEARING FIELD GUIDE",
    "depth_h2": "Opening Up Wooded Lots in Gastonia While Protecting Mature Hardwoods",
    "depth_prose_html": """            <h3>Underbrush Clearing vs. Open-Ground Brush Clearing</h3>
            <p>In Piedmont North Carolina, people use the word &ldquo;brush&rdquo; for two very different property problems. Open-ground brush clearing deals with sun-baked briar patches, overgrown fields, and ditch banks where there are no big trees overhead. <strong>Underbrush clearing</strong> is specifically about the shaded understory <em>beneath</em> an existing forest canopy: the five-to-twenty-foot-tall layer of shade-tolerant sweetgum poles, privet, scrub pine, wild cherry, and tangled smilax that fills the space between the ground and the crowns of your mature trees.</p>
            <p>When that mid-story closes in on a wooded lot in Gastonia &mdash; whether off Garrison Boulevard, Union Road, or Robinson Road &mdash; air stops moving through the woods, mosquitoes and ticks multiply in the damp shade, dead limbs hang up in the vines, and you cannot see fifty feet behind your back deck. Clearing that understory mechanically lets sunlight and breeze filter through the big oaks while keeping the high shade canopy that cools your yard in July.</p>

            <h3>How We Protect Shallow Hardwood Roots in Piedmont Red Clay</h3>
            <p>Why not hire a bulldozer or backhoe to push the underbrush out from under your trees? Because in Gaston County&rsquo;s dense Cecil red clay, mature white oaks, northern red oaks, tulip poplars, and beech trees spread their fine feeder roots right near the surface across the entire drip line. A dozer blade or root rake gouging six inches into the forest floor severs those feeder roots and peels bark off the root flares. Often the big oaks look fine that summer, then die back from the top down two or three years later.</p>
            <p>Our tracked forestry mulcher works above the soil horizon. Mounted on wide rubber tracks with low ground pressure, the machine cuts saplings off flush with the forest floor and lays down a protective cushion of shredded wood chips as it moves. The native leaf litter, topsoil, and tree roots stay intact in the ground, and we maintain a careful buffer around the base of every keeper trunk so the cutter drum never nicks the bark.</p>

            <h3>What Gets Mulched &mdash; and How We Handle Trees 8 Inches and Wider</h3>
            <p>During an underbrush clearing job in Gastonia, our mulching head targets everything under 8 inches in diameter that does not belong in a healthy park-like woodland: dense Chinese privet thickets along creek bottoms, spindly sweetgum and red maple sprouts, volunteer loblolly pines crowding hardwood crowns, thorny greenbrier curtains, and rotting storm deadfall on the ground.</p>
            <p><strong>Trees 8 inches in diameter and wider get a different approach.</strong> In most understory jobs, your 8-inch-plus oaks, hickories, and mature pines are the exact canopy trees we are saving and working around. If there are leaning, dead, or unwanted cull trees 8 inches and wider that you also want removed, we bring in an excavator to take those trees down selectively and haul the logs out rather than trying to grind large trunks with a mulcher.</p>

            <h3>Slope Stability, Creek Buffers &amp; Burn Rules in Wooded Neighborhoods (Confirm Locally)</h3>
            <p>Wooded lots in Gastonia frequently slope down toward neighborhood creeks, ravines, or the South Fork Catawba River. Always confirm any local rules for your parcel with the city or county before work starts:</p>
            <ul>
              <li><strong>Zero Bare Dirt on Wooded Slopes:</strong> Because underbrush mulching leaves tree roots alive in the clay and covers the forest floor with coarse shredded wood, rainwater soaks in rather than cutting erosion gullies. For parcels over one acre, always confirm whether your planned work triggers any <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a> or local <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a> / <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a> erosion permits.</li>
              <li><strong>Riparian Stream &amp; Lake Buffers:</strong> Many Gastonia backyards back up to tributaries of Duharts Creek, Catawba Creek, Crowders Creek, or the South Fork. Regulated riparian buffers and <a href="https://www.duke-energy.com/community/lakes/services" target="_blank" rel="noopener">Duke Energy Lake Services</a> shoreline zones restrict vegetation removal near water &mdash; we stop at your required buffer line.</li>
              <li><strong>No Smoke Under the Canopy:</strong> Piling and burning brush underneath living oak trees scorches overhanging limbs and violates city open-burning restrictions. Forestry mulching turns the brush into beneficial mulch on the spot with zero fire risk.</li>
              <li><strong>Underground Lines:</strong> If your job includes any stump grinding or ground disturbance near easements, call <a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a> beforehand.</li>
            </ul>

            <h3>What Is Included &mdash; and What We Do Not Do</h3>
            <p>Every underbrush clearing price includes walking the woods with you to flag keeper trees, mobilizing our tracked mulcher (we cut our own path in &mdash; no pre-cleared lane needed), 100% mechanical understory mulching to ground level, and a final walk-through.</p>
            <p>We do not perform finish grading, lawn seeding, or excavation; we do not offer invasive species or kudzu eradication guarantees; and we never spray herbicides or chemicals around your trees. Everything is 100% mechanical cutting and mulching.</p>""",
    "figures": [
        (
            "forestry-mulcher-active",
            "Compact tracked forestry mulcher clearing dense underbrush beneath mature oaks in Gastonia, NC",
            "FIELD PHOTO · Selective understory mulching between mature hardwood trunks.",
        ),
        (
            "after-land-clearing",
            "Open park-like forest floor in Gaston County after underbrush mulching",
            "FIELD PHOTO · Sightlines opened through the woods while the high shade canopy stays intact.",
        ),
    ],
    "callout_title": "Want to see through your Gastonia woods again?",
    "callout_text": (
        "Let us walk your wooded backyard or acreage with you. We will flag the trees you love "
        "and give you a firm written price to mulch out everything crowding them."
    ),
    "why_eyebrow": "WHY WOODED LOT OWNERS CALL US",
    "why_h2": "Why Choose Us for Underbrush Clearing in Gastonia",
    "reasons": [
        (
            "Canopy & Root-Zone First",
            "Our whole approach is built around protecting the bark and shallow feeder roots of the mature oaks and hickories you want to keep.",
        ),
        (
            "We Cut Our Own Entry Path",
            "Even if the woods line behind your house is a solid wall of privet and briars, our tracked machine works its own way in.",
        ),
        (
            "Instant Park-Like Look",
            "Instead of torn-up mud and brush piles, you get a clean carpet of shredded mulch you can walk across the same afternoon.",
        ),
        (
            "Owner Running the Controls",
            "The person who walks the woods and flags the dogwoods with you is the operator in the cab making every cut.",
        ),
    ],
    "why_copy": (
        "Opening up the understory beneath mature trees is one of the fastest ways to make a wooded Gastonia property feel twice as big. "
        "You get the breeze, the view, and the walkable ground without losing the shade canopy that took fifty years to grow."
    ),
    "faq_eyebrow": "UNDERBRUSH CLEARING Q&A",
    "faq_h2": "Gastonia Underbrush Clearing FAQs",
    "faqs": [
        (
            "How much does underbrush clearing cost in Gastonia, NC?",
            "Full-acreage underbrush mulching in Gaston County typically ranges from $2,000 - $8,000 per acre depending on sapling density, slope, surface rock, and how tight the mature tree spacing is. Smaller wooded backyards and half-acre lots are priced as a flat job after a free on-site walk-through.",
        ),
        (
            "Will clearing the underbrush hurt my big oak and hickory trees?",
            "No — when done properly with a low-ground-pressure tracked forestry mulcher, removing competing saplings and vines actually helps mature hardwoods by reducing competition for water and nutrients while leaving their shallow feeder roots undisturbed in the soil.",
        ),
        (
            "What is the largest sapling you mulch during underbrush clearing?",
            "We mulch brush, thickets, and saplings under 8 inches in diameter. Trees 8 inches and wider are typically the canopy trees you are keeping; if you have dead or unwanted 8-inch-plus trees that need to come down, we use an excavator and haul them off.",
        ),
        (
            "Are the little stumps sharp after forestry mulching?",
            "Our rotary drum head grinds saplings down flush with the ground surface and shreds the tops so you can comfortably walk or drive a utility vehicle through the woods right after we finish.",
        ),
        (
            "Do you haul the mulched underbrush away?",
            "No haul-off is needed. The underbrush is shredded into a natural wood-mulch layer that stays on the forest floor, suppresses weeds, prevents red-clay erosion on slopes, and feeds the soil as it breaks down.",
        ),
        (
            "How do I keep the underbrush from growing back in a few years?",
            "Keeping your mature tree canopy intact blocks much of the sunlight that fuels fast briar regrowth. Many Gastonia homeowners either walk the opened woods once or twice a year with a heavy brush cutter or have us run a quick maintenance pass every few years.",
        ),
        (
            "Do you use chemical sprays on privet or briars under my trees?",
            "Never. Herbicides applied in a wooded yard can damage the root systems of neighboring hardwood trees and wash into creeks. All of our underbrush clearing is 100% mechanical.",
        ),
        (
            "What is the best season for underbrush clearing in Gastonia?",
            "We clear underbrush year-round in Gaston County. Fall and winter offer the longest visibility through the woods with leaves down, while spring and summer let you see the exact canopy shade line immediately.",
        ),
    ],
    "cta_h2": "Ready to open up the woods on your Gastonia property?",
    "cta_sub": "Call (704) 397-3652 or submit the form above for a free on-site underbrush clearing walk-through.",
}

PASTURE_CLEARING_DATA = {
    "slug": "pasture-clearing-gastonia-nc",
    "service_name": "Pasture & Field Reclamation",
    "city": "Gastonia",
    "city_slug": "gastonia-nc",
    "silo_key": "forestry",
    "form_option": "Forestry Mulching",
    "title": "Field Clearing Gastonia NC | Pasture Reclamation & Mulching",
    "meta_desc": (
        "Field clearing & pasture reclamation in Gastonia and Gaston County, NC. "
        "Fair rates on flat pastures without losing topsoil. Free estimates: (704) 397-3652."
    ),
    "og_image": "ctl-mulcher-mountain-clearing",
    "hero_image": "ctl-mulcher-mountain-clearing",
    "breadcrumbs": [
        ("Home", ""),
        ("Forestry Mulching in Gastonia, NC", "forestry-mulching-gastonia-nc"),
        ("Pasture & Field Reclamation in Gastonia, NC", "pasture-clearing-gastonia-nc"),
    ],
    "eyebrow": "OVERGROWN PASTURES, PADDOCKS & OLD FARM FIELDS",
    "h1": "Field Clearing Gastonia NC",
    "hero_lead": [
        "We actually cut our teeth on pasture and field clearing around Gastonia and Gaston County, North Carolina. Over the years we have reclaimed plenty of overgrown fields from Chapel Grove and Crowders Creek out toward Dallas, Pasour Mountain, and Bessemer City.",
        "When volunteer pines, sweetgum saplings, cedar, and briars get too thick for a tractor and bush hog, our compact track loader and CAT forestry mulcher clears the land cleanly while keeping your good topsoil right where it belongs. Especially on flatter or gently rolling pastures, we can offer a very fair rate — call Josh for a free on-site walk-through and quote.",
    ],
    "hero_checks": [
        "We cut our teeth on pastures — fair rates on flat fields",
        "Your good topsoil stays on the land, never pushed into piles",
        "Faster and flatter finish than standard bush hogging",
        "Josh walks the field with you for a straight written quote",
    ],
    "form_title": "Get a Free Field & Pasture Clearing Quote",
    "form_sub": "Tell us about your pasture or old field in Gastonia or Gaston County. Josh will walk the land with you and give you a fair written quote.",
    "notes_label": "Tell us about the field or pasture",
    "notes_ph": "Approx. acres, flat or hilly, years since last mowed, fence lines, how you want to use the land...",
    "trust_fourth": ("Fair Rates on Pastures", "We cut our teeth on Gaston County fields"),
    "process_eyebrow": "HOW FIELD & PASTURE CLEARING WORKS",
    "process_h2": "What Our Field & Pasture Clearing Process Is",
    "process_intro": (
        "Taking back an overgrown Gaston County field does not have to be complicated. "
        "Here is how we get your land open and usable again."
    ),
    "steps": [
        (
            "Walk the Field With Josh",
            "Josh meets you on site wherever works best for you (a quick photo beforehand helps, though it is never required). Together you check old fence wire, creek crossings, and shade trees you want to keep.",
        ),
        (
            "Fair Written Quote",
            "You get a clear written quote for your field clearing services. Flat and gently rolling pastures are right in our wheelhouse, and we price any 8-inch-plus trees or stumps separately if needed.",
        ),
        (
            "CAT Forestry Mulching & Edge Push-Back",
            "Our compact track loader and CAT forestry mulcher grinds volunteer pines, sweetgum, cedars, and briars down flat and pushes the encroaching wood line back to your fence.",
        ),
        (
            "Final Field Walk-Through",
            "We walk the open field with you when we finish so you can see the clean, flat ground and plan your follow-up mowing, seeding, or fencing.",
        ),
    ],
    "process_after": (
        "Once we mulch the woody saplings and briars down flat to the dirt, "
        "you can easily keep the field open with normal tractor mowing."
    ),
    "areas_eyebrow": "GASTON COUNTY PASTURE RECLAMATION",
    "areas_h2": "Where We Serve",
    "areas_intro": (
        "View our main Gastonia forestry mulching guide or explore pasture and field reclamation in neighboring Gaston County towns."
    ),
    "where_we_serve_cards": lib.sub_pillar_wws_cards("forestry", "pasture-clearing", "Pasture & Field Reclamation"),
    "depth_eyebrow": "GASTON COUNTY FIELD & PASTURE CLEARING GUIDE",
    "depth_h2": "Fair Rates & Clean Results for Overgrown Pastures Around Gastonia",
    "depth_prose_html": """            <h3>Why Pastures Are Right in Our Wheelhouse</h3>
            <p>If a pasture in North Carolina goes three to five years without mowing, the woods move in fast. Volunteer pines and sweetgums sprout in the grass, cedars pop up along every fence post, and briars crawl over the wire. Before long, the saplings are three to six inches thick and too heavy for a regular farm tractor and bush hog.</p>
            <p>Pasture clearing is actually where we cut our teeth. We have cleared a lot of fields across Gastonia and Gaston County over the years. If your field is flat or gently rolling, our compact track loader and CAT forestry mulcher moves through it quickly &mdash; which means we can give you a very fair quote. You do not need a bulldozer scraping off your dark topsoil and leaving bare red clay behind.</p>

            <h3>Why Forestry Mulching Saves Your Field &amp; Topsoil</h3>
            <p>Our field clearing services work from the top down so your soil stays intact. The CAT forestry mulcher cuts and grinds standing pines, sweetgum, cedars, and thick brush right in place. It leaves the site flatter and cleaner than bush hogging, and spreads fine wood mulch across the dirt to help stop erosion during hard summer rains.</p>
            <p>Every bit of your good topsoil stays right on the land. As the wood mulch breaks down, it feeds the ground instead of robbing it. If you have big shade oaks standing in the pasture, we mulch right around them so your cattle, horses, or family keep their shade.</p>

            <h3>When to Mulch Flush vs. Removing Trees and Stumps</h3>
            <p>How you plan to use the land determines the best way to clear it &mdash; and saves you money:</p>
            <ul>
              <li><span class="ui-strong">Open Meadows, Grazing &amp; Routine Mowing:</span> If you want open views, a clean field, or grazing ground you will maintain with a bush hog, mulching brush and saplings under 8 inches flush to the ground is the fastest, most affordable choice.</li>
              <li><span class="ui-strong">Plowing, Riding Rings &amp; Heavy Timber:</span> If you plan to plow deep into the dirt, build a riding ring, or need larger <strong>trees 8 inches and wider</strong> and stumps pulled out completely, we bring in an excavator to remove the heavy timber and root balls and haul them off site.</li>
            </ul>

            <h3>Pushing Back Overgrown Fence Rows &amp; Tree Lines</h3>
            <p>Even on active Gaston County farms, the woods slowly creep twenty or thirty feet into the pasture edge. Low limbs shade out the grass and briars bury the wire where a tractor cannot reach. We run our tracked mulcher cleanly along your perimeter to push the brush back, open old fence rows, and give you room to fix posts and string tight wire.</p>

            <h3>Creeks, Farm Ponds &amp; Local Rules (Confirm Locally)</h3>
            <p>Rural fields around Gastonia often have spring heads, farm ponds, or creeks running toward the South Fork Catawba River or Crowders Creek. Always check local rules with the city or county before clearing work begins:</p>
            <ul>
              <li><span class="ui-strong">Stream Buffers:</span> Year-round creeks in the Catawba basin have buffer rules under <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a>. Leaving a green strip along creeks keeps red-clay mud out of the water.</li>
              <li><span class="ui-strong">One-Acre Clearing Rules:</span> If your site work involves bare-dirt stump digging over one acre, check with <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a> or the <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a> on whether an erosion plan or farm exemption applies.</li>
              <li><span class="ui-strong">No Open Burning Near Barns:</span> Mulching skips the fire risk and <a href="https://www.ncforestservice.gov/" target="_blank" rel="noopener">NC Forest Service</a> burn permits that come with burning big brush piles near dry fields and barns.</li>
              <li><span class="ui-strong">Call NC 811 First:</span> Always call <a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a> before pulling old posts or digging stumps near road lines or buried farm water and power lines.</li>
            </ul>

            <h3>What Is Included in Your Field Clearing Quote</h3>
            <p>Every field clearing quote includes Josh walking the land with you to spot old wire and hazards, bringing our compact track loader on site, <strong>100% mechanical cutting and mulching</strong> down to ground level, and a final walk-through together. If we are teaming up with local contractors or clearing bigger acreage, we work closely with you to protect the land while clearing out what needs to go.</p>
            <p>We keep our scope honest: we do not perform finish grading, plowing, seeding, or fence building; we do not offer kudzu or invasive species spray programs; and we never use herbicides or pasture chemicals. Everything we do is clean, mechanical clearing.</p>""",
    "figures": [
        (
            "forestry-mulcher-active",
            "Tracked forestry mulcher reclaiming an overgrown Gaston County pasture from pine and sweetgum saplings",
            "FIELD PHOTO · Reclaiming an overgrown field without scraping away the topsoil.",
        ),
        (
            "after-land-clearing",
            "Opened field edge and pasture perimeter in Gastonia after mechanical mulching",
            "FIELD PHOTO · Encroaching tree line pushed back to restore usable acreage.",
        ),
    ],
    "callout_title": "Ready to take back an overgrown pasture?",
    "callout_text": (
        "Let us walk your field in Gastonia or Gaston County. We will check the sapling size and fence lines "
        "with you and give you a straight written price."
    ),
    "why_eyebrow": "WHY FARM & ACREAGE OWNERS CALL US",
    "why_h2": "Why Choose Us for Pasture Reclamation in Gastonia",
    "reasons": [
        (
            "Your Topsoil Stays Put",
            "Unlike bulldozing, forestry mulching leaves your fertile top horizon on the field instead of shoving it into dirt-filled brush piles.",
        ),
        (
            "Safe for Wells, Creeks & Livestock",
            "We use 100% mechanical cutting and mulching — zero chemical herbicides near your livestock waterers, farm pond, or pasture grass.",
        ),
        (
            "Hidden Wire & Hazard Walk First",
            "We walk old fields carefully with you before starting to locate forgotten barbwire, T-posts, well casings, and creek banks.",
        ),
        (
            "Shade Oaks Preserved",
            "We mulch cleanly around the big pasture oaks and hickories you want to keep for shade while clearing out the scrub.",
        ),
    ],
    "why_copy": (
        "Every year an old Gaston County field sits unmowed, the pines and sweetgums add another inch of trunk diameter. "
        "Reclaiming it now with a high-flow tracked mulcher puts the land back under your tractor mower before those saplings turn into mature timber."
    ),
    "faq_eyebrow": "PASTURE RECLAMATION Q&A",
    "faq_h2": "Gastonia Pasture & Field Reclamation FAQs",
    "faqs": [
        (
            "How much does pasture reclamation cost per acre in Gastonia, NC?",
            "Our planning range for full-acreage pasture reclamation in Gaston County is $2,000 - $8,000 per acre depending on how thick the saplings and briars are, whether trees 8 inches and wider need excavator removal, and the slope of the field. We give a firm written quote after walking the pasture with you.",
        ),
        (
            "When does an overgrown field need forestry mulching instead of bush hogging?",
            "If the field is mostly tall grass, broomstraw, briars, and one-inch sprouts, our heavy bush hogging service can handle it. Once sweetgum, pine, and cedar saplings reach 2 to 7 inches thick, a tractor bush hog will break down — and forestry mulching is the right tool.",
        ),
        (
            "Can horses or cattle go on a pasture after forestry mulching?",
            "For horses and hoofed livestock, it is important to match the method to the use: forestry mulching leaves a layer of shredded wood and flush-cut sapling bases that decompose over time, whereas high-traffic horse paddocks or riding areas may need larger stumps dug out and the ground seeded first. We will walk through both options on site.",
        ),
        (
            "Will the wood mulch prevent grass from growing back in my field?",
            "When saplings are scattered to moderately dense, the shredded mulch layer is thin enough that native grass and broadcast seed come right up through it as it breaks down. In spots where pine thickets were solid, a heavier mulch layer decomposes over a season or two while holding the red clay on slopes.",
        ),
        (
            "What do you do with large trees 8 inches and wider out in the field?",
            "Trees 8 inches and wider are either left standing as shade trees for your pasture or, if you want them gone, removed with an excavator (including the root ball) and hauled off.",
        ),
        (
            "Can you clear along old farm fences buried in briars?",
            "Yes. We can mulch right alongside old fence rows so you can pull out the rusted wire and set new posts on a clean line.",
        ),
        (
            "Do you spray pasture herbicides to kill sweetgum sprouts?",
            "No. We never apply herbicides or chemicals. Keeping the reclaimed field bush-hogged two or three times a growing season naturally starves woody sprouts while grass fills in.",
        ),
        (
            "Do you clear around farm pond dams and spillways?",
            "Yes. Keeping sweetgum, willow, and pine saplings off earthen farm pond dams in Gaston County prevents deep roots from causing leaks in the dam embankment.",
        ),
    ],
    "cta_h2": "Ready to reclaim your overgrown field in Gastonia?",
    "cta_sub": "Call (704) 397-3652 or submit the form above to schedule a free on-site pasture walk-through.",
}

TRAIL_CUTTING_DATA = {
    "slug": "trail-cutting-gastonia-nc",
    "service_name": "Trail Cutting",
    "city": "Gastonia",
    "city_slug": "gastonia-nc",
    "silo_key": "forestry",
    "form_option": "Forestry Mulching",
    "title": "Trail Clearing Gastonia NC | Walking, ATV & Woods Trails",
    "meta_desc": (
        "Woodland trail clearing & ATV/walking path mulching in Gastonia and Gaston County, NC. "
        "Smooth, mulched trails with zero haul-off. Free estimates: (704) 397-3652."
    ),
    "og_image": "forestry-mulcher-active",
    "hero_image": "forestry-mulcher-active",
    "breadcrumbs": [
        ("Home", ""),
        ("Forestry Mulching in Gastonia, NC", "forestry-mulching-gastonia-nc"),
        ("Trail Cutting in Gastonia, NC", "trail-cutting-gastonia-nc"),
    ],
    "eyebrow": "WALKING PATHS, ATV/UTV TRAILS & PERIMETER LOOPS",
    "h1": "Trail Clearing Gastonia NC",
    "hero_lead": [
        "Most folks who own wooded land in Gastonia or Gaston County, North Carolina want to keep their forest and their big trees — they just want to walk it, ride it, camp on it, or invite family out to enjoy it. Our compact track loader and CAT forestry mulcher cuts clean, smooth trails right through thick brush and saplings without tearing up the woods.",
        "As our mulcher moves forward, it grinds brush and small trees right into the trail bed. You get a soft layer of wood mulch that helps keep red clay mud off your boots and tires. Because trail cost depends a lot on how thick the woods are, Josh comes out to walk the route with you first and gives you a straight written quote.",
    ],
    "hero_checks": [
        "4 to 12+ foot wide trails for walking, camping, ATVs & horses",
        "Fresh wood mulch keeps red clay mud off boots and tires",
        "Curves cleanly around your big oaks, rock ledges & creeks",
        "Josh walks the route with you for a straight written quote",
    ],
    "form_title": "Get a Free Trail Clearing Quote",
    "form_sub": "Tell us about your woods in Gastonia and the kind of trail you want. Josh will meet you on site to walk it.",
    "notes_label": "What kind of trails do you want to open?",
    "notes_ph": "Walking paths, camp spot access, UTV/side-by-side trail, creek path, approximate acreage...",
    "trust_fourth": ("Mulch-Carpeted Trail Bed", "Walk or ride your trail the same afternoon"),
    "process_eyebrow": "HOW WOODLAND TRAIL CLEARING WORKS",
    "process_h2": "What Our Trail Clearing Process Is",
    "process_intro": (
        "Trail clearing cost varies a lot based on how thick the woods and brush are. "
        "Here is how Josh and our crew lay out and cut a great trail with you."
    ),
    "steps": [
        (
            "Walk & Flag the Route With Josh",
            "Josh meets you on your Gastonia land wherever you choose (a quick photo beforehand helps, never required). Together you flag a path that hits the spots you love — big oaks, creek bends, or camp clearings.",
        ),
        (
            "Written Quote Based on Your Woods",
            "Because thick brush and steep hills take more work than open woods, Josh gives you a clear written quote based on your exact trail length, width, and timber density.",
        ),
        (
            "One-Pass CAT Forestry Mulching",
            "Our compact track loader and CAT forestry mulcher follows your ribbon, grinding saplings under 8 inches, brush, and downed limbs flush into a smooth mulch bed.",
        ),
        (
            "Walk or Ride the Finished Loop",
            "We walk or ride the new trail with you before we load up so you can check every turn and make sure it feels right.",
        ),
    ],
    "process_after": (
        "Most residential and small-acreage trail clearing jobs in Gastonia wrap up in just one to two days."
    ),
    "areas_eyebrow": "GASTON COUNTY TRAIL CUTTING",
    "areas_h2": "Where We Serve",
    "areas_intro": (
        "Return to our main Gastonia forestry mulching page or explore woodland trail cutting across nearby Gaston County towns."
    ),
    "where_we_serve_cards": lib.sub_pillar_wws_cards("forestry", "trail-cutting", "Trail Cutting"),
    "depth_eyebrow": "GASTONIA TRAIL CLEARING FIELD GUIDE",
    "depth_h2": "Opening Smooth, Mulched Woods Trails Across Gaston County",
    "depth_prose_html": """            <h3>Why Forestry Mulching Is the Best Way to Clear a Woods Trail</h3>
            <p>Cut a trail through Gaston County woods with a chainsaw and you end up dragging brush into ugly walls on both sides, leaving hundreds of sharp stubs sticking out of the leaves. Push a trail with a bulldozer and you scrape a bare dirt trench that turns into a muddy creek every time it rains.</p>
            <p>Our compact track loader and CAT forestry mulcher solves both problems in one pass. As we move along your flagged path, the mulcher handles all the brush removal right at ground level and spreads wood chips across the trail. Instead of bare mud, your trail stays level with the forest floor and feels solid under boots, paws, and tires the very same day.</p>

            <h3>Picking the Right Trail Width for How You Use Your Land</h3>
            <p>Before we start work on a wooded site in Gastonia &mdash; whether off Robinson Road, Union Road, New Hope Road, or out toward Crowders Mountain and Bessemer City &mdash; we help you pick the right width so your family can enjoy the land:</p>
            <ul>
              <li><span class="ui-strong">Walking, Camping &amp; Dog Paths (6 to 8 feet wide):</span> Cozy, shaded trails that wind naturally between your big oaks, beeches, and rock ledges down to the creek or a quiet camp spot.</li>
              <li><span class="ui-strong">ATV, Side-by-Side &amp; Golf Cart Trails (8 to 10 feet wide):</span> Wider turns, overhead limb clearance, and turnaround loops so you can haul firewood, gear, or family out to the back of your property.</li>
              <li><span class="ui-strong">Tractor &amp; Property Maintenance Lanes (12+ feet wide):</span> Wide perimeter trails that let you drive a tractor or mower through a couple of times a year to keep the path clean in minutes.</li>
            </ul>

            <h3>Routing Around Steep Hills, Creeks &amp; Big Trees</h3>
            <p>Land near the South Fork Catawba River, Crowders Creek, Catawba Creek, and Long Creek can get hilly fast. Cutting a trail straight up and down a steep red-clay hill invites rainwater to wash out wheel ruts. Whenever we can, we follow gentle slopes and higher ridge lines so your trail stays dry and firm year-round.</p>
            <p>Trail clearing also fits right with our 8-inch tree rule. Instead of paying for heavy tree removal on <strong>trees 8 inches in diameter and wider</strong>, we simply curve the trail around your mature oaks, hickories, and pines so those big trees become the best sights along the walk. If a fallen trunk blocks a narrow spot where the trail has to go, we clear that obstacle mechanically.</p>

            <h3>Stream Buffers, Property Lines &amp; Local Permits (Confirm Locally)</h3>
            <p>When laying out creekside or boundary trails in Gastonia, North Carolina, it is always smart to check local permit and buffer rules with the city or county first:</p>
            <ul>
              <li><span class="ui-strong">Creek &amp; Lake Buffers:</span> Walking trails down to a creek or cove are a favorite feature on Gaston County land, but year-round streams and Catawba River shorelines have buffer rules under <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a>, <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a>, <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a>, and <a href="https://www.duke-energy.com/community/lakes/services" target="_blank" rel="noopener">Duke Energy Lake Services</a>. Always check what permit or buffer rules apply near the water.</li>
              <li><span class="ui-strong">Respecting Neighbor Lines:</span> On perimeter trails, we stay cleanly inside your boundary pins so neither our tracks nor mulch cross onto your neighbor&rsquo;s site.</li>
              <li><span class="ui-strong">Underground Lines:</span> If your trail crosses a utility easement or involves any digging, call <a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a> first.</li>
            </ul>

            <h3>What Is Included in Your Trail Clearing Quote</h3>
            <p>Every trail clearing quote includes Josh walking and flagging the route with you, bringing our CAT forestry mulcher on site, <strong>100% mechanical brush removal and mulching</strong> along the path, and a final walk or ride together. Because every woods is different, walking the land first is the only way to give you an honest, fair price.</p>
            <p>We keep our scope plain: we do not build bridges, put in culverts, haul gravel, or run dozer grading; we do not offer kudzu or invasive species spray programs; and we never use herbicides. Everything is clean, mechanical mulching so you can enjoy your forest.</p>""",
    "figures": [
        (
            "ctl-mulcher-mountain-clearing",
            "Tracked forestry mulcher cutting a woodland trail across sloped Gaston County terrain",
            "FIELD PHOTO · Cutting a winding ATV and walking trail through thick Piedmont woods.",
        ),
        (
            "after-land-clearing",
            "Freshly mulched woodland path and sightline in Gaston County",
            "FIELD PHOTO · Shredded mulch trail bed ready for walking and UTV access the same day.",
        ),
    ],
    "callout_title": "Want to walk the back of your wooded property?",
    "callout_text": (
        "Let us walk your woods in Gastonia together. We will flag a trail loop that shows off the best parts "
        "of your land and give you a firm written price."
    ),
    "why_eyebrow": "WHY LANDOWNERS HIRE US FOR TRAILS",
    "why_h2": "Why Gastonia Acreage Owners Choose Us for Trail Cutting",
    "reasons": [
        (
            "Natural Contour Routing",
            "We don't just bull a straight line — we curve trails along ridge tops and contours so they look natural and shed rainwater.",
        ),
        (
            "No Sunken Mud Trenches",
            "Because we mulch above the soil instead of blading dirt, your trail stays high, dry, and covered in wood mulch.",
        ),
        (
            "No Pre-Cleared Entrance Needed",
            "Our tracked mulcher cuts right in from your backyard edge or road ditch to start the trail loop.",
        ),
        (
            "Sized to Your Mower for Easy Upkeep",
            "Tell us the width of your zero-turn mower or tractor bush hog, and we'll cut the trail wide enough so you can keep it mowed effortlessly.",
        ),
    ],
    "why_copy": (
        "A good trail network changes how you use your land every single weekend. Instead of staring at a wall of briars from the edge of the yard, "
        "you can walk the dog down to the creek, check your boundary pins, or ride the kids around the property."
    ),
    "faq_eyebrow": "TRAIL CUTTING Q&A",
    "faq_h2": "Gastonia Trail Cutting FAQs",
    "faqs": [
        (
            "How much does trail cutting cost in Gastonia, NC?",
            "While full-acreage forestry mulching runs $2,000 - $8,000 per acre, trail cutting uses only a fraction of an acre per thousand linear feet. We price trail cutting as a flat project quote after walking the route with you and checking sapling thickness, slope, and width.",
        ),
        (
            "How many feet of trail can you cut in a single day?",
            "In typical Gaston County pine and hardwood understory, our tracked forestry mulcher can usually cut between 1,000 and 3,000+ linear feet of 6-to-10-foot-wide trail in a single day, depending on brush density, downed logs, and terrain.",
        ),
        (
            "How wide can you cut an ATV, UTV, or horse trail?",
            "Our mulching head cuts a roughly 6-to-7-foot pass in one sweep, and we can easily make two overlapping passes for a 10-to-14-foot-wide side-by-side or tractor lane with plenty of overhead branch clearance.",
        ),
        (
            "What if my woods are too thick to walk and flag the trail ahead of time?",
            "That happens all the time. We can flag the general start and target landmarks with you (like a creek bend or back corner pin), and because the owner is operating the mulcher, we can pause after the first pass so you can walk behind the machine and pick the exact turns.",
        ),
        (
            "Are the mulched sapling stubs safe for ATV tires and dogs?",
            "Because a rotary forestry mulcher shreds saplings down to dirt level and shatters the woody fibers rather than leaving angled saw cuts, the resulting mulch mat is safe for walking, dogs, and UTV tires.",
        ),
        (
            "Do you cut down big oak trees when making a trail?",
            "No. For walking and UTV trails, we route the path around trees 8 inches and wider so your mature oaks, poplars, and hickories become scenic features along the trail.",
        ),
        (
            "How do I maintain a mulched trail so it does not grow back?",
            "If we cut the trail slightly wider than your riding mower, zero-turn, or tractor bush hog, mowing down the center two or three times a summer after the mulch settles will keep the trail clean indefinitely.",
        ),
        (
            "Can you cut trails for hunting access and shooting lanes in Gaston County?",
            "Yes. Late winter through summer is a popular time for rural landowners around Gastonia, Dallas, and Bessemer City to have us mulch quiet access trails to deer stands and open up shooting lanes.",
        ),
    ],
    "cta_h2": "Ready to cut trails through your Gastonia woods?",
    "cta_sub": "Call (704) 397-3652 or submit the form above to schedule a free on-site trail walk-through.",
}

FORESTRY_SUB_PAGES = [
    UNDERBRUSH_CLEARING_DATA,
    PASTURE_CLEARING_DATA,
    TRAIL_CUTTING_DATA,
]


def run():
    for d in FORESTRY_SUB_PAGES:
        html = lib.render_service_page(d)
        out = lib.write_page(d["slug"], html)
        print(f"Built {out}")
    lib.sync_sitemap()


if __name__ == "__main__":
    run()
