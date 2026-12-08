"""Central configuration and inventory for Land Clearing Gastonia (landclearinggastonia.com).
All brand, contact, service, and location constants live here — never hard-code them in templates."""
import os

REPO_ROOT = r"H:\Websites\lcgastonia"
SITE_ROOT = os.path.join(REPO_ROOT, "gastonia-land-clearing")

BRAND = "Land Clearing Gastonia"
DOMAIN = "landclearinggastonia.com"
BASE_URL = "https://landclearinggastonia.com"

MAIN_CITY = {"name": "Gastonia", "state": "NC", "slug": "gastonia-nc", "card_meta": "All of Gastonia, NC"}
COUNTY = "Gaston County"

PHONE_DISPLAY = "(704) 397-3652"
PHONE_TEL = "tel:7043973652"
PHONE_SCHEMA = "+1-704-397-3652"
PHONE_E164 = "+17043973652"

# Service-area business: no physical address anywhere
ADDRESS = None

HOURS_DISPLAY = "Mon - Sat: 7:00 AM - 6:30 PM"
HOURS_SCHEMA = "Mo-Sa 07:00-18:30"

LEAD_EMAIL = "patrick@landclearinggastonia.com"
FORM_ENDPOINT = "https://formspree.io/f/mjyyvnbo"
ANALYTICS_ID = "G-6VS1G5BXLX"   # GA4 Measurement ID (Land Clearing Gastonia)

META_DESC_SUFFIX = "Free estimates: (704) 397-3652."
ANNOUNCEMENT_TEXT = "Serving Gastonia & Gaston County, NC"

SILO_ORDER = ["land", "forestry", "brush"]

SILOS = {
    "land": {
        "name": "Land Clearing",
        "slug": "land-clearing",
        "abbr": "LC",
        "accent": "#B5532E",
        "tone": "#8E3B26",
        "buyer": "wants to build on or use the land",
        "form_option": "Land Clearing",
        "menu_desc": "Residential lots, acreage, selective clearing & driveways",
        "drawer_sub": "Lots, acreage, driveways & stumps",
        "home_blurb": "Cleared to bare ground and ready for your builder or grading contractor. Trees, brush, stumps, and root balls handled — or selective clearing if you want to keep mature oaks and shade.",
        "home_photo": "full-lot-clearing",
        "subs": [
            {"slug": "lot-clearing",              "name": "Residential Lot Clearing",                 "group": "Residential & Commercial"},
            {"slug": "acreage-clearing",          "name": "Acreage Clearing",                         "group": "Residential & Commercial"},
            {"slug": "commercial-land-clearing",  "name": "Commercial Land Clearing",                 "group": "Residential & Commercial"},
            {"slug": "selective-clearing",        "name": "Selective Clearing & Tree Preservation",   "group": "Residential & Commercial"},
            {"slug": "driveway-clearing",         "name": "Driveway & Access Road Clearing",          "group": "Specialty & Site Prep"},
            {"slug": "outbuilding-site-clearing", "name": "Clearing for Pools, Barns & Outbuildings", "group": "Specialty & Site Prep"},
            {"slug": "lakefront-lot-clearing",    "name": "Lakefront & Shoreline Lot Clearing",       "group": "Specialty & Site Prep"},
            {"slug": "stump-grinding",            "name": "Stump Grinding & Removal",                 "group": "Specialty & Site Prep"},
        ],
    },
    "forestry": {
        "name": "Forestry Mulching",
        "slug": "forestry-mulching",
        "abbr": "FM",
        "accent": "#1F3A2B",
        "tone": "#1F3A2B",
        "buyer": "wants land cleaned up and usable without burning, hauling, or soil damage",
        "form_option": "Forestry Mulching",
        "menu_desc": "Underbrush, pastures, trails & woodland thinning",
        "drawer_sub": "Underbrush, pastures, trails & woods",
        "home_blurb": "One tracked machine cuts and grinds saplings, thickets, and underbrush in place, leaving a shredded mulch layer that holds Gaston County red clay when it rains. No burn piles, no haul-off.",
        "home_photo": "forestry-mulcher-active",
        "subs": [
            {"slug": "underbrush-clearing",   "name": "Underbrush Clearing",               "group": "Land Management"},
            {"slug": "pasture-clearing",      "name": "Pasture & Field Reclamation",       "group": "Land Management"},
            {"slug": "trail-cutting",         "name": "Trail Cutting",                     "group": "Land Management"},
            {"slug": "food-plot-clearing",    "name": "Hunting Land & Food Plot Clearing", "group": "Land Management"},
            {"slug": "right-of-way-clearing", "name": "Right-of-Way & Easement Clearing",  "group": "Preservation & Safety", "form_option": "Right-of-Way Clearing"},
            {"slug": "survey-line-clearing",  "name": "Survey Line Clearing",              "group": "Preservation & Safety"},
            {"slug": "woodland-thinning",     "name": "Woodland Thinning",                 "group": "Preservation & Safety"},
            {"slug": "firebreak-clearing",    "name": "Firebreak & Fuel Reduction",        "group": "Preservation & Safety"},
        ],
    },
    "brush": {
        "name": "Brush Clearing",
        "slug": "brush-clearing",
        "abbr": "BC",
        "accent": "#C98A2B",
        "tone": "#5E7A3A",
        "buyer": "wants overgrowth gone from a lot, edge, or problem area",
        "form_option": "Brush Clearing",
        "menu_desc": "Overgrown lots, briars, fence lines, ponds & storm debris",
        "drawer_sub": "Overgrown lots, briars, ponds & storm",
        "home_blurb": "Thick briars, overgrown fence lines, choked ditch banks, and downed storm timber cleared mechanically down to ground level so you can see and use your property lines again.",
        "home_photo": "after-land-clearing",
        "subs": [
            {"slug": "overgrown-lot-cleanup",   "name": "Overgrown Lot Cleanup",               "group": "Property Maintenance"},
            {"slug": "bush-hogging",            "name": "Bush Hogging",                        "group": "Property Maintenance"},
            {"slug": "briar-clearing",          "name": "Briar & Thicket Clearing",            "group": "Property Maintenance"},
            {"slug": "fence-line-clearing",     "name": "Fence Line & Property Line Clearing", "group": "Property Maintenance"},
            {"slug": "retention-pond-clearing", "name": "Retention & Detention Pond Clearing", "group": "Drainage & Storm Cleanup"},
            {"slug": "ditch-clearing",          "name": "Ditch & Drainage Clearing",           "group": "Drainage & Storm Cleanup"},
            {"slug": "storm-debris-cleanup",    "name": "Storm Debris & Downed Tree Cleanup",  "group": "Drainage & Storm Cleanup"},
        ],
    },
}

WAVE_1_TOWNS = [
    {"name": "Belmont",       "slug": "belmont-nc",       "card_meta": "East Gaston · Catawba River",      "note": "South Point peninsula, Lake Wylie coves, and wooded lots along the Catawba."},
    {"name": "Mount Holly",   "slug": "mount-holly-nc",   "card_meta": "Northeast Gaston · Catawba River", "note": "River bluffs, Mountain Island tailrace tracts, and home sites off NC-27."},
    {"name": "Dallas",        "slug": "dallas-nc",        "card_meta": "North of Gastonia",                "note": "Historic county seat, Long Creek acreage, and rural tracts up US-321."},
    {"name": "Cramerton",     "slug": "cramerton-nc",     "card_meta": "South Fork River",                 "note": "Steep wooded ridges and riverfront parcels along the South Fork Catawba."},
    {"name": "Bessemer City", "slug": "bessemer-city-nc", "card_meta": "West of Gastonia",                 "note": "Foothill pine stands and rocky acreage stretching toward Crowders Mountain."},
    {"name": "Lowell",        "slug": "lowell-nc",        "card_meta": "East of Gastonia · South Fork",    "note": "Infill lots and residential parcels tucked between the South Fork and I-85."},
]

WAVE_2_TOWNS = [
    {"name": "Ranlo",       "slug": "ranlo-nc",       "card_meta": "Northeast of Gastonia"},
    {"name": "McAdenville", "slug": "mcadenville-nc", "card_meta": "South Fork River"},
    {"name": "Stanley",     "slug": "stanley-nc",     "card_meta": "Northern Gaston County"},
    {"name": "Cherryville", "slug": "cherryville-nc", "card_meta": "Northwest Gaston County"},
    {"name": "High Shoals", "slug": "high-shoals-nc", "card_meta": "Far North Gaston · South Fork"},
]

MOST_REQUESTED = [
    {"sub": "lot-clearing",          "code": "LOT", "label": "Residential Lot Clearing", "accent": "#B5532E"},
    {"sub": "underbrush-clearing",   "code": "UND", "label": "Underbrush Clearing",      "accent": "#5E7A3A"},
    {"sub": "overgrown-lot-cleanup", "code": "OVG", "label": "Overgrown Lot Cleanup",    "accent": "#E4A64A"},
    {"sub": "acreage-clearing",      "code": "ACR", "label": "Acreage Clearing",         "accent": "#B5532E"},
    {"sub": "pasture-clearing",      "code": "PAS", "label": "Pasture Clearing",         "accent": "#5E7A3A"},
    {"sub": "storm-debris-cleanup",  "code": "STM", "label": "Storm Debris Cleanup",     "accent": "#E4A64A"},
]

SUPPORTING = {
    "tips":       {"slug": "lot-clearing-tips",             "label": "Lot Clearing Tips"},
    "calculator": {"slug": "land-clearing-cost-calculator", "label": "Cost Calculator"},
}

LEGAL_PAGES = {"privacy-policy", "cookies-policy", "terms-and-conditions"}

IMG_SIZES = {
    "crowders-mountain":       (3000, 1185),
    "after-land-clearing":     (1600, 1200),
    "before-land-clearing":    (1600, 1200),
    "finished-site-prep":      (1600, 900),
    "forestry-mulcher-active": (1600, 900),
    "full-lot-clearing":       (1600, 1200),
    "work-in-progress":        (1600, 900),
    "ctl-mulcher-mountain-clearing":          (1184, 888),
    "ctl-mulcher-mountain-clearing-haul-off": (1184, 888),
    "ctl-mulcher-cleared-lot-excavator":      (1184, 888),
}

def pillar_slug(silo_key):
    return f"{SILOS[silo_key]['slug']}-{MAIN_CITY['slug']}"

def sub_pillar_slug(sub_slug):
    return f"{sub_slug}-{MAIN_CITY['slug']}"

def town_page_slug(silo_or_sub_slug, town_slug):
    return f"{silo_or_sub_slug}-{town_slug}"

def page_exists(slug):
    if not slug or slug == ".":
        return os.path.isfile(os.path.join(SITE_ROOT, "index.html"))
    parts = [p for p in slug.strip("/").split("/") if p]
    return os.path.isfile(os.path.join(SITE_ROOT, *parts, "index.html"))
