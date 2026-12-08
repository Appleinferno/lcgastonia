"""Phase 3 builder (Brush Clearing Sub-Service Pillars x2):
- /overgrown-lot-cleanup-gastonia-nc/ (Overgrown Lot Cleanup / Overgrown Lot Clear Out)
- /bush-hogging-gastonia-nc/ (Bush Hogging)
"""
from . import config as cfg
from . import lib

OVERGROWN_LOT_CLEANUP_DATA = {
    "slug": "overgrown-lot-cleanup-gastonia-nc",
    "service_name": "Overgrown Lot Cleanup",
    "city": "Gastonia",
    "city_slug": "gastonia-nc",
    "silo_key": "brush",
    "form_option": "Brush Clearing",
    "title": "Overgrown Lot Cleanup Gastonia NC | Brush & Property Cleanups",
    "meta_desc": (
        "Overgrown lot cleanup & property cleanups in Gastonia, NC. "
        "Fast CAT forestry mulching for thick brush & saplings. Free estimates: (704) 397-3652."
    ),
    "og_image": "before-land-clearing",
    "hero_image": "before-land-clearing",
    "breadcrumbs": [
        ("Home", ""),
        ("Brush Clearing in Gastonia, NC", "brush-clearing-gastonia-nc"),
        ("Overgrown Lot Cleanup in Gastonia, NC", "overgrown-lot-cleanup-gastonia-nc"),
    ],
    "eyebrow": "VACANT LOTS, NEGLECTED YARDS & OVERGROWN PARCELS",
    "h1": "Overgrown Lot Cleanup Gastonia NC",
    "hero_lead": [
        "When a lot or backyard in Gastonia, North Carolina sits untouched for a couple of summers, thick brush, volunteer saplings, and tangled vines take over fast. Most landowners are surprised by how much our compact track loader and CAT forestry mulcher can clear in a single day — faster, flatter, and cleaner than standard bush hogging.",
        "We listen closely to what you actually want done with your property and deliver clean, professional results. Josh comes out to walk the lot with you (a quick photo ahead of time helps, though it is never required), lets you call the shots on where to meet and what stays, and gives you a straight written quote.",
    ],
    "hero_checks": [
        "Clean, professional property cleanups in 1–2 days",
        "Faster and more thorough than standard bush hogging",
        "Josh walks your lot first to spot fences, meters & keeper trees",
        "100% mechanical cutting & mulching — no burn piles or chemicals",
    ],
    "form_title": "Get a Free Overgrown Lot Cleanup Estimate",
    "form_sub": "Tell us where your lot is in Gastonia. Josh will meet you on site and give you a straight written quote.",
    "notes_label": "Tell us about the overgrown lot",
    "notes_ph": "Vacant lot, overgrown backyard, brush along the fence, approximate lot size...",
    "trust_fourth": ("One-Day Lot Reset", "Most city lots cleared & walkable in a single day"),
    "process_eyebrow": "HOW OVERGROWN LOT CLEANUPS WORK",
    "process_h2": "What Our Overgrown Lot Cleanup Process Is",
    "process_intro": (
        "Overgrown lots often hide old wire fences, water meters, or rubble under the brush. "
        "Here is how we clear your property safely and cleanly."
    ),
    "steps": [
        (
            "Walk the Lot With Josh",
            "Josh meets you at your Gastonia property wherever works best for you. You can send a photo ahead of time if it helps us get our bearings, though it is never required. Together you spot fences, meters, and big trees you want to keep.",
        ),
        (
            "Straight Written Quote",
            "You get one clear written quote for your lot cleanup. If you also need trees 8 inches or wider taken out, we price that clearly up front too.",
        ),
        (
            "CAT Forestry Mulching & Brush Cutting",
            "Our compact track loader and CAT forestry mulcher cuts right in from the street or yard. It grinds tall weeds, briars, and saplings flat into neat wood mulch on the spot.",
        ),
        (
            "Final Walk-Through",
            "We walk the open lot with you when we finish (or text photos if you live out of town) so you can see the clean lines and easy-to-mow ground.",
        ),
    ],
    "process_after": (
        "Most quarter-acre to one-acre overgrown lot cleanups in Gastonia wrap up in a single day."
    ),
    "areas_eyebrow": "GASTON COUNTY OVERGROWN LOT CLEANUP",
    "areas_h2": "Where We Serve",
    "areas_intro": (
        "Return to our main Gastonia brush clearing guide or view overgrown lot cleanup across neighboring Gaston County towns."
    ),
    "where_we_serve_cards": lib.sub_pillar_wws_cards("brush", "overgrown-lot-cleanup", "Overgrown Lot Cleanup"),
    "depth_eyebrow": "OVERGROWN LOT CLEANUP FIELD GUIDE",
    "depth_h2": "Clean, Professional Property Cleanups Across Gastonia, North Carolina",
    "depth_prose_html": """            <h3>Why Our CAT Forestry Mulcher Does More Than Most Landowners Expect</h3>
            <p>Once a property in Gastonia, North Carolina goes a couple of summers without regular mowing, a standard lawn crew cannot touch it. Tall weeds hide thick blackberry canes, tangled vines, and woody saplings up to six inches wide. Push a regular mower into that mess and you bend blades or leave sharp stubs all over the yard.</p>
            <p>Most landowners do not realize how capable a compact track loader with a CAT forestry mulcher really is. We can clear out thick brush, small trees, and heavy overgrowth much faster than a bush hogging crew. We leave the ground flatter, cleaner, and covered in neat wood mulch that helps stop erosion. You get clean, professional results without burn piles or dump trucks tearing up your street.</p>

            <h3>Property Cleanups Built Around What You Actually Need</h3>
            <p>We take the time to listen to what you want for your land across Gastonia &mdash; from Loray, Highland, and York Chester to Garrison Boulevard, Robinwood, and Union Road. Here are four common property cleanups we handle every week:</p>
            <ul>
              <li><span class="ui-strong">Backyard &amp; Yard Cleanup:</span> Many Gastonia lots go much deeper than the fenced grass. We clear out the tangled brush behind your yard so you can walk your full lot, invite family over, and keep up with easy mowing later.</li>
              <li><span class="ui-strong">Vacant &amp; Buildable Lot Cleanups:</span> People want to see the lay of the land before they build or sell. We clear the thick brush while keeping the big shade trees that make a lot look great.</li>
              <li><span class="ui-strong">Inherited &amp; Rental Property Cleanups:</span> When a family place sits empty for a season or two, overgrowth moves in fast. We reset the lot cleanly so you can plan your next step without stress.</li>
              <li><span class="ui-strong">City Notice &amp; Perimeter Maintenance:</span> If tall brush is creeping over a fence, alley, or sidewalk, we knock it down flat in a single day so your property stays neat and easy to maintain.</li>
            </ul>

            <h3>Spotting Hidden Obstacles &amp; Trees 8 Inches and Wider</h3>
            <p>Older lots in Gastonia and Gaston County often hide surprises in the tall brush. Old wire fencing, concrete blocks, clotheslines, or water meter boxes can sit buried under the vines. That is why Josh walks the lot with you first and we work carefully from the clean edge inward.</p>
            <p>If your cleanup also has larger volunteer trees <strong>8 inches in diameter and wider</strong> that need to come out, we handle those differently. Instead of grinding huge trunks from the top, we either leave mature hardwoods standing for shade or bring in an excavator for heavy tree removal and haul-off.</p>

            <h3>Local Gastonia Rules, Burn Limits &amp; Utility Checks (Confirm Locally)</h3>
            <p>Cleaning up an overgrown lot in Gastonia, North Carolina is much simpler when you skip open burning. Always double-check local rules for your specific lot before work starts:</p>
            <ul>
              <li><span class="ui-strong">City Overgrowth Rules:</span> Inside <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a> limits, tall weeds and heavy brush on vacant or residential lots can bring city notices. Mulching shreds everything flat on site with zero brush piles left behind.</li>
              <li><span class="ui-strong">No Open Burning on City Lots:</span> Open burning is restricted inside city limits and follows <a href="https://www.ncforestservice.gov/" target="_blank" rel="noopener">NC Forest Service</a> rules in <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a>. Mechanical mulching skips fire and smoke altogether.</li>
              <li><span class="ui-strong">Protecting Soil &amp; Creeks:</span> Leaving wood mulch on top of red clay keeps mud out of the street and away from creeks under <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a> rules.</li>
              <li><span class="ui-strong">Utility Checks:</span> Overgrown corners can hide meter boxes and utility lines. Call <a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a> before any digging or stump work.</li>
            </ul>

            <h3>What Is Included &mdash; and What We Do Not Do</h3>
            <p>Every overgrown lot cleanup quote includes Josh walking the lot with you, flagging keeper trees, bringing our compact track loader on site (no pre-cleared gate path needed), and <strong>100% mechanical cutting and mulching</strong> of agreed brush and saplings under 8 inches. When we finish, we walk the open property with you to make sure it meets your expectations.</p>
            <p>We keep our scope plain and honest. We do not haul household trash or demolition debris, we do not offer weekly lawn cutting or finish grading, we do not run kudzu or invasive species spray programs, and we never use herbicides. We give you a clean, mulched slate so regular mowing and property maintenance is easy going forward.</p>""",
    "figures": [
        (
            "forestry-mulcher-active",
            "Compact tracked mulcher clearing briars and saplings on an overgrown residential lot in Gastonia, NC",
            "FIELD PHOTO · Mechanical mulching grinding down head-high briars and saplings in a single pass.",
        ),
        (
            "after-land-clearing",
            "Clean, walkable residential lot in Gastonia after mechanical overgrown lot cleanup",
            "FIELD PHOTO · Same style of lot after mechanical mulching — open, clean, and walkable.",
        ),
    ],
    "callout_title": "Need an overgrown Gastonia lot cleared out cleanly?",
    "callout_text": (
        "Call (704) 397-3652 and Josh will meet you on site to walk the lot, listen to what you need, "
        "and give you a straight written quote."
    ),
    "why_eyebrow": "WHY LOT OWNERS & REALTORS CALL US",
    "why_h2": "Why Choose Us for Overgrown Lot Cleanup in Gastonia",
    "reasons": [
        (
            "No Brush Piles Left at the Curb",
            "Instead of stacking a twenty-foot pile of thorny brush by the street, we shred the overgrowth into a neat mulch layer across the lot.",
        ),
        (
            "Careful Walk for Hidden Meters & Fences",
            "We check for buried water boxes, cleanouts, survey pins, and wire fences before our tracks roll in.",
        ),
        (
            "Out-of-Town Owner Friendly",
            "Own an inherited or investment lot in Gastonia from out of town? We can walk the parcel, send you a written quote, and text before-and-after photos the day we finish.",
        ),
        (
            "Saves the Trees That Add Value",
            "We clear out the ugly scrub and briars while keeping mature oaks and dogwoods that make a residential lot worth more.",
        ),
    ],
    "why_copy": (
        "An overgrown lot looks ten times worse — and ten times smaller — than it really is. "
        "One day with our tracked mulching crew turns a tangled eyesore in Gastonia back into a clean, respectable piece of property."
    ),
    "faq_eyebrow": "OVERGROWN LOT CLEANUP Q&A",
    "faq_h2": "Gastonia Overgrown Lot Cleanup FAQs",
    "faqs": [
        (
            "How much does overgrown lot cleanup cost in Gastonia, NC?",
            "While full-acreage clearing runs $2,000 - $8,000 per acre, most overgrown city and suburban lots in Gastonia are under an acre and are priced as a flat job based on brush thickness, access, slope, and whether any 8-inch-plus trees need removal. We give a firm written price after a free on-site walk-through.",
        ),
        (
            "Can you clear a lot if I got a City of Gastonia code enforcement or nuisance notice?",
            "Yes. Let us know your compliance deadline when you call (704) 397-3652. Most overgrown residential lots can be mulched down into clean compliance in a single day.",
        ),
        (
            "What happens to all the tall weeds, briars, and saplings you cut down?",
            "Our forestry mulcher and rotary cutters shred the brush, briars, and saplings into a flat mulch layer right on the ground. That saves you haul-off dumpster fees and keeps the red clay covered so mud does not wash into the street.",
        ),
        (
            "What if there is trash, old tires, or scrap metal hidden in the weeds?",
            "During our initial walk-through and while cutting, we watch closely for non-vegetative debris and set it aside or work around it so you can dispose of it safely. We mulch only wood, brush, and vegetation.",
        ),
        (
            "Can I work with you if I live out of town and inherited a lot in Gastonia?",
            "Yes. We regularly help out-of-town estate executors, landlords, and real estate agents clear overgrown parcels in Gaston County. We can walk the lot, email your written quote, and send completion photos.",
        ),
        (
            "Should I clear out an overgrown vacant lot before listing it for sale?",
            "Almost always yes. Buyers and builders hesitate to make offers on a lot they cannot walk or see across. Mulching out the briars and saplings while leaving the mature shade trees makes the lot look larger and ready to build.",
        ),
        (
            "Do you spray weed killer or herbicides after clearing the lot?",
            "No. We never apply herbicides or chemicals. All of our lot cleanup is 100% mechanical cutting and mulching.",
        ),
        (
            "How do I keep the lot from getting overgrown again after you clear it?",
            "Once we grind the woody saplings and briars down flush with the ground, a regular heavy-duty mower or periodic bush hogging two or three times a growing season will keep the lot neat.",
        ),
    ],
    "cta_h2": "Ready to get that overgrown Gastonia lot cleaned up?",
    "cta_sub": "Call (704) 397-3652 or submit the form above for a free on-site walk-through and written price.",
}

BUSH_HOGGING_DATA = {
    "slug": "bush-hogging-gastonia-nc",
    "service_name": "Bush Hogging",
    "city": "Gastonia",
    "city_slug": "gastonia-nc",
    "silo_key": "brush",
    "form_option": "Brush Clearing",
    "title": "Bush Hogging Gastonia NC | Brush Hogging & Field Clearing",
    "meta_desc": (
        "Professional bush hogging, brush hogging & field clearing in Gastonia and Gaston County, NC. "
        "Affordable rates on flat fields & pastures. Free estimates: (704) 397-3652."
    ),
    "og_image": "ctl-mulcher-mountain-clearing",
    "hero_image": "ctl-mulcher-mountain-clearing",
    "breadcrumbs": [
        ("Home", ""),
        ("Brush Clearing in Gastonia, NC", "brush-clearing-gastonia-nc"),
        ("Bush Hogging in Gastonia, NC", "bush-hogging-gastonia-nc"),
    ],
    "eyebrow": "HEAVY ROTARY MOWING FOR FIELDS, PASTURES & ACREAGE",
    "h1": "Bush Hogging Gastonia NC",
    "hero_lead": [
        "When an open pasture, vacant lot, or field in Gastonia, North Carolina grows waist-deep in fescue, broomstraw, briars, and young sprouts, a regular lawn mower cannot touch it. We actually cut our teeth on pasture and field clearing, so professional bush hogging and brush hogging is right in our wheelhouse.",
        "Better yet, we also run a compact track loader with a CAT forestry mulcher. If parts of your property have grown thicker than a standard brush hog can handle, we can still clear the whole job faster, flatter, and cleaner — with affordable rates on flat fields. Call Josh for a free on-site walk-through and written quote.",
    ],
    "hero_checks": [
        "We cut our teeth on pastures — affordable rates on flat fields",
        "Bush hogging + CAT forestry mulcher for thicker brush corners",
        "Flatter, cleaner finish with mulch left to help stop erosion",
        "Josh walks your property first for a straight written quote",
    ],
    "form_title": "Get a Free Bush Hogging Quote",
    "form_sub": "Tell us where your field or vacant lot is in Gastonia. Josh will walk your property and give you a fair written quote.",
    "notes_label": "Tell us about the field or lot",
    "notes_ph": "Approx. acres, flat or hilly, grass/brush height, any sapling edges...",
    "trust_fourth": ("Bush Hog + CAT Mulcher", "Open grass & thick sapling edges handled in one visit"),
    "process_eyebrow": "HOW OUR BUSH HOGGING SERVICE WORKS",
    "process_h2": "What Our Bush Hogging Process Is",
    "process_intro": (
        "Tall grass and weeds can hide ditches, rocks, and old fence wire. "
        "Here is how we keep your property safe and leave a clean, even cut."
    ),
    "steps": [
        (
            "Walk the Field With Josh",
            "Josh meets you on your Gastonia property wherever works best for you (a quick photo ahead of time helps, never required). Together you spot ditches, rocks, well heads, and old fence wire.",
        ),
        (
            "Fair Written Quote",
            "You get one clear written quote based on your acreage, slope, and brush thickness. Flat pastures and open fields are fast work for us and priced very fairly.",
        ),
        (
            "Bush Hogging & Brush Mulching",
            "We cut tall grass, weeds, and briars evenly across the field — and if corners have woody saplings, our CAT forestry mulcher knocks those back flat on the same trip.",
        ),
        (
            "Final Field Check",
            "We walk the finished field with you so your pasture, hunting land, or vacant lot is clean, walkable, and ready to enjoy.",
        ),
    ],
    "process_after": (
        "Most two-to-ten-acre bush hogging and brush hogging jobs in Gastonia finish in a single day."
    ),
    "areas_eyebrow": "GASTON COUNTY BUSH HOGGING",
    "areas_h2": "Where We Serve",
    "areas_intro": (
        "Return to our main Gastonia brush clearing page or explore bush hogging and field mowing across neighboring Gaston County towns."
    ),
    "where_we_serve_cards": lib.sub_pillar_wws_cards("brush", "bush-hogging", "Bush Hogging"),
    "depth_eyebrow": "GASTONIA BUSH HOGGING FIELD GUIDE",
    "depth_h2": "Affordable Bush Hogging & Land Management for Gastonia Fields",
    "depth_prose_html": """            <h3>Why Regular Brush Hogging Keeps Your Land Open</h3>
            <p>In North Carolina, an open field never stays still for long. Between spring and fall, unmowed fescue gives way to tall broomstraw, weeds, and thorny briars. Right underneath that tall grass, thousands of sweetgum, pine, and cedar seedlings take root. Cut your field once or twice a year while those sprouts are still thin, and your grass stays healthy and open.</p>
            <p>Let that same Gastonia field sit four or five years without cutting, and those sprouts grow into thick woody trees that will break a standard brush hog. Regular hogging services are the easiest, most affordable way to keep your pasture or vacant lot looking great.</p>

            <h3>Bush Hogging vs. Our CAT Forestry Mulcher</h3>
            <p>A lot of landowners around Gastonia call a tractor guy only to hear, &ldquo;The back corner and fence row are too thick for my brush hog.&rdquo; Because we run both rotary cutting gear and a compact track loader with a CAT forestry mulcher, you get the whole job done cleanly in one visit:</p>
            <ul>
              <li><span class="ui-strong">Bush Hogging &amp; Brush Hogging (Grass, Weeds &amp; Light Sprouts):</span> Great for open pastures, meadows, vacant lots, and fields with tall grass, briars, and sprouts up to 1 or 2 inches thick.</li>
              <li><span class="ui-strong">CAT Forestry Mulching (Thick Brush &amp; Small Trees 2&Prime; to 8&Prime;):</span> Faster and more thorough than bush hogging when thick saplings have crept into your field. It leaves the ground flatter and spreads fresh wood mulch to help stop erosion.</li>
            </ul>
            <p>If you also have deadfall or unwanted <strong>trees 8 inches in diameter and wider</strong> out in the field, we can bring in an excavator for heavy tree removal and haul the logs away.</p>

            <h3>Properties We Cut Across Gastonia &amp; Gaston County</h3>
            <p>Our bush hogging and land management work helps all kinds of property owners around Gastonia, Belmont, Mount Holly, Dallas, Cramerton, Bessemer City, and Lowell:</p>
            <ul>
              <li><span class="ui-strong">Pastures &amp; Homestead Fields:</span> We cut our teeth on pastures. Keeping two-to-thirty-acre fields mowed off Robinson Road, Union Road, and Chapel Grove keeps ticks and snakes down and gives your family open room to enjoy.</li>
              <li><span class="ui-strong">Hunting Land &amp; Wildlife Habitat:</span> Smart seasonal brush hogging keeps food plots, shooting lanes, and wildlife habitat healthy and open without spraying chemicals.</li>
              <li><span class="ui-strong">Vacant Lots &amp; Buildable Land:</span> Cutting overgrown vacant lots along New Hope Road, Cox Road, and US-321 lets buyers, surveyors, and builders walk your property easily.</li>
              <li><span class="ui-strong">Farm Lanes, Pond Banks &amp; Edges:</span> Knocking back tall summer brush along driveways, pond banks, and fence lines keeps your property neat and accessible.</li>
            </ul>

            <h3>Hidden Field Hazards, Wet Bottoms &amp; Local Rules (Confirm Locally)</h3>
            <p>Cutting waist-high fields in Gaston County takes local care. Always check city or county rules for your lot before work starts:</p>
            <ul>
              <li><span class="ui-strong">Rocks &amp; Wet Creek Bottoms:</span> Fields near Crowders Mountain and Bessemer City often hide shallow granite rocks, while low ground near Crowders Creek and Long Creek stays soft after rain. Our rubber-tracked equipment treads lightly, and we wait for dry ground.</li>
              <li><span class="ui-strong">City Overgrowth Rules:</span> Inside <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a> limits, keeping vacant lots and road edges cut avoids city weed notices.</li>
              <li><span class="ui-strong">Creek Buffers:</span> When cutting near creeks or ponds, respect required green buffers under <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a>, <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a>, or <a href="https://www.duke-energy.com/community/lakes/services" target="_blank" rel="noopener">Duke Energy Lake Services</a> rules.</li>
              <li><span class="ui-strong">Stakes &amp; Utilities:</span> Point out any survey pins, septic lids, or utility markers (<a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a>) during your walk with Josh before we start cutting.</li>
            </ul>

            <h3>What Is Included in Your Bush Hogging Quote</h3>
            <p>Every written quote includes Josh walking your property with you to spot wire and rocks, bringing our equipment on site, <strong>100% mechanical bush hogging or mulching</strong> across your agreed field area, and a final walk-through together.</p>
            <p>We keep our scope plain: we do not offer weekly yard mowing, grass bagging, finish grading, or chemical spraying. Everything we do is clean, mechanical brush hogging and mulching.</p>""",
    "figures": [
        (
            "after-land-clearing",
            "Open field and wooded edge in Gastonia, NC after heavy-duty bush hogging and brush clearing",
            "FIELD PHOTO · Overgrown acreage cut down cleanly and restored to usable open ground.",
        ),
        (
            "before-land-clearing",
            "Tall weeds, broomstraw, and encroaching briars on a Gaston County parcel before bush hogging",
            "FIELD PHOTO · Waist-high field growth and encroaching woody sprouts before rotary cutting.",
        ),
    ],
    "callout_title": "Need a tall field or pasture bush hogged in Gastonia?",
    "callout_text": (
        "Tell us how many acres you have and when it was last cut. We will walk the field with you "
        "and give you a firm written price."
    ),
    "why_eyebrow": "WHY FIELD & ACREAGE OWNERS CALL US",
    "why_h2": "Why Choose Us for Bush Hogging in Gastonia",
    "reasons": [
        (
            "We Won't Turn Down Thick Corners",
            "If the edges of your field have grown into 4-inch sweetgums and briar walls, we have the tracked mulching gear to knock those back too.",
        ),
        (
            "Low-Ground-Pressure Tracked Options",
            "Unlike heavy agricultural tires that leave deep ruts in soft red-clay bottoms, our tracked machines tread lightly.",
        ),
        (
            "Walked First for Wire & Rocks",
            "We take the time to check for old fence wire, granite rocks, and septic lids before the blades ever engage.",
        ),
        (
            "One Straight Project Price",
            "You get a clear written quote for the whole cut — no hourly meter-running if the grass is thicker than expected.",
        ),
    ],
    "why_copy": (
        "Whether you need a one-time knockdown on a field that has sat untouched for three years or an annual cut to keep pine saplings "
        "out of your Gaston County pasture, we show up when promised and leave a clean cut."
    ),
    "faq_eyebrow": "BUSH HOGGING Q&A",
    "faq_h2": "Gastonia Bush Hogging FAQs",
    "faqs": [
        (
            "How much does bush hogging cost in Gastonia, NC?",
            "Bush hogging is priced by the total acreage, the height and thickness of the grass and sprouts, slope, and whether any thick sapling edges need forestry mulching. While heavy full-acreage brush and tree clearing runs $2,000 - $8,000 per acre, open-field bush hogging of grass and light weeds is significantly faster and priced as a flat written quote after we look at the field.",
        ),
        (
            "How tall or thick of growth can you bush hog?",
            "Bush hogging easily handles waist-to-head-high grass, broomstraw, dogfennel, blackberry briars, and woody sprouts up to roughly 1 to 2 inches thick. If your field has grown into 3-to-7-inch pine and sweetgum saplings, we step up to our tracked forestry mulcher.",
        ),
        (
            "How often should I have a vacant field or pasture bush hogged in Gaston County?",
            "Cutting an open field once in late spring/early summer and once in late fall (or at least once a year in autumn after the first frost) prevents sweetgum and loblolly pine seedlings from turning into woody trees.",
        ),
        (
            "Does bush hogging leave clumps of grass that need to be raked up?",
            "No raking or hauling is needed. Heavy-duty rotary cutters shred the tall stalks and spread the clippings across the ground, where they decompose back into the soil and help retain moisture.",
        ),
        (
            "Can you bush hog on sloped ground or near a farm pond?",
            "Yes. Our low-center-of-gravity tracked equipment handles typical Piedmont pasture slopes and pond embankments safely as long as the red clay is dry.",
        ),
        (
            "What if there are hidden rocks or old barbwire in my field?",
            "Let us know anything you are aware of during our pre-work walk-through. If a field has never been cut by you before, we walk the high-risk edges first and cut at a cautious height on the first pass.",
        ),
        (
            "Can you push back the tree line around the edge of the field at the same time?",
            "Yes — that is one of the biggest advantages of hiring us. We can bush hog the open center of the field and use our forestry mulcher to push back overhanging limbs, briars, and saplings along the perimeter fence row on the same visit.",
        ),
        (
            "How soon can you bush hog my property in Gastonia?",
            "Call (704) 397-3652 or fill out the form above. We can usually walk your field within a few days and get your cut on the schedule quickly.",
        ),
    ],
    "cta_h2": "Ready to get your Gastonia field or pasture bush hogged?",
    "cta_sub": "Call (704) 397-3652 or submit the form above for a free on-site walk-through and written quote.",
}

BRUSH_SUB_PAGES = [
    OVERGROWN_LOT_CLEANUP_DATA,
    BUSH_HOGGING_DATA,
]


def run():
    for d in BRUSH_SUB_PAGES:
        html = lib.render_service_page(d)
        out = lib.write_page(d["slug"], html)
        print(f"Built {out}")
    lib.sync_sitemap()


if __name__ == "__main__":
    run()
