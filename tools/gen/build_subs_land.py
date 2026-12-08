"""Phase 3 builder (Land Clearing Sub-Service Pillars x5):
- /lot-clearing-gastonia-nc/ (Residential Lot Clearing)
- /acreage-clearing-gastonia-nc/ (Acreage Clearing)
- /commercial-land-clearing-gastonia-nc/ (Commercial Land Clearing)
- /driveway-clearing-gastonia-nc/ (Driveway & Access Road Clearing)
- /outbuilding-site-clearing-gastonia-nc/ (Clearing for Pools, Barns & Outbuildings)
"""
from . import config as cfg
from . import lib

LOT_CLEARING_DATA = {
    "slug": "lot-clearing-gastonia-nc",
    "service_name": "Residential Lot Clearing",
    "city": "Gastonia",
    "city_slug": "gastonia-nc",
    "silo_key": "land",
    "form_option": "Land Clearing",
    "title": "Residential Lot Clearing in Gastonia, NC | Home Sites & Backyards",
    "meta_desc": (
        "Residential lot clearing in Gastonia, NC for new home sites, infill lots & backyard expansions. "
        "Keeper trees saved, stumps pulled. Free estimates: (704) 397-3652."
    ),
    "og_image": "full-lot-clearing",
    "hero_image": "full-lot-clearing",
    "breadcrumbs": [
        ("Home", ""),
        ("Land Clearing in Gastonia, NC", "land-clearing-gastonia-nc"),
        ("Residential Lot Clearing in Gastonia, NC", "lot-clearing-gastonia-nc"),
    ],
    "eyebrow": "HOME SITES, INFILL LOTS & BACKYARDS",
    "h1": "Residential Lot Clearing in Gastonia, NC",
    "hero_lead": [
        "Buying a wooded residential lot in Gastonia or reclaiming the back half of your yard starts with turning a tangle of pines, sweetgums, and briars into a clean, buildable home site. We clear single-family lots across Gastonia — from established streets near Gardner Park, Robinwood, and Kendrick Road to tight mill-village infill parcels in West Gastonia and Loray.",
        "Before we unload a machine, we walk the property pins with you, flag every shade tree you want standing around your future porch or yard, and clear the building envelope, septic area, and driveway footprint so your grading contractor or custom builder can step right in.",
    ],
    "hero_checks": [
        "Stumps & root balls pulled across the house footprint",
        "Shade oaks & dogwoods flagged and protected",
        "Tight infill & backyard access handled cleanly",
        "100% mechanical clearing — ready for your grader",
    ],
    "form_title": "Get a Free Residential Lot Clearing Estimate",
    "form_sub": "Tell us where your residential lot or backyard is in Gastonia. The operator will call you back to schedule a walk-through.",
    "notes_label": "Tell us about your residential lot",
    "notes_ph": "New home build, backyard expansion, septic footprint, trees to keep, lot size...",
    "trust_fourth": ("Home-Site Ready Finish", "Root balls removed under future footers"),
    "process_eyebrow": "HOW RESIDENTIAL LOT CLEARING WORKS",
    "process_h2": "What Our Residential Lot Clearing Process Is",
    "process_intro": (
        "Clearing a home lot in a residential neighborhood takes more care than stripping open farm ground. "
        "Our four-step process protects your neighbors, your street, and the trees you bought the lot for."
    ),
    "steps": [
        (
            "Stake & Keeper-Tree Walk",
            "We walk the lot with you (or your builder) in Gastonia to find the corner pins, mark the house envelope and septic repair area, and tie bright ribbon around every hardwood you want to save.",
        ),
        (
            "Itemized Written Quote",
            "You get a firm written price showing the clearing footprint, how underbrush vs. trees 8 inches and wider will be handled, and separate line items for stump removal or haul-off.",
        ),
        (
            "Selective Mulching & Stump Extraction",
            "We mulch the brush and smaller saplings along your perimeter buffers, and bring an excavator into the house and driveway footprint to take down 8-inch-plus timber, pull root balls, and haul off logs.",
        ),
        (
            "Builder Hand-Off Walk",
            "We walk the cleared home site with you so you can verify that every root ball is out of the building zone and the ground is ready for your grading contractor.",
        ),
    ],
    "process_after": (
        "Most half-acre to two-acre residential lots in Gastonia are cleared in one to three days. "
        "We coordinate directly with your custom builder, surveyor, or septic installer so you never lose a week waiting between trades."
    ),
    "areas_eyebrow": "GASTON COUNTY RESIDENTIAL LOT CLEARING",
    "areas_h2": "Where We Serve",
    "areas_intro": (
        "View our main Gastonia land clearing guide or explore residential lot clearing across neighboring Gaston County towns."
    ),
    "where_we_serve_cards": lib.sub_pillar_wws_cards("land", "lot-clearing", "Residential Lot Clearing"),
    "depth_eyebrow": "GASTONIA HOME-SITE CLEARING DETAILS",
    "depth_h2": "Clearing Single-Family Lots & Backyards in Gastonia Without Ruining the Yard",
    "depth_prose_html": """            <h3>Why Building Lots Need Two Different Clearing Methods</h3>
            <p>When you clear a residential lot in Gastonia for a new house, not every square foot of the parcel should be treated the same way. Inside the structural building envelope &mdash; where your foundation footers, garage slab, concrete driveway, and front walk will sit &mdash; wood cannot stay buried in the soil. If stumps are merely cut flush or ground shallow under a future slab, the remaining root flare will rot over five to ten years, leaving voids in the red clay that crack concrete and settle porches. Across that structural zone, we use an excavator to uproot trees 8 inches and wider whole, pop the root balls out of the clay, and haul the timber off the site.</p>
            <p>Outside the house pad &mdash; along your side setbacks, rear buffer, and shaded lawn edges &mdash; pulling every small root ball with an excavator is unnecessary and strips away good topsoil. In those buffer zones, our tracked forestry mulcher grinds sweetgum saplings, privet, and briars down to ground level while leaving the soil structure and your mature oaks undisturbed. Combining both methods on the same residential lot saves you haul-off money and leaves a much better-looking yard.</p>

            <h3>Working on Tight Infill Lots &amp; Established Gastonia Streets</h3>
            <p>Clearing a quarter-acre infill parcel near downtown Gastonia, York Chester, or Highland is a very different job from clearing five open acres off Union Road. On established streets, neighbors&rsquo; fences sit inches from the property line, overhead power and fiber drops cross the frontage, and city sidewalks or asphalt edges have to be protected when unloading tracked equipment.</p>
            <p>You do not need a wide pre-cleared entrance for us to get onto a tight residential lot. Our compact tracked mulcher and excavator cut their own entry lane straight from the curb cut or alley, working inward so falling timber always drops into the center of your parcel and never toward a neighbor&rsquo;s roof or fence.</p>

            <h3>Saving Shade Hardwoods Without Damaging Their Roots</h3>
            <p>Many buyers choose wooded lots in southeast Gastonia, Robinwood, and along New Hope Road specifically for the mature white oaks, southern red oaks, hickories, and dogwoods. The biggest threat to those keeper trees during lot clearing is not a saw blade &mdash; it is root-zone compaction and bark scrapes from careless equipment operators. Roughly eighty percent of a Piedmont hardwood&rsquo;s feeder roots sit in the top eighteen inches of clay, extending out to the tree&rsquo;s drip line.</p>
            <p>During our initial walk-through, we establish a clear no-traffic buffer around your flagged keeper trees. Instead of parking heavy iron under their canopy or ripping roots at the trunk flare, we mulch the surrounding brush lightly on wide rubber tracks and pull outward when removing nearby pines near the drip line.</p>

            <h3>Clearing for Septic Fields, Well Sites &amp; Backyard Expansions</h3>
            <p>On residential parcels outside city water and sewer service &mdash; such as lots south of Chapel Grove, off Robinson Road, or north toward Dallas &mdash; your clearing plan has to account for the Gaston County Environmental Health septic layout. Septic nitrification lines and repair areas have strict rules: you need the trees and brush removed, but you must avoid deep rutting or heavy compaction of the native soil horizon where drain lines will percolate. We work closely with your staked septic permit and wait for dry ground conditions so your perc zone stays intact.</p>
            <p>We also handle residential backyard reclaiming for homeowners who already live on the property. If the back half of your one-acre lot has been lost to volunteer loblolly pines, sweetgum sprouts, and thorny thickets, we can push the woods line back fifty or a hundred feet in a single day so your kids, dogs, or fence crew have clean ground.</p>

            <h3>Permits, Setbacks &amp; Utility Locates on Residential Lots (Confirm Locally)</h3>
            <p>Before clearing a residential lot in Gastonia, keep these local guidelines in mind and always confirm exact rules with the city or county:</p>
            <ul>
              <li><strong>Under vs. Over One Acre:</strong> Single-family lots disturbing less than one acre generally do not require a standalone state <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a> erosion and sedimentation control plan, though standard silt fencing and building-permit erosion measures through the <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a> or <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a> still apply once construction starts. If total disturbance exceeds one acre, an approved plan is required.</li>
              <li><strong>Creek &amp; Lake Buffers:</strong> If the back of your lot drops down to Duharts Creek, Catawba Creek, Crowders Creek, or the South Fork Catawba River, stream buffer rules restrict clearing inside the riparian zone. Shoreline lots on Catawba lakes must also follow <a href="https://www.duke-energy.com/community/lakes/services" target="_blank" rel="noopener">Duke Energy Lake Services</a> rules.</li>
              <li><strong>No Open Burning in Neighborhoods:</strong> Burning brush piles inside city residential neighborhoods is restricted and creates smoke problems for neighbors. We mulch underbrush in place and haul off heavy 8-inch-plus timber so nothing is burned on your lot.</li>
              <li><strong>NC 811 Locate Before Stump Work:</strong> Always contact <a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a> at least three business days before we pull stumps near the street right-of-way so water, gas, electric, and fiber lines are marked.</li>
            </ul>

            <h3>What Is Included &mdash; and What We Do Not Do</h3>
            <p>Our residential lot clearing scope includes the on-site boundary and tree-flagging walk, tracked mulching of underbrush and saplings under 8 inches, excavator felling and root-ball extraction for trees 8 inches and wider where itemized, log haul-off, and a final walk-through with you or your builder.</p>
            <p>We do not perform house pads, finish grading, or foundation excavation; we do not offer kudzu, vine, or invasive species removal; and we never apply herbicides or chemical treatments. <strong>We clear the lot cleanly and hand it off to your grading contractor.</strong></p>""",
    "figures": [
        (
            "ctl-mulcher-cleared-lot-excavator",
            "Tracked forestry mulcher and excavator clearing a wooded home lot in Gastonia, NC",
            "FIELD PHOTO · Combining tracked mulching along the perimeter with excavator root-ball extraction in the house pad.",
        ),
        (
            "finished-site-prep",
            "Cleared backyard and home lot in Gaston County ready for the grading contractor",
            "FIELD PHOTO · Clean hand-off ready for footers, driveway grading, and lawn prep.",
        ),
    ],
    "callout_title": "Building on a wooded lot in Gastonia?",
    "callout_text": (
        "Meet us on the lot. We will walk the house stakes and tree lines with you and give you "
        "a firm written quote before you break ground."
    ),
    "why_eyebrow": "WHY HOMEOWNERS & BUILDERS HIRE US",
    "why_h2": "Why Gastonia Homeowners Choose Us for Lot Clearing",
    "reasons": [
        (
            "Excavator Root-Ball Removal for Footers",
            "We do not leave buried stumps rotting under your future foundation or driveway — trees 8 inches and wider and their root balls come completely out.",
        ),
        (
            "Shade Trees Kept Healthy",
            "We flag keeper oaks and dogwoods with you before starting and keep heavy tracks off their feeder roots.",
        ),
        (
            "Neighbor-Friendly Infill Work",
            "No smoke, no burn piles, and careful directional felling that respects tight property lines and neighboring fences.",
        ),
        (
            "Septic & Drainfield Awareness",
            "We avoid compacting or rutting designated septic nitrification areas on rural Gaston County home sites.",
        ),
    ],
    "why_copy": (
        "Whether you are acting as your own general contractor on a custom build or simply want the wooded back half of your Gastonia yard "
        "opened up for your family, we treat your residential lot with the care it deserves."
    ),
    "faq_eyebrow": "RESIDENTIAL LOT CLEARING Q&A",
    "faq_h2": "Gastonia Residential Lot Clearing FAQs",
    "faqs": [
        (
            "How much does it cost to clear a half-acre or one-acre residential lot in Gastonia?",
            "Full-acreage clearing in Gaston County ranges from $2,000 - $8,000 per acre depending on tree count, brush density, slope, and rocks, with stump removal and timber haul-off quoted as clear line items. For half-acre and one-acre residential lots, we walk the site with you for free and give you an exact written price for your house footprint and yard.",
        ),
        (
            "Should I clear my entire residential lot or just the house and driveway footprint?",
            "Most Gastonia homeowners save money and get a much nicer yard by fully clearing and stumping only the house footprint, driveway, and septic zone, while using forestry mulching to selectively thin the underbrush beneath the trees along the side and back property lines.",
        ),
        (
            "Do you pull the stumps out where the house foundation will go?",
            "Yes. Wherever a house pad, garage slab, or paved driveway is planned, we use an excavator to dig out the full stump and root ball so your grading contractor does not run into buried wood.",
        ),
        (
            "Do you grade the house pad or dig the footers after clearing?",
            "No. We do not perform house pad grading, compaction, or foundation excavation. We clear the trees, brush, and stumps cleanly and hand the site off to your grading contractor or builder.",
        ),
        (
            "Can you clear a backyard lot if the only access is beside my existing house?",
            "As long as there is sufficient side-yard clearance from utilities, HVAC units, and septic lines, our compact tracked machines can work their way into the backyard without a pre-cleared road.",
        ),
        (
            "How do you handle large pine or oak trees over 8 inches thick on a residential lot?",
            "Trees 8 inches in diameter and wider get taken down with an excavator rather than a brush mulcher, and we haul the logs and root balls off the lot so you are not stuck with huge wood piles.",
        ),
        (
            "Will you work directly with my custom home builder or surveyor?",
            "Absolutely. We are glad to meet both you and your builder on site in Gastonia to walk the staked house corners and septic area before we start.",
        ),
        (
            "How far in advance should I schedule residential lot clearing before my builder starts?",
            "Calling us two to four weeks before your grading contractor is scheduled gives plenty of time for our on-site walk-through, NC 811 utility locates, and a dry weather window on Piedmont red clay.",
        ),
    ],
    "cta_h2": "Ready to walk your Gastonia home site?",
    "cta_sub": "Call (704) 397-3652 or submit the form above for a free on-site residential lot clearing estimate.",
}

ACREAGE_CLEARING_DATA = {
    "slug": "acreage-clearing-gastonia-nc",
    "service_name": "Acreage Clearing",
    "city": "Gastonia",
    "city_slug": "gastonia-nc",
    "silo_key": "land",
    "form_option": "Land Clearing",
    "title": "Acreage Clearing in Gastonia, NC | Homesteads, Timber & Pastures",
    "meta_desc": (
        "Multi-acre land clearing & woodland mulching in Gastonia and Gaston County, NC for homesteads, farms & rural tracts. "
        "Free estimates: (704) 397-3652."
    ),
    "og_image": "ctl-mulcher-cleared-lot-excavator",
    "hero_image": "ctl-mulcher-cleared-lot-excavator",
    "breadcrumbs": [
        ("Home", ""),
        ("Land Clearing in Gastonia, NC", "land-clearing-gastonia-nc"),
        ("Acreage Clearing in Gastonia, NC", "acreage-clearing-gastonia-nc"),
    ],
    "eyebrow": "MULTI-ACRE TRACTS, HOMESTEADS & RURAL LAND",
    "h1": "Acreage Clearing in Gastonia, NC",
    "hero_lead": [
        "When you buy five, ten, or forty acres around Gastonia — out toward Crowders Creek, south of Chapel Grove, up US-321 toward Dallas, or along the western ridges toward Bessemer City — you need a clearing plan that opens up the property without blowing your budget or washing your red-clay hills into the creek.",
        "We walk large tracts with you before a machine is unloaded, helping you phase the job cleanly: full tree and stump clearing where your homestead, barn, and driveway will sit, combined with high-production forestry mulching and woodland thinning across the surrounding acres.",
    ],
    "hero_checks": [
        "Phased clearing plans for 2 to 40+ acre tracts",
        "Excavator timber removal for 8\"+ trees & home sites",
        "High-flow mulching to hold sloped Piedmont red clay",
        "Direct owner-operator on site every day",
    ],
    "form_title": "Get a Free Acreage Clearing Estimate",
    "form_sub": "Tell us where your acreage is in Gastonia or Gaston County and how many acres you want cleared.",
    "notes_label": "Tell us about your tract & goals",
    "notes_ph": "Total acreage, how many acres to clear, home site + pasture + trails, timber size...",
    "trust_fourth": ("Multi-Acre Phased Plans", "Combine bare-dirt prep with woodland mulching"),
    "process_eyebrow": "HOW MULTI-ACRE CLEARING WORKS",
    "process_h2": "What Our Acreage Clearing Process Is",
    "process_intro": (
        "Large tracts in Gaston County are rarely uniform from one boundary pin to the next. "
        "We break acreage clearing into four practical steps so every acre gets the right finish."
    ),
    "steps": [
        (
            "Full-Tract Walk & Zoning by Use",
            "We walk or ride the tract with you in Gastonia to divide the acreage into zones: bare-earth building and barn sites, pasture reclamation areas, shaded hardwood buffers, and trail or driveway corridors.",
        ),
        (
            "Per-Acre & Phase Written Proposal",
            "You receive a clear written quote broken down by zone and acreage so you can clear everything at once or tackle Phase 1 (access road and home site) first.",
        ),
        (
            "Production Mulching & Excavator Clearing",
            "We cut our own access in from the road, run high-flow tracked mulchers through underbrush and young pine stands, and use an excavator to remove and haul off trees 8 inches and wider in structural zones.",
        ),
        (
            "Acreage Walk-Through & Hand-Off",
            "We walk the finished zones with you to confirm every boundary buffer, creek crossing, and building site matches our agreement.",
        ),
    ],
    "process_after": (
        "On multi-acre jobs around Gastonia, phasing the work lets your well driller, septic contractor, and home builder get started on the house site "
        "while we continue opening up trails, pastures, and back woodland."
    ),
    "areas_eyebrow": "GASTON COUNTY ACREAGE CLEARING",
    "areas_h2": "Where We Serve",
    "areas_intro": (
        "Return to our main Gastonia land clearing page or explore acreage clearing in nearby Gaston County towns."
    ),
    "where_we_serve_cards": lib.sub_pillar_wws_cards("land", "acreage-clearing", "Acreage Clearing"),
    "depth_eyebrow": "MULTI-ACRE LAND CLEARING FIELD GUIDE",
    "depth_h2": "Smart Acreage Clearing for Gaston County Homesteads, Cutover Timber & Pastures",
    "depth_prose_html": """            <h3>Why You Should Rarely Clear-Cut an Entire Tract</h3>
            <p>The fastest way to overspend on a ten-acre or twenty-acre parcel in Gaston County is to hire a crew to bulldoze the entire tract down to bare red clay. Not only does full-tract stripping cost far more in haul-off and erosion control, it also destroys the mature white oaks, poplars, and hickories that give rural Piedmont land its shade, privacy, and resale value.</p>
            <p>Instead, we help Gastonia acreage owners divide their land into practical zones during our initial walk-through:</p>
            <ul>
              <li><strong>Zone 1 &mdash; Structural Envelopes (Full Clearing &amp; Stumping):</strong> Your one-to-two-acre home site, detached shop or barn footprint, septic field, and main driveway corridor. Here we remove all brush and trees (using an excavator for timber 8 inches and wider), pull the root balls, and leave clean ground for your grading contractor.</li>
              <li><strong>Zone 2 &mdash; Pasture &amp; Open Ground (Mulching &amp; Reclamation):</strong> Old fields or cutover pine flats where you want grass, livestock, orchards, or open views. We grind the saplings and thickets down to ground level so you can transition the land into mowable pasture.</li>
              <li><strong>Zone 3 &mdash; Perimeter Buffers &amp; Woods (Selective Thinning):</strong> Road frontage and side boundaries where mulching out the thorny understory while keeping the mature tree canopy gives you a park-like buffer that blocks highway noise and neighbors&rsquo; views.</li>
            </ul>

            <h3>Reclaiming Cutover Timber Land Around Gastonia</h3>
            <p>Many five-to-fifty-acre tracts sold around southwest Gastonia, Crowders Creek, and north toward Dallas and Stanley were timbered ten to twenty years ago and never replanted. Left to nature, cutover Piedmont land explodes into a nearly solid wall of volunteer loblolly pine, sweetgum, winged sumac, blackberry canes, and old logging slash. Often you cannot walk thirty feet off the road without hitting a wall of briars and hidden stump holes.</p>
            <p>You do not need a pre-cleared road for us to open up a cutover tract. First, our tracked forestry mulcher cuts a clean exploratory trail from the road entrance to the high ground and back corners so you can actually see the topography you bought. Once you see where the ridge crests, rock outcrops, and spring heads sit, we lock in the exact placement for your driveway and building envelope.</p>

            <h3>Handling Heavy Timber 8 Inches and Wider vs. Sapling Thickets</h3>
            <p>On rural acreage, tree diameter varies wildly between old fence rows, creek bottoms, and pine flats. Everything under 8 inches in diameter &mdash; dense pine thickets, sweetgum poles, cedar, and brush &mdash; is mulched in place by our high-flow tracked mulcher, turning the unwanted growth into a protective ground cover that keeps your soil from washing away.</p>
            <p>Where your acreage clearing plan calls for removing <strong>trees 8 inches in diameter and wider</strong> &mdash; such as clearing mature pines off a two-acre house site or widening a farm road for concrete trucks &mdash; we bring in an excavator to fell the heavy trees, extract the root systems, and haul the logs off the property. All work is 100% mechanical with zero herbicides.</p>

            <h3>One-Acre Erosion Rules, Creek Buffers &amp; Burn Bans on Large Tracts (Confirm Locally)</h3>
            <p>Multi-acre projects in Gastonia and unincorporated Gaston County cross regulatory thresholds that small residential lots rarely touch. Always confirm specific requirements with the city or county before starting:</p>
            <ul>
              <li><strong>NC One-Acre Sedimentation &amp; Erosion Control Plan:</strong> Under <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a> regulations, any project that disturbs one acre or more of bare earth (such as grubbing stumps and grading across more than an acre) requires an approved Erosion and Sedimentation Control Plan prior to land disturbance. Keeping surrounding acres in forestry-mulched ground cover while limiting bare-earth stump grubbing to your immediate building envelope often simplifies compliance &mdash; confirm with <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a> or the <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a>.</li>
              <li><strong>Blue-Line Streams &amp; Catawba Basin Buffers:</strong> Many multi-acre tracts in Gaston County are crossed by intermittent or perennial creeks feeding Crowders Creek, Long Creek, Duharts Creek, or the South Fork Catawba River. Protected riparian buffers apply along regulated waterways and <a href="https://www.duke-energy.com/community/lakes/services" target="_blank" rel="noopener">Duke Energy Lake Services</a> shorelines.</li>
              <li><strong>Avoiding Multi-Week Burn Piles:</strong> Burning ten acres of piled brush requires <a href="https://www.ncforestservice.gov/" target="_blank" rel="noopener">NC Forest Service</a> permits, ideal wind conditions, and constant tending to prevent escaped wildfire near Crowders Mountain or neighboring timber. Mulching in place and hauling heavy logs eliminates open burning completely.</li>
              <li><strong>Underground Pipelines &amp; Utilities:</strong> Rural acreage near I-85 and US-321 occasionally carries gas transmission or fiber easements. Always call <a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a> before any excavation or stump work.</li>
            </ul>

            <h3>What Is Included &mdash; and What We Do Not Do</h3>
            <p>Our acreage clearing proposals cover our on-site tract walk, zone planning, equipment mobilization, 100% mechanical mulching and excavator tree removal per your written scope, and a final walk-through across the property.</p>
            <p>We do not offer finish grading, house pad compaction, pond digging, or foundation excavation; we do not perform kudzu, vine, or invasive species eradication; and we never spray herbicides or chemicals. <strong>We clear your acreage cleanly and hand the building zones off to your grading contractor.</strong></p>""",
    "figures": [
        (
            "ctl-mulcher-mountain-clearing",
            "Tracked mulcher working across sloped multi-acre foothill land in Gaston County",
            "FIELD PHOTO · Phased acreage clearing opening a home site while preserving perimeter hardwood buffers.",
        ),
        (
            "forestry-mulcher-active",
            "High-flow forestry mulcher thinning dense pine and sweetgum regrowth on Gastonia acreage",
            "FIELD PHOTO · Mulching cutover pine and sweetgum regrowth into erosion-stopping ground cover.",
        ),
    ],
    "callout_title": "Bought wooded acreage around Gastonia?",
    "callout_text": (
        "Let us walk the tract with you first. Even if it is grown up solid to the road, "
        "we can help you map out the driveway, home site, and mulching zones."
    ),
    "why_eyebrow": "WHY ACREAGE OWNERS WORK WITH US",
    "why_h2": "Why Gaston County Landowners Choose Us for Acreage Clearing",
    "reasons": [
        (
            "Practical Zone Planning",
            "We show you how to combine bare-dirt stumping on the house site with lower-cost forestry mulching on the surrounding acres.",
        ),
        (
            "Exploratory Access Cutting",
            "Cannot even walk your new tract? We can mulch a loop trail first so you can pick the best hilltop for your house before full clearing.",
        ),
        (
            "Equipped for Both Brush & 8\"+ Timber",
            "We bring tracked mulchers for thickets and an excavator with haul-off capacity when mature trees 8 inches and wider need to come out.",
        ),
        (
            "Erosion-Conscious on Slopes",
            "Leaving shredded mulch over sloped red clay prevents your back acreage from washing into the creek during summer storms.",
        ),
    ],
    "why_copy": (
        "Clearing five or twenty acres is a major investment in your land. Having the owner on site running the machine means "
        "we can adjust around rock ledges, spring seeps, and trophy oaks in real time as the property opens up."
    ),
    "faq_eyebrow": "ACREAGE CLEARING Q&A",
    "faq_h2": "Gastonia Acreage Clearing FAQs",
    "faqs": [
        (
            "How much does it cost to clear 5 or 10 acres in Gastonia, NC?",
            "Our planning guide for full-acreage clearing in Gaston County is $2,000 - $8,000 per acre depending on vegetation density, how many trees are 8 inches or wider, slope, and surface rock. Stump removal and log haul-off are quoted separately. On 5-to-10-acre tracts, we provide a written zone-by-zone quote after walking the land with you.",
        ),
        (
            "Can we clear our acreage in phases to spread out the cost?",
            "Yes. Many Gastonia acreage owners have us clear the driveway entrance and 1-to-2-acre home site in Phase 1 so construction can start, then bring us back in Phase 2 to mulch trails, thin the woods, or reclaim pasture.",
        ),
        (
            "What if my acreage is too overgrown to walk during the estimate?",
            "We see that every week on cutover tracts in Gaston County. We will walk as far in as possible with you along the road frontage and creek lines, and we can cut an initial centerline trail on day one so we can walk the interior together before clearing the main zones.",
        ),
        (
            "Do I need an erosion control permit to clear more than one acre in Gaston County?",
            "In North Carolina, bare-earth land disturbance over one acre generally requires an approved Sedimentation and Erosion Control Plan. However, selective forestry mulching that leaves roots and a mulch layer intact without turning soil is often treated differently than bare-dirt grubbing and grading — always confirm the exact threshold for your parcel with the City of Gastonia or Gaston County.",
        ),
        (
            "How do you handle mature timber 8 inches and wider on rural acreage?",
            "Trees 8 inches and wider are not mulched from the top down. In your building envelope or driveway, we use an excavator to take down 8-inch-plus trees, dig out the root balls, and haul the logs off; in wooded buffer zones, we mulch around mature hardwoods so they stay standing.",
        ),
        (
            "Do you buy standing timber or logging rights?",
            "We are a land clearing and forestry mulching contractor, not a commercial timber buyer. When heavy trees 8 inches and wider must be removed for your home site or road, we excavate and haul them off as part of our clearing service.",
        ),
        (
            "Can you clear across a creek on my acreage for a farm crossing?",
            "We can clear brush and access approaches up to regulated stream buffers, but any culvert installation, stream crossing, or buffer disturbance must be permitted and confirmed with Gaston County and NCDEQ first.",
        ),
        (
            "How long does it take to clear 5 acres in Gastonia?",
            "Depending on whether the 5 acres are being forestry mulched for understory cleanup or fully cleared with an excavator for building and pasture, most 5-acre jobs take between three and seven working days.",
        ),
    ],
    "cta_h2": "Ready to walk your Gastonia acreage?",
    "cta_sub": "Call (704) 397-3652 or use the form above to schedule a free on-site walk-through of your tract.",
}

COMMERCIAL_CLEARING_DATA = {
    "slug": "commercial-land-clearing-gastonia-nc",
    "service_name": "Commercial Land Clearing",
    "city": "Gastonia",
    "city_slug": "gastonia-nc",
    "silo_key": "land",
    "form_option": "Land Clearing",
    "title": "Commercial Land Clearing Gastonia NC | Site Prep & Lot Prep",
    "meta_desc": (
        "Commercial land clearing, lot prep & sustainable site prep in Gastonia, NC along I-85, US-321 & Franklin Blvd. "
        "Insured local crew. Free estimates: (704) 397-3652."
    ),
    "og_image": "finished-site-prep",
    "hero_image": "finished-site-prep",
    "breadcrumbs": [
        ("Home", ""),
        ("Land Clearing in Gastonia, NC", "land-clearing-gastonia-nc"),
        ("Commercial Land Clearing in Gastonia, NC", "commercial-land-clearing-gastonia-nc"),
    ],
    "eyebrow": "COMMERCIAL PARCELS, BUILDERS & DEVELOPERS",
    "h1": "Commercial Land Clearing Gastonia NC",
    "hero_lead": [
        "When you have a larger wooded tract, a commercial lot, or a builder project in Gastonia, North Carolina, you want a crew that clears what needs to go without wrecking the rest of the property. We handle commercial land clearing, lot prep, and light site prep for local business owners, developers, and contractors across Gaston County.",
        "We care about land preservation and sustainable clearing. From commercial corners along Franklin Boulevard, Cox Road, and Wilkinson Boulevard to larger wooded acreage off US-321 and I-85, Josh meets you on site to walk your staked lines and give you a straight written quote.",
    ],
    "hero_checks": [
        "Sustainable clearing that respects tree-save & buffer zones",
        "Cleared strictly to your staked property & project lines",
        "Insured local crew with COI ready for owners & contractors",
        "Josh walks your site with you for a straight written quote",
    ],
    "form_title": "Request a Commercial Land Clearing Quote",
    "form_sub": "Tell us where your commercial property is in Gastonia. Josh will walk the site with you and send a clear written quote.",
    "notes_label": "Project scope, parcel location & schedule",
    "notes_ph": "Commercial lot, large wooded acreage, business use, target start date...",
    "trust_fourth": ("Sustainable Site Prep", "Protects the land while clearing what needs to go"),
    "process_eyebrow": "HOW COMMERCIAL CLEARING WORKS",
    "process_h2": "What Our Commercial Land Clearing Process Is",
    "process_intro": (
        "We keep commercial projects and large-acreage clear-outs simple for property owners and contractors in Gastonia."
    ),
    "steps": [
        (
            "Site Walk With Josh",
            "Josh meets you or your builder on the property in Gastonia (a quick photo beforehand helps, never required). Together you walk your staked lines, buffer trees, and entry point.",
        ),
        (
            "Clear Written Quote & COI",
            "You get a straight written quote covering brush mulching, heavy timber removal, and haul-off if needed, along with our proof of insurance.",
        ),
        (
            "Clean, Careful Clearing",
            "Our compact track loader and CAT forestry mulcher clears brush and saplings inside your lines, while our excavator handles trees 8 inches and wider where full removal is needed.",
        ),
        (
            "Final Site Walk-Through",
            "We walk the cleared property with you before we load up to make sure your buffers, boundaries, and access lanes look right.",
        ),
    ],
    "process_after": (
        "We also clear overgrown commercial holding lots in Gastonia so real estate agents, engineers, "
        "and buyers can walk the land comfortably before site development starts."
    ),
    "areas_eyebrow": "GASTON COUNTY COMMERCIAL CLEARING",
    "areas_h2": "Where We Serve",
    "areas_intro": (
        "View our main Gastonia land clearing page or explore commercial land clearing across surrounding Gaston County corridors."
    ),
    "where_we_serve_cards": lib.sub_pillar_wws_cards("land", "commercial-land-clearing", "Commercial Land Clearing"),
    "depth_eyebrow": "COMMERCIAL LAND CLEARING IN GASTONIA",
    "depth_h2": "Sustainable Commercial Projects, Lot Prep & Large-Acreage Clearing",
    "depth_prose_html": """            <h3>Protecting the Land While Clearing Commercial Properties in Gastonia</h3>
            <p>Whether you own a commercial lot along Franklin Boulevard, New Hope Road, or Bessemer City Road, or a large wooded tract near US-321 and I-85, good site prep starts with respect for the land. Most commercial jobs in Gastonia, North Carolina have strict tree-save zones, street buffers, and neighbor lines. Knocking down trees outside your stakes can bring city fines or slow down your whole project.</p>
            <p>We care about land preservation. We work closely with business owners, landowners, and local contractors on bigger acreage and commercial projects to clear what needs to go in a clean, sustainable way. Josh walks every stake and ribbon with you first so the trees you want to keep stay safe and undamaged.</p>

            <h3>Pre-Development Access &amp; Lot Prep Before Building</h3>
            <p>Long before building starts on a wooded property in Gaston County, surveyors, engineers, and buyers need to walk the ground. When a commercial tract is choked with thick brush, tangled vines, and volunteer pines, crews lose days fighting through the woods just to see the land.</p>
            <p>For early lot prep and site development, our compact track loader and CAT forestry mulcher opens clean paths, boundary lines, and clear views without ripping up the soil. The wood mulch stays on the forest floor to help stop erosion, and buyers or crews can walk the property right away.</p>

            <h3>Full Clearing for Building Sites, Parking Areas &amp; Larger Acreage</h3>
            <p>When a commercial job is ready for full construction, surface mulching is only part of the work. Under future buildings, parking lots, and driveways, standing trees and buried roots have to come out cleanly so your next contractor has solid ground to work with.</p>
            <p>We clear brush and saplings under 8 inches with our CAT forestry mulcher and bring in an excavator for <strong>trees 8 inches in diameter and wider</strong>. We take down heavy timber safely, pull root balls where needed, and haul logs off the property. That keeps your job smoke-free with zero burn piles along busy Gastonia roads or near a neighboring home.</p>

            <h3>Working With Local Contractors &amp; Business Owners</h3>
            <p>Whether you are opening up family-owned land for a future business use, clearing a commercial lot, or teaming up as a contractor on a big wooded tract in North Carolina, we are glad to take on the work. For private commercial drives and easements we work straight for the owner or builder; on public utility corridors we work as a clearing subcontractor under the prime crew.</p>

            <h3>Local Permits, Tree Buffers &amp; Utility Checks (Confirm Locally)</h3>
            <p>Commercial projects in Gastonia and Gaston County follow city, county, and state rules. Always confirm the exact rules for your job before clearing starts:</p>
            <ul>
              <li><span class="ui-strong">One-Acre Erosion Rules:</span> Bare-earth clearing over one acre in North Carolina usually requires an erosion plan through <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a> or the local office. Make sure silt fencing and entry lanes are set per your plan before stump work starts.</li>
              <li><span class="ui-strong">City Tree Buffers:</span> Projects inside <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a> limits or <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a> often save healthy trees along streets and near a neighboring home. We keep our tracks completely out of those save zones.</li>
              <li><span class="ui-strong">Creek &amp; River Buffers:</span> Tracts draining toward the South Fork Catawba River or local creeks must keep required green buffers under state and <a href="https://www.duke-energy.com/community/lakes/services" target="_blank" rel="noopener">Duke Energy Lake Services</a> rules.</li>
              <li><span class="ui-strong">Utility Locates:</span> Busy roads like Franklin Boulevard, Cox Road, and US-321 carry buried gas, water, fiber, and power lines. Always confirm <a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a> locates before any digging or stump removal.</li>
            </ul>

            <h3>What Is Included in Your Commercial Clearing Quote</h3>
            <p>Every commercial quote covers Josh walking the property with you, proof of insurance, bringing our compact track loader on site, clean mechanical brush and timber clearing inside your staked lines, stump removal and haul-off where needed, and a final walk-through together.</p>
            <p>We keep our scope plain and honest: we do not do mass grading, dirt hauling, paving, or foundation excavation; we do not offer invasive species or kudzu spray programs; and we never use herbicides. <strong>We clear your commercial property cleanly and hand it off ready for your next crew.</strong></p>""",
    "figures": [
        (
            "work-in-progress",
            "Tracked clearing machine working on a commercial parcel in Gastonia within staked silt-fence limits",
            "FIELD PHOTO · Commercial footprint cleared to bare dirt within staked limits of disturbance.",
        ),
        (
            "ctl-mulcher-mountain-clearing-haul-off",
            "Tracked mulcher and roll-off container staged for debris haul-off on a Gaston County clearing job",
            "FIELD PHOTO · Mechanical clearing and timber haul-off with zero open burning.",
        ),
    ],
    "callout_title": "Need a clearing bid on a Gastonia commercial site?",
    "callout_text": (
        "Call (704) 397-3652 or send over the parcel address. We will walk the staked limits with you "
        "and provide a firm written proposal."
    ),
    "why_eyebrow": "WHY BUILDERS & GCs WORK WITH US",
    "why_h2": "Why Commercial Contractors & Owners Choose Us in Gastonia",
    "reasons": [
        (
            "Strict Adherence to Staked Limits",
            "We respect your surveyor's stakes, silt-fence offsets, and tree-save zones so you never face buffer violations.",
        ),
        (
            "Zero Open Burning Along Busy Corridors",
            "We mulch smaller growth and haul off heavy 8-inch-plus timber so smoke never impacts nearby businesses or traffic on I-85 or US-74.",
        ),
        (
            "Fast Pre-Development Access",
            "Need geotech rigs or surveyors on an overgrown parcel next week? We can mulch access lanes without triggering bare-earth grubbing.",
        ),
        (
            "Owner in the Cab",
            "Direct communication with the decision-maker on site means faster turnarounds and zero crew no-shows.",
        ),
    ],
    "why_copy": (
        "On commercial jobs from one-acre retail pads to multi-acre industrial tracts in Gastonia, our job is to make your grading contractor's "
        "first day effortless: all specified timber down, root balls pulled from structural zones, logs hauled off, and buffers left clean."
    ),
    "faq_eyebrow": "COMMERCIAL LAND CLEARING Q&A",
    "faq_h2": "Gastonia Commercial Land Clearing FAQs",
    "faqs": [
        (
            "What is the typical cost per acre for commercial land clearing in Gastonia, NC?",
            "Our planning range for full-acreage commercial clearing in Gaston County is $2,000 - $8,000 per acre depending on timber density, how many trees are 8 inches or wider, slope, and site access. Stump extraction and timber haul-off are itemized clearly after we walk the parcel and review your site plan.",
        ),
        (
            "Can you provide a Certificate of Insurance (COI) for our general contractor or owner?",
            "Yes. We are fully insured and promptly provide a Certificate of Insurance before mobilizing to any commercial jobsite in Gastonia or Gaston County.",
        ),
        (
            "Can you clear access lanes for geotechnical boring rigs and surveyors before our grading permit is issued?",
            "Yes. Using low-ground-pressure tracked forestry mulchers, we can cut narrow access lanes and sightlines through brush and saplings while leaving roots and soil undisturbed for your pre-construction engineering team.",
        ),
        (
            "Do you remove stumps and root balls under future commercial buildings and parking lots?",
            "Yes. Wherever buildings, concrete aprons, or asphalt parking lots are planned, we use an excavator to extract the full stump and root ball and haul the material off site so your grading crew has clean subgrade soil.",
        ),
        (
            "Do you handle mass grading, stone base, or silt fence installation?",
            "No. We specialize strictly in mechanical land clearing, forestry mulching, tree removal, and stump extraction. We coordinate directly with your grading and erosion-control contractor for a smooth hand-off.",
        ),
        (
            "How do you protect required tree-save buffers on City of Gastonia commercial sites?",
            "We walk the staked tree-save fencing with your superintendent before starting, fell all timber away from the buffer canopy, and keep heavy tracks out of the critical root zone.",
        ),
        (
            "Can you clear overgrown commercial holding lots for real estate listing photos and buyer tours?",
            "Yes. Underbrush mulching and overgrowth cleanup is one of the highest-return ways to make a wooded commercial parcel on Franklin Boulevard, Cox Road, or US-321 walkable and visible from the road.",
        ),
        (
            "Do you clear public utility or pipeline rights-of-way?",
            "We clear private commercial easements and access roads directly for property owners and developers. On utility, water, sewer, or pipeline corridors, we work as a subcontractor to the prime contractor.",
        ),
    ],
    "cta_h2": "Need a commercial clearing crew in Gastonia?",
    "cta_sub": "Call (704) 397-3652 directly or submit the form above to schedule an on-site walk-through.",
}

DRIVEWAY_CLEARING_DATA = {
    "slug": "driveway-clearing-gastonia-nc",
    "service_name": "Driveway & Access Road Clearing",
    "city": "Gastonia",
    "city_slug": "gastonia-nc",
    "silo_key": "land",
    "form_option": "Land Clearing",
    "title": "Driveway & Access Road Clearing in Gastonia, NC | New Driveways & Access Lanes",
    "meta_desc": (
        "Driveway & access road clearing in Gastonia, NC for new home builds, rural acreage & private easements. "
        "Stumps pulled, canopy opened. Free estimates: (704) 397-3652."
    ),
    "og_image": "work-in-progress",
    "hero_image": "work-in-progress",
    "breadcrumbs": [
        ("Home", ""),
        ("Land Clearing in Gastonia, NC", "land-clearing-gastonia-nc"),
        ("Driveway & Access Road Clearing in Gastonia, NC", "driveway-clearing-gastonia-nc"),
    ],
    "eyebrow": "NEW DRIVEWAYS, FARM LANES & ACCESS EASEMENTS",
    "h1": "Driveway & Access Road Clearing in Gastonia, NC",
    "hero_lead": [
        "Before a well driller, concrete truck, or lumber delivery can reach your home site in Gastonia, you need a wide, stump-free driveway corridor with enough overhead and side clearance for heavy trucks. We clear new residential driveways, long rural access roads, and private easement lanes across Gastonia and Gaston County.",
        "Whether you are punching a 150-foot driveway through thick pines off Union Road, opening a quarter-mile farm road south of Chapel Grove, or reclaiming an overgrown shared easement near Dallas, we walk the route with you first and clear it to the exact width and finish your grader needs.",
    ],
    "hero_checks": [
        "Root balls pulled completely out of the roadbed",
        "Cleared wide & high enough for dump trucks & drill rigs",
        "No pre-cleared path needed — we cut from the road in",
        "100% mechanical clearing — ready for stone & grading",
    ],
    "form_title": "Get a Free Driveway Clearing Estimate",
    "form_sub": "Tell us where your property is in Gastonia and roughly how long the driveway or access road will be.",
    "notes_label": "Driveway length, width & current cover",
    "notes_ph": "Approx. length in feet, new cut through woods vs. widening an old lane, trees to remove...",
    "trust_fourth": ("Solid Roadbed Prep", "Root balls extracted so gravel & concrete won't sink"),
    "process_eyebrow": "HOW DRIVEWAY CLEARING WORKS",
    "process_h2": "What Our Driveway & Access Road Clearing Process Is",
    "process_intro": (
        "A good driveway starts with the right route and a roadbed free of buried wood. "
        "Here is how we clear driveways and access lanes in Gastonia."
    ),
    "steps": [
        (
            "Walk & Flag the Centerline",
            "We walk the proposed driveway route with you in Gastonia from the road frontage to the building site, checking sight distance at the entrance, side slopes, drainage swales, and trees worth curving around.",
        ),
        (
            "Written Corridor Quote",
            "You get a firm written price for the agreed length and width (including shoulder ditch room and overhead canopy clearance), plus root-ball extraction and log haul-off.",
        ),
        (
            "Mulching, Tree Removal & Stump Grubbing",
            "Our tracked mulcher opens the initial corridor from the road ditch in, and our excavator takes down trees 8 inches and wider, digs every root ball out of the travel lane, and hauls off the timber.",
        ),
        (
            "Final Corridor Walk & Grader Hand-Off",
            "We walk the opened roadbed with you to confirm width, turning radius, and stump removal so your grading contractor can immediately cut ditches and lay stone.",
        ),
    ],
    "process_after": (
        "Most residential driveway corridors in Gastonia (100 to 500 feet long) are cleared and stumped in one to two working days."
    ),
    "areas_eyebrow": "GASTON COUNTY DRIVEWAY CLEARING",
    "areas_h2": "Where We Serve",
    "areas_intro": (
        "See our main Gastonia land clearing page or check driveway and access road clearing in neighboring Gaston County towns."
    ),
    "where_we_serve_cards": lib.sub_pillar_wws_cards("land", "driveway-clearing", "Driveway & Access Road Clearing"),
    "depth_eyebrow": "DRIVEWAY CORRIDOR FIELD GUIDE",
    "depth_h2": "Clearing New Driveways & Rural Access Lanes in Gastonia Without Future Soft Spots",
    "depth_prose_html": """            <h3>Why You Cannot Leave Stumps Under a Driveway</h3>
            <p>The most common mistake on a new rural driveway in Gaston County is cutting the trees flush with the dirt, spreading gravel on top, and calling it a road. That works for about two winters. As soon as the buried pine or sweetgum stumps start rotting beneath the stone base, Piedmont red clay saturates into the void and the first heavy delivery truck punches deep ruts right through your driveway.</p>
            <p>When we clear a new driveway or permanent access road in Gastonia, we clear it for structural longevity. Underbrush and saplings along the outer shoulders can be forestry mulched to hold the side banks, but across the actual travel lane and ditch line, we use an excavator to uproot trees 8 inches and wider and dig out the entire root ball. Leaving a wood-free clay subgrade means your grading contractor can crown the roadbed and compact stone once instead of fixing sinkholes every spring.</p>

            <h3>How Wide Should You Clear a New Driveway Corridor?</h3>
            <p>A finished residential driveway surface in Gastonia is often ten to twelve feet wide, but clearing only twelve feet through the woods is never enough during construction. Concrete mixers, well-drilling rigs, truss trailers, and fire apparatus need side room for mirrors, ditching, and curves, plus fourteen feet or more of vertical canopy clearance so overhanging oak limbs do not rip exhaust stacks or cab roofs.</p>
            <p>On most wooded parcels off Robinson Road, New Hope Road, and out toward Crowders Creek, we recommend clearing an eighteen-to-twenty-four-foot corridor: twelve feet for the roadbed plus three to six feet on each side for drainage swales, sunlight (so red clay dries out after rain), and utility trenching.</p>

            <h3>Widening &amp; Reclaiming Overgrown Farm Lanes and Easements</h3>
            <p>Not every driveway job is a brand-new cut through virgin timber. Across Gaston County, hundreds of existing gravel drives, shared private easements, and old logging roads have slowly narrowed over the years as sweetgum limbs, privet hedges, and briars lean inward from both sides. Eventually, brush scratches the paint on every truck that drives in, sunlight cannot reach the gravel, and mud holes never dry out.</p>
            <p>For overgrown existing driveways and private access easements, our tracked forestry mulcher works down both shoulders &mdash; grinding back the encroaching brush and sapling wall four to eight feet on each side and opening the canopy without disturbing your existing gravel base.</p>

            <h3>Sight Distance, Culverts &amp; Utility Rules at the Road Entrance (Confirm Locally)</h3>
            <p>Where your new driveway meets a public street in Gastonia or a state road in Gaston County, several local rules come into play. Always confirm requirements with the city, county, or NCDOT before work starts:</p>
            <ul>
              <li><strong>Driveway Permits &amp; Sight Distance:</strong> Connecting a new driveway to a City of Gastonia street requires approval from the <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a>, while state-maintained secondary roads in <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a> fall under NCDOT driveway and culvert rules. Clearing brush along the road frontage to provide safe left-and-right sight distance is often step one.</li>
              <li><strong>Ditches &amp; Stream Crossings:</strong> Roadside ditches usually require a properly sized driveway culvert installed by your grading contractor. If your access road crosses a blue-line creek or South Fork tributary, stream buffer rules under <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a> apply.</li>
              <li><strong>Roadside Utility Lines:</strong> Water mains, gas lines, and buried fiber almost always run parallel to the road ditch right where your driveway entrance starts. Always call <a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a> before we dig out entrance stumps.</li>
            </ul>

            <h3>What Is Included &mdash; and What We Do Not Do</h3>
            <p>Our driveway clearing quote covers walking and flagging the route with you, cutting in from the road (no pre-cleared gap required), mulching shoulder brush, excavating and hauling off trees 8 inches and wider, pulling root balls from the roadbed, and a final walk-through.</p>
            <p>We do not perform roadbed grading, ditch cutting, culvert pipe installation, gravel hauling/spreading, or asphalt/concrete paving; and we never apply herbicides. <strong>We clear and stump the corridor cleanly, then hand it off to your grading or paving contractor.</strong></p>""",
    "figures": [
        (
            "ctl-mulcher-cleared-lot-excavator",
            "Tracked mulcher and excavator opening a new driveway corridor and home site in Gastonia, NC",
            "FIELD PHOTO · Cutting a new residential driveway corridor with full root-ball extraction.",
        ),
        (
            "after-land-clearing",
            "Opened woodland access lane and driveway shoulder in Gaston County after mulching",
            "FIELD PHOTO · Overgrown shoulders pushed back to let sunlight dry the roadbed.",
        ),
    ],
    "callout_title": "Need a driveway cut into your wooded lot?",
    "callout_text": (
        "Let us walk the route from the road to your house site in Gastonia. "
        "We will flag the centerline together and give you a firm written price."
    ),
    "why_eyebrow": "WHY HIRE US FOR DRIVEWAY CLEARING",
    "why_h2": "Why Gastonia Owners Choose Us for Driveway & Access Clearing",
    "reasons": [
        (
            "Root Balls Pulled From the Roadbed",
            "We dig stumps and roots completely out of the travel lane with an excavator so your gravel or concrete drive never settles over rotting wood.",
        ),
        (
            "Cut Straight From the Road Ditch",
            "Even if your road frontage is a solid wall of pines and briars, our tracked machines cut their own entrance without needing a pre-cleared gap.",
        ),
        (
            "Curved Routes That Save Trophy Trees",
            "During our walk-through, we help you lay out gentle curves that dodge big white oaks and rock outcrops while keeping truck access easy.",
        ),
        (
            "Shoulder Mulching Holds Red Clay Banks",
            "We leave shredded wood mulch along the outer side slopes so rain does not wash clay into your new driveway ditches.",
        ),
    ],
    "why_copy": (
        "Whether you need a short suburban driveway cleared for a builder in Gastonia or a thousand-foot private easement opened up "
        "for a rural homestead, we leave a clean, wide, stump-free corridor ready for your stone and grading crew."
    ),
    "faq_eyebrow": "DRIVEWAY CLEARING Q&A",
    "faq_h2": "Gastonia Driveway & Access Road Clearing FAQs",
    "faqs": [
        (
            "How much does it cost to clear a new driveway through the woods in Gastonia, NC?",
            "Driveway clearing is priced by the length, width, tree size (especially how many trees are 8 inches or wider), slope, and whether root balls are being pulled and hauled off. While full-acreage clearing runs $2,000 - $8,000 per acre, narrow corridors like driveways are quoted as a flat project price after we walk the centerline with you.",
        ),
        (
            "Do you lay gravel, install culvert pipes, or grade the driveway?",
            "No. We handle the tree clearing, brush mulching, and stump/root-ball removal along the driveway corridor, then hand the clean path off to your grading or driveway contractor for culvert installation, ditching, and stone.",
        ),
        (
            "How wide do you clear for a new residential driveway?",
            "Most builders and homeowners in Gastonia have us clear an 18-to-24-foot corridor for a 10-to-12-foot finished driveway. That extra width gives room for side ditches, utility trenches, and wide construction trucks.",
        ),
        (
            "Can you widen an existing gravel driveway that has grown in with limbs and brush?",
            "Yes. Our tracked forestry mulcher is ideal for pushing back overgrown driveway shoulders and low-hanging sapling growth along farm lanes and private easements without tearing up your existing gravel.",
        ),
        (
            "Do you remove the stumps in a new driveway or just grind them?",
            "For a permanent driveway where gravel, asphalt, or concrete will be laid, we strongly recommend pulling the full stump and root ball out with an excavator rather than grinding in place, so rotting wood never creates sinkholes in the roadbed.",
        ),
        (
            "Can you clear a driveway entrance to improve sight distance at the road?",
            "Yes. We frequently clear overgrown road frontages in Gastonia so drivers pulling out of a driveway have a clear view in both directions.",
        ),
        (
            "What if my driveway shares a private access easement with neighbors?",
            "We clear private driveway easements directly for property owners. Just confirm that your recorded easement grants access and maintenance rights along the corridor before we start.",
        ),
        (
            "How long does it take to clear a 300-foot driveway in Gastonia?",
            "Most 200-to-400-foot wooded driveways in Gastonia take one to two working days to fell the timber, pull the root balls, mulch the shoulders, and haul off the logs.",
        ),
    ],
    "cta_h2": "Ready to open up your driveway route in Gastonia?",
    "cta_sub": "Call (704) 397-3652 or fill out the form above for a free on-site driveway clearing walk-through.",
}

OUTBUILDING_CLEARING_DATA = {
    "slug": "outbuilding-site-clearing-gastonia-nc",
    "service_name": "Clearing for Pools, Barns & Outbuildings",
    "city": "Gastonia",
    "city_slug": "gastonia-nc",
    "silo_key": "land",
    "form_option": "Land Clearing",
    "title": "Site Clearing Gastonia NC | Pools, Barns & Outbuildings",
    "meta_desc": (
        "Site clearing & lot prep in Gastonia, NC for pools, barns, shops & detached garages. "
        "Careful work around your home & yard. Free estimates: (704) 397-3652."
    ),
    "og_image": "ctl-mulcher-mountain-clearing-haul-off",
    "hero_image": "ctl-mulcher-mountain-clearing-haul-off",
    "breadcrumbs": [
        ("Home", ""),
        ("Land Clearing in Gastonia, NC", "land-clearing-gastonia-nc"),
        ("Clearing for Pools, Barns & Outbuildings in Gastonia, NC", "outbuilding-site-clearing-gastonia-nc"),
    ],
    "eyebrow": "POOLS, SHOPS, POLE BARNS & DETACHED GARAGES",
    "h1": "Site Clearing Gastonia NC",
    "hero_lead": [
        "Adding a swimming pool, metal workshop, detached garage, or barn on your Gastonia home property often means pushing back the backyard woods line or clearing a wooded corner of your rural land. You want the brush, trees, and roots cleanly cleared out of your building site without tearing up your yard, driveway, or septic system.",
        "We offer careful site clearing services and lot prep for pools, barns, sheds, and shops across Gastonia and Gaston County. Josh meets you on site to walk your staked corners (a quick photo ahead of time helps, never required) and gives you a straight written quote.",
    ],
    "hero_checks": [
        "Complete stump & root removal under slabs, barns & pools",
        "Clean woodland edge finished with our CAT forestry mulcher",
        "Careful around your existing house, lawn & septic lines",
        "Josh walks your building site first for a clear quote",
    ],
    "form_title": "Get a Free Site Clearing Quote",
    "form_sub": "Tell us what you are planning on your Gastonia property. Josh will walk the spot with you and give you a straight written quote.",
    "notes_label": "What are you building & what needs to be cleared?",
    "notes_ph": "In-ground pool, 30x40 shop, pole barn, pushing back backyard woods, approximate size...",
    "trust_fourth": ("Careful Around Your Home", "Lawn-friendly access & clean building site prep"),
    "process_eyebrow": "HOW OUTBUILDING & POOL SITE CLEARING WORKS",
    "process_h2": "What Our Site Clearing Process Is",
    "process_intro": (
        "When you already live in the house, clearing a spot for a pool, barn, or shop takes extra care around your yard and utilities."
    ),
    "steps": [
        (
            "Walk the Building Site With Josh",
            "Josh meets you at your Gastonia home wherever works best for you. Together you look over your staked corners, pick the cleanest path from the street, and mark septic lines and keeper trees.",
        ),
        (
            "Straight Written Quote",
            "You get one clear written quote for your site services covering the building footprint, brush removal along the edge, root removal, and log haul-off.",
        ),
        (
            "Clearing, Stumping & Edge Mulching",
            "We handle trees 8 inches and wider with an excavator, pull root balls out of the building zone, haul logs away, and use our CAT forestry mulcher to leave the new wood line neat.",
        ),
        (
            "Final Walk-Through",
            "We walk the cleared building site with you to make sure there is plenty of room for your pool builder or concrete crew to get to work.",
        ),
    ],
    "process_after": (
        "Most backyard pool sites, shop spots, and barn clearings in Gastonia wrap up in one to two days."
    ),
    "areas_eyebrow": "GASTON COUNTY OUTBUILDING & POOL CLEARING",
    "areas_h2": "Where We Serve",
    "areas_intro": (
        "Return to our main Gastonia land clearing guide or view pool, barn, and outbuilding site clearing in neighboring Gaston County towns."
    ),
    "where_we_serve_cards": lib.sub_pillar_wws_cards("land", "outbuilding-site-clearing", "Clearing for Pools, Barns & Outbuildings"),
    "depth_eyebrow": "POOL, SHOP & BARN SITE CLEARING GUIDE",
    "depth_h2": "Clean Building Site Prep for Pools, Workshops & Barns in Gastonia",
    "depth_prose_html": """            <h3>Site Prep for Backyard Swimming Pools in Gastonia</h3>
            <p>When you plan a new pool behind your house in Gardner Park, Robinwood, or off New Hope Road, clearing just the water shape is never enough. Your pool crew needs room around the edge for equipment, decking, and a fence. Plus, pushing tall pines and sweetgums back keeps needles out of your skimmer and lets warm afternoon sun hit the water.</p>
            <p>Our site clearing services open up the exact footprint you need. We pull trees 8 inches and wider along with their roots out of the pool zone, haul the logs off, and use our compact track loader and CAT forestry mulcher to clean up the new woods edge so your backyard looks great from the porch.</p>

            <h3>Lot Prep for Detached Garages, Metal Shops &amp; Rural Barns</h3>
            <p>Across the one-to-ten-acre rural lots off Union Road, Robinson Road, and south toward Chapel Grove and Crowders Creek, metal shops, garages, and barns are a favorite upgrade. Often the flattest spot sits right inside the woods line where brush, saplings, and pines have grown up over the years.</p>
            <p>For concrete slabs and pole barns, good site preparation means clearing both the building site and the drive leading to the doors. We pull stumps and roots out of the slab area so your concrete crew is not fighting buried wood when they start work. If you also want trail clearing or brush removal into the woods behind the barn, we can handle that on the same visit.</p>

            <h3>Protecting Your House, Yard &amp; Septic System</h3>
            <p>Working on a lot where you already live is very different from clearing raw land. You have a finished house, a driveway, grass, and a septic field to protect. One bad turn on wet ground or driving heavy iron over septic lines can cause expensive damage.</p>
            <p>Before we unload at your home, Josh walks the exact path from the street to your backyard work area. We stay completely off your septic tank and drain lines, use rubber-tracked machines that go easy on grass, and wait for dry ground after heavy rain.</p>

            <h3>Setbacks, Local Rules &amp; NC 811 Checks (Confirm Locally)</h3>
            <p>Pools, barns, and detached shops follow local setback rules in Gastonia and Gaston County. Always check with the city or county before your clearing work starts:</p>
            <ul>
              <li><span class="ui-strong">Property Line Setbacks:</span> Both the <a href="https://www.gastonianc.gov/" target="_blank" rel="noopener">City of Gastonia</a> and <a href="https://www.gastongov.com/" target="_blank" rel="noopener">Gaston County</a> have rules on how close a pool, shop, or barn can sit to property lines, wells, and septic tanks. Staking your corners ahead of time keeps our work right where it belongs.</li>
              <li><span class="ui-strong">Creek &amp; Watershed Rules:</span> If your land sits near a creek or the South Fork Catawba River, check local buffer rules through the county or <a href="https://www.deq.nc.gov/" target="_blank" rel="noopener">NCDEQ</a>.</li>
              <li><span class="ui-strong">Buried Yard Lines:</span> Backyards often hide power lines to sheds, water lines, or gas lines. Call <a href="https://nc811.org/" target="_blank" rel="noopener">NC 811</a> before any stump work starts and point out any private lines during your walk with Josh.</li>
            </ul>

            <h3>What Is Included in Your Site Clearing Quote</h3>
            <p>Every written quote covers Josh walking your yard or rural site with you, bringing our equipment on site, 100% mechanical brush removal and mulching, excavator removal and haul-off for trees 8 inches and wider, stump removal in the building zone, and a final walk-through. Cost varies by tree count and access, which is why we always walk it first.</p>
            <p>We keep our services honest: we do not dig swimming pools, pour concrete slabs, build house pads, or do finish grading; we do not offer kudzu or invasive species spray programs; and we never use herbicides. <strong>We clear your building site cleanly and hand it off ready for your builder.</strong></p>""",
    "figures": [
        (
            "full-lot-clearing",
            "Cleared backyard footprint in Gastonia, NC ready for a detached workshop or swimming pool",
            "FIELD PHOTO · Backyard tree line pushed back and stumped clean for an outbuilding pad.",
        ),
        (
            "finished-site-prep",
            "Clean red-clay building pad behind a Gaston County home after root-ball removal",
            "FIELD PHOTO · Bare-earth footprint ready for your pool builder or concrete crew.",
        ),
    ],
    "callout_title": "Planning a pool, barn, or shop in Gastonia?",
    "callout_text": (
        "Show us where you want it staked in the yard. We will walk the access and tree line with you "
        "and give you a straight written price."
    ),
    "why_eyebrow": "WHY HOMEOWNERS TRUST US IN THEIR YARDS",
    "why_h2": "Why Gastonia Homeowners Choose Us for Pool & Outbuilding Clearing",
    "reasons": [
        (
            "Zero Buried Stumps Under Your Slab or Deck",
            "We pull root balls completely out of the ground with an excavator so your new concrete shop floor or pool patio never settles.",
        ),
        (
            "Septic & Driveway Protection",
            "We map out your septic field and entry path before unloading so your existing yard stays protected.",
        ),
        (
            "Clean Woodland Edge Finish",
            "When we push back your tree line, we mulch the new edge cleanly instead of leaving a ragged wall of pushed-over brush.",
        ),
        (
            "Small Backyard Jobs Welcome",
            "You do not need a multi-acre project — clearing a 40x60 shop site or pushing back a pool tree line is right in our wheelhouse.",
        ),
    ],
    "why_copy": (
        "Pushing back the woods for a pool, barn, or detached garage is one of the best ways to get more use out of the Gastonia land you already own. "
        "We get in, clear and stump the footprint cleanly, haul off the heavy logs, and leave the site ready for your builder."
    ),
    "faq_eyebrow": "POOL & OUTBUILDING CLEARING Q&A",
    "faq_h2": "Gastonia Pool, Barn & Outbuilding Clearing FAQs",
    "faqs": [
        (
            "How much does it cost to clear a spot for a pool, shop, or barn in Gastonia?",
            "While full-acreage clearing runs $2,000 - $8,000 per acre, smaller footprints for pools, detached garages, and pole barns are priced by the job based on how many trees 8 inches and wider need to be excavated and hauled off, backyard access, and stump removal. We give a firm written quote after a free on-site walk-through.",
        ),
        (
            "Do you pull the stumps out or grind them for a metal building or pool?",
            "For any concrete slab, pole barn, or swimming pool patio, we pull the entire stump and root ball out with an excavator rather than grinding in place. Grinding leaves decaying roots in the ground that can cause concrete slabs and pool decks to crack and sink.",
        ),
        (
            "Do you level the dirt or build the pad for the barn or pool?",
            "No. We do not perform finish grading, pad compaction, or pool excavation. We remove all trees, brush, and root balls from the footprint and hand the clean ground off to your pool builder or grading contractor.",
        ),
        (
            "How much extra room should I clear around a new swimming pool or workshop?",
            "Most pool builders and concrete crews in Gastonia need at least 10 to 15 feet of clear working room beyond the slab or pool edge for equipment access and decking, and many homeowners push the pine line back 25 to 40 feet to keep needles and shade off the pool.",
        ),
        (
            "Can your equipment fit into my fenced backyard in Gastonia?",
            "Our tracked mulcher and excavator can work through standard wide yard gates or a temporarily removed fence panel, and if the back of your lot borders woods, we can cut our own access path in.",
        ),
        (
            "Will your machines damage my septic tank or drain lines?",
            "During our initial walk-through, we locate your septic tank and drainfield so we can route our tracked machines completely around them.",
        ),
        (
            "What happens to the large trees you take down for my shop or pool?",
            "For trees 8 inches and wider, we bring an excavator to take them down safely and haul the logs and root balls off your property so you are not left with a pile of trunks in your yard.",
        ),
        (
            "How long does it take to clear a backyard shop or pool site?",
            "Most residential pool, garage, and barn footprints in Gastonia are cleared, stumped, and hauled off in one to two working days.",
        ),
    ],
    "cta_h2": "Ready to clear a spot for your pool, shop, or barn in Gastonia?",
    "cta_sub": "Call (704) 397-3652 or submit the form above for a free on-site walk-through and written quote.",
}

LAND_SUB_PAGES = [
    LOT_CLEARING_DATA,
    ACREAGE_CLEARING_DATA,
    COMMERCIAL_CLEARING_DATA,
    DRIVEWAY_CLEARING_DATA,
    OUTBUILDING_CLEARING_DATA,
]


def run():
    for d in LAND_SUB_PAGES:
        html = lib.render_service_page(d)
        out = lib.write_page(d["slug"], html)
        print(f"Built {out}")
    lib.sync_sitemap()


if __name__ == "__main__":
    run()
