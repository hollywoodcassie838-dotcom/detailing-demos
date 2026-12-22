#!/usr/bin/env python3
"""Generate the showcase, 10 standalone detailing sites, and shared pages."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

FONT = {
    "Syne": "family=Syne:wght@600;700;800",
    "Outfit": "family=Outfit:wght@400;500;600;700",
    "Inter": "family=Inter:wght@400;500;600",
    "Space Grotesk": "family=Space+Grotesk:wght@500;600;700",
    "Plus Jakarta Sans": "family=Plus+Jakarta+Sans:wght@500;600;700;800",
    "Fraunces": "family=Fraunces:opsz,wght@9..144,500;9..144,700",
}

CAR = """<svg class="car-svg" viewBox="0 0 760 320" fill="none" aria-hidden="true">
<path d="M78 236c18-78 62-118 128-136l92-34c48-16 92-24 148-24h86c62 0 108 22 146 58l48 52c18 20 28 32 34 44" stroke="currentColor" stroke-width="7" stroke-linecap="round"/>
<path d="M210 168h86l28-46" stroke="currentColor" stroke-width="6" stroke-linecap="round"/>
<path d="M430 112c28 18 48 36 58 56" stroke="currentColor" stroke-width="6" stroke-linecap="round"/>
<circle cx="232" cy="238" r="36" stroke="currentColor" stroke-width="8"/>
<circle cx="232" cy="238" r="12" fill="currentColor"/>
<circle cx="586" cy="238" r="36" stroke="currentColor" stroke-width="8"/>
<circle cx="586" cy="238" r="12" fill="currentColor"/>
<path d="M268 238h282" stroke="currentColor" stroke-width="8" stroke-linecap="round"/>
<path d="M250 150h210" stroke="var(--accent)" stroke-width="7" stroke-linecap="round"/>
</svg>"""

TRUCK = """<svg class="car-svg" viewBox="0 0 760 320" fill="none" aria-hidden="true">
<path d="M70 250V150h250l40-70h150v70h150v100" stroke="currentColor" stroke-width="7" stroke-linejoin="round"/>
<path d="M360 150h70" stroke="var(--accent)" stroke-width="7" stroke-linecap="round"/>
<circle cx="190" cy="250" r="36" stroke="currentColor" stroke-width="8"/>
<circle cx="520" cy="250" r="36" stroke="currentColor" stroke-width="8"/>
<circle cx="620" cy="250" r="36" stroke="currentColor" stroke-width="8"/>
</svg>"""

BOAT = """<svg class="car-svg" viewBox="0 0 760 320" fill="none" aria-hidden="true">
<path d="M80 200h560l-40 46c-80 18-160 24-240 24s-180-10-280-40z" stroke="currentColor" stroke-width="7" stroke-linejoin="round"/>
<path d="M250 200V120h70l30 80" stroke="currentColor" stroke-width="7" stroke-linejoin="round"/>
<path d="M120 188c40-18 90-18 140 0" stroke="var(--accent)" stroke-width="6" stroke-linecap="round"/>
<path d="M80 270c60 16 140 16 200 0s140-16 220 0 150 10 200-16" stroke="var(--accent-2)" stroke-width="5" stroke-linecap="round"/>
</svg>"""

VEHICLES = {"car": CAR, "truck": TRUCK, "boat": BOAT}


def E(value):
    return escape(str(value), quote=True)


def tel(phone):
    digits = "".join(ch for ch in phone if ch.isdigit())
    if len(digits) == 10:
        digits = "1" + digits
    return "tel:+" + digits


def font_link(families):
    parts = [FONT[name] for name in families if name in FONT]
    return "https://fonts.googleapis.com/css2?" + "&".join(parts) + "&display=swap"


def stars(rating):
    if rating is None:
        return ""
    full = int(round(rating))
    return "★" * full + "☆" * (5 - full)


def stage(vehicle):
    return f'<div class="stage" aria-hidden="true"><div class="mesh"></div><div class="orb orb-a"></div><div class="orb orb-b"></div>{VEHICLES[vehicle]}<div class="sheen"></div></div>'


BUSINESSES = [
    {
        "slug": "unique-auto-detailers-dickinson-tx",
        "name": "Unique Auto Detailers",
        "city": "Dickinson", "state": "TX",
        "area": "Dickinson, Angleton, Galveston County & Brazoria County, TX",
        "phone": "(346) 218-1606",
        "email": "TheUniqueAutoDetailers@Gmail.com",
        "hours": None,
        "services": [
            "Mobile Interior & Exterior Auto Detailing",
            "Full Body Hand Wash",
            "Leather Seat Restoration & Conditioning",
            "Deep Interior Cleaning",
        ],
        "rating": 5, "reviews": 57,
        "review_line": "BestProsInTown (5.0 / 57 reviews, 100% 5-star) and Facebook (100% recommend / 29 reviews)",
        "highlights": [
            "Tagline they use: Turn Your Mess Into Its Best.",
            "Active Facebook page with posts as recently as November 2026.",
            "Reviews call out showroom before-and-after results, on-time arrival, fast replies, leather restoration, and value.",
        ],
        "headline": "Turn your mess into its best.",
        "lede": "Mobile interior and exterior detailing for Dickinson, Angleton, Galveston County, and Brazoria County. Full-body hand washes, leather restoration, and deep interior cleaning.",
        "facebook": "https://www.facebook.com/p/Unique-Auto-Detailers-100092973245194/",
        "instagram": None, "yelp": None,
        "mono": "UAD", "mark": "UNIQUE", "mark_size": "clamp(3.4rem, 16vw, 13rem)",
        "header": "pill", "hero": "split", "services_layout": "bento",
        "display": "Syne", "sans": "Outfit", "radius": "22px",
        "bg": "#0e1714", "bg2": "#16302a", "ink": "#f7f1e6", "muted": "#c9d5ce",
        "accent": "#ff5c39", "accent2": "#f0c14d", "accent_ink": "#2a0d07",
        "vehicle": "car",
        "logo": None, "logo_alt": "", "logo_class": "",
        "logo_real": None,
        "hero_image": "work-listing.jpg",
        "hero_alt": "Truck, Mustang, and RV photos published on Unique Auto Detailers' public listing",
        "hero_cap": "From the driveway",
        "gallery": [],
        "badge": None,
        "prices": None,
        "credit": "The hero photo is the image published on Unique Auto Detailers' public BestProsInTown listing. It is their listing photo, not a stock stand-in.",
    },
    {
        "slug": "dillons-mobile-detailing-glendale-az",
        "name": "Dillon's Mobile Detailing",
        "city": "Glendale", "state": "AZ",
        "area": "Glendale, Wittmann, Phoenix & West Valley, AZ",
        "phone": "(480) 888-5841",
        "email": "dillonsmobiledetailing@gmail.com",
        "hours": "7:00 AM – 5:00 PM",
        "services": [
            "Mobile Auto & Truck Detailing",
            "Deep Wheel, Lugnut & Brake Caliper Detailing",
            "Lease Turn-In Detailing",
            "Scuff Removal & Special Restoration Requests",
            "Window Wrap Removal",
        ],
        "rating": 4.9, "reviews": 33,
        "review_line": "BestProsInTown (4.9 / 33 reviews, 97% 5-star) and Yelp (5.0 / 3 reviews)",
        "highlights": [
            "IDA Certified Detailer.",
            "Voted Winner of 2025 West Valley Favorites in Mobile Detailing, three years in a row.",
            "Reviews mention lugnuts, brake calipers, sub-24-hour wrap removal, and text estimates.",
        ],
        "headline": "Lugnuts, calipers, and everything in between.",
        "lede": "Mobile auto and truck detailing for Glendale, Wittmann, Phoenix, and the West Valley. Lease turn-ins, scuffs, window wrap removal, and the small parts other details skip.",
        "facebook": "https://www.facebook.com/dillonsmobiledetailing",
        "instagram": None,
        "yelp": "https://www.yelp.com/biz/dillons-mobile-detailing-glendale",
        "mono": "DMD", "mark": "DILLON'S", "mark_size": "clamp(3rem, 12.5vw, 10rem)",
        "header": "split", "hero": "split", "services_layout": "rows",
        "display": "Space Grotesk", "sans": "Inter", "radius": "12px",
        "bg": "#14181d", "bg2": "#222830", "ink": "#f4f1ea", "muted": "#c9c3b8",
        "accent": "#ff6a1a", "accent2": "#f0d2b8", "accent_ink": "#2a1006",
        "vehicle": "truck",
        "logo": "logo.png", "logo_alt": "Dillon's Mobile Detailing logo", "logo_class": "",
        "logo_real": "logo.png",
        "hero_image": "work-mercedes.jpg",
        "hero_alt": "Black Mercedes-Benz sedan published by Dillon's Mobile Detailing",
        "hero_cap": "West Valley finish",
        "gallery": [
            ("work-mercedes.jpg", "Black Mercedes-Benz sedan published by Dillon's Mobile Detailing", "Mercedes-Benz"),
            ("work-lexus.jpg", "Silver Lexus in a driveway, published by Dillon's Mobile Detailing", "Lexus"),
            ("work-charger.jpg", "Dark Dodge Charger published by Dillon's Mobile Detailing", "Charger"),
        ],
        "badge": ("award-wvf.jpg", "2023 West Valley Favorites winner badge published on Dillon's site", "West Valley Favorites badge from their site. The 2025 win is their third year in a row."),
        "prices": None,
        "credit": "Logo, award badge, and vehicle photos are from Dillon's own site, dillonsmobiledetailing.com. Stock-looking graphics on that site were left out.",
    },
    {
        "slug": "autospa-pa-llc-boyertown-pa",
        "name": "AutoSpa PA LLC",
        "city": "Boyertown", "state": "PA",
        "area": "Montgomery, Bucks, Lehigh & Berks Counties (Quakertown, Gilbertsville, Douglassville, East Greenville, Boyertown), PA",
        "phone": "(215) 859-2157",
        "email": "autospapennsylvania@gmail.com",
        "hours": None,
        "services": [
            "Full Interior & Exterior Mobile Detailing",
            "Drop-Off Detailing Options",
            "Luxury & EV Detailing (BMW, Tesla Model Y featured)",
            "Free Personalized Quotes",
        ],
        "rating": 5, "reviews": 40,
        "review_line": "Facebook bio states 40+ 5-star reviews",
        "highlights": [
            "Active 2026 Instagram and Facebook Reels, including BMW 135i and Tesla Model Y details.",
            "Mobile service and drop-off across four Pennsylvania counties.",
            "Quotes and booking currently run through calls, texts, and DMs.",
        ],
        "headline": "Luxury and EV paint, brought to the driveway.",
        "lede": "Full interior and exterior mobile detailing, with drop-off when you want it, across Montgomery, Bucks, Lehigh, and Berks Counties. Recent reels feature a BMW 135i and a Tesla Model\u00a0Y.",
        "facebook": "https://www.facebook.com/p/AutoSpa-PA-LLC-61553677628473/",
        "instagram": "https://www.instagram.com/autospa.pa/",
        "yelp": None,
        "mono": "AS", "mark": "AUTOSPA", "mark_size": "clamp(3.2rem, 14vw, 12rem)",
        "header": "arch", "hero": "stack", "services_layout": "bento",
        "display": "Syne", "sans": "Inter", "radius": "20px",
        "bg": "#070b10", "bg2": "#0e1c24", "ink": "#f3fbff", "muted": "#c5d5de",
        "accent": "#3ee7ff", "accent2": "#8eb6ff", "accent_ink": "#041318",
        "vehicle": "car",
        "logo": "logo-lockup.jpg", "logo_alt": "AutoSpa PA logo", "logo_class": "wide",
        "logo_real": "logo-full.jpg",
        "hero_image": "work-cayenne.jpg",
        "hero_alt": "Black luxury SUV in a driveway, published by AutoSpa PA",
        "hero_cap": "Boyertown driveway",
        "gallery": [
            ("work-cayenne.jpg", "Black luxury SUV in a driveway, published by AutoSpa PA", "Driveway finish"),
            ("work-truck.jpg", "Black pickup published by AutoSpa PA", "Pickup"),
            ("work-wheel.jpg", "Washed wheel and paint published by AutoSpa PA", "Wheel & paint"),
            ("work-yellow.jpg", "Yellow coupe published by AutoSpa PA", "Coupe"),
            ("work-interior.jpg", "Finished luxury interior published by AutoSpa PA", "Interior"),
            ("work-mats.jpg", "Cleaned floor mats published by AutoSpa PA", "Floor mats"),
        ],
        "badge": None,
        "prices": None,
        "credit": "Logo and gallery photos are from AutoSpa PA's public site (autospapadetailing.com), which lists the same phone, email, and Instagram as this business. The site describes the gallery as photos from their Google Business Profile.",
    },
    {
        "slug": "twinkies-mobile-detailing-delphos-oh",
        "name": "Twinkies Mobile Detailing",
        "city": "Delphos", "state": "OH",
        "area": "Delphos, OH and surrounding areas",
        "phone": "(567) 371-5649",
        "email": "boman1597@gmail.com",
        "hours": "Mon–Fri 9:00 AM – 5:00 PM, Sat 9:00 AM – 1:00 PM, Sun closed",
        "hours_note": "A Yelp listing also shows 9:00 AM – 9:00 PM.",
        "services": [
            "Mobile Interior & Exterior Auto Detailing",
            "Vehicle Protection & Shine Packages",
            "On-Site Home or Work Detailing",
        ],
        "rating": 5, "reviews": 31,
        "review_line": "OhioCarWashes (5.0 / 31 Google reviews), Yelp (5.0 / 2 reviews, updated Oct 2026), and Facebook (100% recommend)",
        "highlights": [
            "Their line: Detailing done right. Quality. Protection. Shine.",
            "31 five-star Google reviews, plus 15 photos on Yelp.",
            "Yelp reviews mention punctuality, including a 3.5-hour job in cold weather.",
        ],
        "headline": "Quality. Protection. Shine.",
        "lede": "Mobile interior and exterior detailing at home or work in Delphos and the surrounding area, including vehicle protection and shine packages.",
        "facebook": "https://www.facebook.com/p/Twinkies-Mobile-Detailing-100092446620555/",
        "instagram": None,
        "yelp": "https://www.yelp.com/biz/twinkies-mobile-detailing-delphos",
        "mono": "TMD", "mark": "TWINKIES", "mark_size": "clamp(2.8rem, 11vw, 9rem)",
        "header": "pill", "hero": "split", "services_layout": "rail",
        "display": "Outfit", "sans": "Outfit", "radius": "28px",
        "bg": "#1a120c", "bg2": "#2a1c12", "ink": "#fff6ea", "muted": "#e4d3c0",
        "accent": "#f0b429", "accent2": "#fff1d2", "accent_ink": "#2a1a06",
        "vehicle": "car",
        "logo": "logo.jpg", "logo_alt": "Twinkies Mobile Detailing logo", "logo_class": "light",
        "logo_real": "logo.jpg",
        "hero_image": "work-listing.jpg",
        "hero_alt": "Silver sedan from Twinkies Mobile Detailing's public Google listing",
        "hero_cap": "Delphos",
        "gallery": [
            ("work-listing.jpg", "Silver sedan from Twinkies Mobile Detailing's public Google listing", "Google listing photo"),
        ],
        "badge": None,
        "prices": None,
        "credit": "Logo from their PocketSuite booking page. The vehicle photo is the image on their public Google listing via OhioCarWashes.",
    },
    {
        "slug": "4-as-mobile-detailing-lafayette-co",
        "name": "4 A's Mobile Detailing LLC",
        "city": "Lafayette", "state": "CO",
        "area": "Lafayette, Boulder, Denver & surrounding Front Range areas, CO",
        "phone": None,
        "email": "4asdetailing@gmail.com",
        "hours": None,
        "services": [
            "Interior & Exterior Mobile Car Detailing",
            "Ceramic Coatings",
            "Paint Corrections",
            "Engine Cleaning",
            "Headlight Restoration",
            "Wheel & Rim Detailing",
        ],
        "rating": 5, "reviews": 17,
        "review_line": "Facebook (100% recommend / 17 reviews). Yelp listing updated Oct 2026 with 11 photos.",
        "highlights": [
            "Registered Colorado LLC operating since February 2022.",
            "Ceramic coatings and paint correction for the Boulder and Denver market.",
            "Services are listed on Yelp, with an active Nextdoor and Facebook presence.",
        ],
        "headline": "Coatings and correction, at your address.",
        "lede": "Interior and exterior mobile detailing, ceramic coatings, paint correction, engine cleaning, headlight restoration, and wheels across Lafayette, Boulder, Denver, and the Front Range.",
        "facebook": "https://www.facebook.com/4asmobiledetailing",
        "instagram": None,
        "yelp": "https://www.yelp.com/biz/4-a-s-mobile-detailing-lafayette-2",
        "mono": "4A", "mark": "4 A'S", "mark_size": "clamp(3.4rem, 18vw, 13rem)",
        "header": "arch", "hero": "overlay", "services_layout": "bento",
        "display": "Plus Jakarta Sans", "sans": "Inter", "radius": "18px",
        "bg": "#121614", "bg2": "#1c2822", "ink": "#f4f7f2", "muted": "#c9d2cb",
        "accent": "#d7b56d", "accent2": "#9fd7c2", "accent_ink": "#1c160b",
        "vehicle": "car",
        "logo": None, "logo_alt": "", "logo_class": "",
        "logo_real": None,
        "hero_image": None, "hero_alt": "", "hero_cap": "",
        "gallery": [],
        "badge": None,
        "prices": None,
        "credit": "",
    },
    {
        "slug": "dirty-details-mobile-detailing-charleston-wv",
        "name": "Dirty Details Mobile Detailing",
        "city": "Charleston", "state": "WV",
        "area": "Charleston, WV and surrounding Kanawha Valley",
        "phone": "(304) 531-7401",
        "email": "dirtydetails304@gmail.com",
        "hours": None,
        "services": [
            "Full Mobile Interior & Exterior Auto Detailing",
            "Full Exterior Hand Wash, Clay Bar & Bug/Tar Removal",
            "Exterior Waxing",
            "Rim Cleaning",
            "Tire Dressing",
        ],
        "rating": None, "reviews": None,
        "review_line": "Fieldd ranked Dirty Details #1 of 12 mobile auto detailers in Charleston, WV, in December 2026. Yelp shows 51 photos, updated December 2026.",
        "highlights": [
            "Woman-owned and personally operated by founder Deana.",
            "Ranked #1 highest FielddScore among mobile auto detailers in Charleston, WV (December 2026).",
            "51 work photos on Yelp.",
        ],
        "headline": "Charleston dirt, handled by Deana.",
        "lede": "Woman-owned mobile interior and exterior detailing for Charleston and the Kanawha Valley. The published menu starts with a $40 hand-wash package.",
        "facebook": "https://www.facebook.com/p/Dirty-Details-61550870309587/",
        "instagram": None,
        "yelp": "https://www.yelp.com/biz/dirty-details-no-title",
        "mono": "DD", "mark": "DIRTY", "mark_size": "clamp(3.6rem, 18vw, 15rem)",
        "header": "split", "hero": "split", "services_layout": "rows",
        "display": "Syne", "sans": "Outfit", "radius": "16px",
        "bg": "#14080f", "bg2": "#2a1020", "ink": "#fff4f8", "muted": "#e7c9d4",
        "accent": "#ff3d8a", "accent2": "#ffd0e2", "accent_ink": "#2a0614",
        "vehicle": "car",
        "logo": "logo.jpg", "logo_alt": "Dirty Details logo", "logo_class": "badge",
        "logo_real": "logo.jpg",
        "hero_image": "work-challenger.jpg",
        "hero_alt": "Yellow Dodge Challenger published by Dirty Details",
        "hero_cap": "Kanawha Valley",
        "gallery": [
            ("work-before-after.jpg", "Before-and-after interior collage published by Dirty Details", "Before and after"),
            ("work-leather.jpg", "Cleaned leather interior published by Dirty Details", "Leather"),
            ("work-challenger.jpg", "Yellow Dodge Challenger published by Dirty Details", "Challenger"),
        ],
        "badge": None,
        "prices": {
            "base": ("Full Exterior Hand Wash, Clay Bar & Bug/Tar Removal", 40, "Hand wash, clay bar, bug and tar removal"),
            "addons": [
                ("Exterior Waxing", 15),
                ("Rim Cleaning", 15),
                ("Tire Dressing", 15),
            ],
        },
        "credit": "Logo and photos are from Dirty Details' own site, dirtydetails304.com, which lists the same phone and email.",
    },
    {
        "slug": "suds-pro-mobile-wash-detailing-anderson-sc",
        "name": "Suds-Pro Mobile Wash & Detailing",
        "city": "Anderson", "state": "SC",
        "area": "Anderson, SC and Anderson County",
        "phone": "(864) 729-9915",
        "email": "sudspro864@gmail.com",
        "hours": None,
        "services": [
            "Mobile Auto & SUV Detailing",
            "On-Site Boat & Marine Detailing",
            "On-Site RV Detailing",
            "Mobile Wash & Showroom Interior/Exterior Restoration",
        ],
        "rating": 5, "reviews": None,
        "review_line": "LocalityBiz lists 5.0. Winner of the 2024 Quality Business Award for #1 Best Rated Auto Detailing Services in Anderson, SC.",
        "highlights": [
            "2024 Quality Business Award: #1 Best Rated Auto Detailing Services in Anderson, SC.",
            "Details boats and RVs as well as cars and SUVs.",
            "Reviews praise owner/detailer Justus for SUVs that look like they just rolled out of the showroom.",
        ],
        "headline": "Cars, boats, and RVs. We come to them.",
        "lede": "Mobile auto and SUV detailing, plus on-site boat, marine, and RV work across Anderson and Anderson County.",
        "facebook": "https://www.facebook.com/sudspromobilewashanddetail/",
        "instagram": "https://www.instagram.com/suds_pro.mobiledetail/",
        "yelp": None,
        "mono": "SP", "mark": "SUDS-PRO", "mark_size": "clamp(2.8rem, 12vw, 9.5rem)",
        "header": "pill", "hero": "stack", "services_layout": "rail",
        "display": "Fraunces", "sans": "Outfit", "radius": "26px",
        "bg": "#07141c", "bg2": "#0e2430", "ink": "#f3fbff", "muted": "#c5d7e0",
        "accent": "#5ee0c3", "accent2": "#f0b429", "accent_ink": "#04221c",
        "vehicle": "boat",
        "logo": None, "logo_alt": "", "logo_class": "",
        "logo_real": None,
        "hero_image": "work-collage.jpg",
        "hero_alt": "Porsche, Tesla, and Dodge photos published on Suds-Pro's public listing",
        "hero_cap": "Anderson finishes",
        "gallery": [
            ("work-collage.jpg", "Vehicle photos published on Suds-Pro's public listing", "Listing collage"),
            ("work-prius.jpg", "Gold hatchback published with Suds-Pro's public listing", "Hatchback"),
        ],
        "badge": None,
        "prices": None,
        "credit": "Photos are the images published with Suds-Pro's public listings (BestProsInTown and SSWash). A menu image with prices was not used, because those prices are not in the verified lead file.",
    },
    {
        "slug": "official-auto-detailing-palm-beach-fl",
        "name": "Official Auto Detailing",
        "city": "Boynton Beach", "state": "FL",
        "area": "Palm Beach County, Palm Beach Gardens, Boynton Beach to Miami Gardens & Miami Beach, FL",
        "phone": "(561) 779-2657",
        "email": "officialautodetailin@gmail.com",
        "hours": None,
        "services": [
            "Luxury Mobile Interior & Exterior Detailing",
            "Ceramic Coatings & Waxing",
            "Paint Correction & Scratch Removal",
            "Paint Enhancement",
            "Stain Removal & Odor Treatment",
        ],
        "rating": None, "reviews": None,
        "review_line": "Active Instagram @officialautodetailin and a Yelp listing updated September 2026. No public star rating was verified.",
        "highlights": [
            "Serves Palm Beach Gardens through Miami Beach.",
            "Social posts show high-end vehicles, including a Mercedes-AMG GLE53 before and after.",
            "Full menu includes ceramic coatings and paint correction.",
        ],
        "headline": "Palm Beach gloss, finished at your door.",
        "lede": "Luxury mobile interior and exterior detailing from Palm Beach Gardens and Boynton Beach through Miami Gardens and Miami Beach. Ceramic coatings, wax, paint correction, scratch removal, paint enhancement, stains, and odor treatment.",
        "facebook": None,
        "instagram": "https://www.instagram.com/officialautodetailin/",
        "yelp": "https://www.yelp.com/biz/official-auto-detailing-boynton-beach",
        "mono": "OAD", "mark": "OFFICIAL", "mark_size": "clamp(2.8rem, 12vw, 10rem)",
        "header": "pill", "hero": "overlay", "services_layout": "bento",
        "display": "Fraunces", "sans": "Outfit", "radius": "6px",
        "bg": "#0c0b0a", "bg2": "#1a1612", "ink": "#f8f1e4", "muted": "#d9cbb6",
        "accent": "#e6c98a", "accent2": "#fff6e4", "accent_ink": "#24190c",
        "vehicle": "car",
        "logo": None, "logo_alt": "", "logo_class": "",
        "logo_real": None,
        "hero_image": None, "hero_alt": "", "hero_cap": "",
        "gallery": [],
        "badge": None,
        "prices": None,
        "credit": "",
    },
    {
        "slug": "xtra-mile-mobile-detailing-gilbert-az",
        "name": "XTRA MILE Mobile Detailing",
        "city": "Gilbert", "state": "AZ",
        "area": "Gilbert, Chandler & Queen Creek, AZ",
        "phone": "(480) 221-3809",
        "email": "Xtramiledetail1@gmail.com",
        "hours": "Mon 6:00 AM – 6:00 PM, Tue 6:00 AM – 5:00 PM, Wed–Fri 6:00 AM – 6:00 PM",
        "services": [
            "Mobile Interior & Exterior Auto Detailing",
            "On-Site Home & Office Vehicle Cleaning",
        ],
        "rating": 5, "reviews": 1,
        "review_line": "Yelp (5.0 / 1 review, updated Dec 2026) and Facebook (100% recommend)",
        "highlights": [
            "Arizona LLC operating since September 2021.",
            "Serves Gilbert, Chandler, and Queen Creek.",
            "Early-morning hours starting at 6:00 AM for commuters.",
        ],
        "headline": "The extra mile starts at 6 a.m.",
        "lede": "Mobile interior and exterior detailing at home or the office across Gilbert, Chandler, and Queen Creek. Doors open early for people who commute.",
        "facebook": "https://www.facebook.com/xtramilemobiledetailing",
        "instagram": None,
        "yelp": "https://www.yelp.com/biz/xtra-mile-mobile-detailing-gilbert",
        "mono": "XM", "mark": "XTRA MILE", "mark_size": "clamp(2.6rem, 10.5vw, 8.6rem)",
        "header": "pill", "hero": "overlay", "services_layout": "rail",
        "display": "Space Grotesk", "sans": "Inter", "radius": "18px",
        "bg": "#140e18", "bg2": "#2a1630", "ink": "#fff5ee", "muted": "#e6d3c8",
        "accent": "#ff7a45", "accent2": "#ffd1a8", "accent_ink": "#2a1108",
        "vehicle": "car",
        "logo": None, "logo_alt": "", "logo_class": "",
        "logo_real": None,
        "hero_image": None, "hero_alt": "", "hero_cap": "",
        "gallery": [],
        "badge": None,
        "prices": None,
        "credit": "",
    },
    {
        "slug": "rlc-mobile-auto-detail-augusta-ga",
        "name": "RLC Mobile Auto Detail",
        "city": "Augusta", "state": "GA",
        "area": "Augusta, GA and the CSRA (Central Savannah River Area)",
        "phone": "(706) 495-8045",
        "email": "2yourdoordelivery@gmail.com",
        "hours": "Mon–Sun 7:00 AM – 7:00 PM",
        "services": [
            "Self-Contained Mobile Auto Detailing & Hand Wash",
            "Ceramic Coatings",
            "Automotive Window Tinting",
            "Rim & Wheel Repair",
            "Scratch, Bumper & Panel Repair / Repainting",
            "Pressure Washing",
        ],
        "rating": 4.1, "reviews": 28,
        "review_line": "BizArchive (4.1 / 28 reviews from external sources)",
        "highlights": [
            "Veteran-owned and operated by Randy Cottengain, with 7+ years in the trade.",
            "Fully self-contained mobile unit for homes and offices across Augusta and the CSRA.",
            "Higher-ticket work includes ceramic coatings, window tint, wheel repair, and pressure washing.",
        ],
        "headline": "A self-contained rig for the CSRA.",
        "lede": "Veteran-owned mobile detailing and hand wash for Augusta and the Central Savannah River Area. Ceramic coatings, window tint, rim and wheel repair, scratch and panel repair, and pressure washing.",
        "facebook": "https://www.facebook.com/RlcMobileAutoDetail/",
        "instagram": None, "yelp": None,
        "mono": "RLC", "mark": "RLC", "mark_size": "clamp(4.5rem, 26vw, 17rem)",
        "header": "split", "hero": "split", "services_layout": "rows",
        "display": "Syne", "sans": "Inter", "radius": "8px",
        "bg": "#100c0c", "bg2": "#1c1214", "ink": "#f7f2f2", "muted": "#d7c8c8",
        "accent": "#ff2d3c", "accent2": "#f4f4f4", "accent_ink": "#2a0608",
        "vehicle": "car",
        "logo": None, "logo_alt": "", "logo_class": "",
        "logo_real": None,
        "hero_image": "work-camaro.jpg",
        "hero_alt": "Black coupe published on RLC Mobile Auto Detail's site",
        "hero_cap": "Augusta & the CSRA",
        "gallery": [
            ("work-camaro.jpg", "Black coupe published on RLC Mobile Auto Detail's site", "Coupe"),
            ("work-r8.jpg", "Red mid-engine coupe published on RLC Mobile Auto Detail's site", "Red coupe"),
            ("work-boxster.jpg", "Red convertible published on RLC Mobile Auto Detail's site", "Convertible"),
            ("work-lincoln.jpg", "White sedan published on RLC Mobile Auto Detail's site", "Sedan"),
        ],
        "badge": ("veteran-badge.jpg", "Veteran-owned mark published by RLC Mobile Auto Detail", "Veteran-owned. Randy Cottengain, 7+ years in the trade."),
        "prices": None,
        "credit": "Vehicle photos and the veteran-owned mark are from RLC's public Weebly site, rlcmobileautodetail.weebly.com. No separate logo file was published there.",
    },
]


def brand_style(b):
    return f""":root {{
  --bg: {b['bg']}; --bg-2: {b['bg2']}; --ink: {b['ink']}; --muted: {b['muted']};
  --accent: {b['accent']}; --accent-2: {b['accent2']}; --accent-ink: {b['accent_ink']};
  --display: "{b['display']}", "Arial Black", sans-serif;
  --sans: "{b['sans']}", "Segoe UI", sans-serif;
  --radius: {b['radius']}; --mark: {b['mark_size']};
}}
.logo.wide {{ max-width: 220px; height: 38px; }}
"""


def json_ld(b):
    data = {
        "@context": "https://schema.org",
        "@type": "AutomotiveBusiness",
        "name": b["name"],
        "email": b["email"],
        "areaServed": b["area"],
        "address": {"@type": "PostalAddress", "addressLocality": b["city"], "addressRegion": b["state"], "addressCountry": "US"},
    }
    if b["phone"]:
        data["telephone"] = b["phone"]
    if b["rating"] is not None and b["reviews"]:
        data["aggregateRating"] = {
            "@type": "AggregateRating",
            "ratingValue": b["rating"],
            "reviewCount": b["reviews"],
            "bestRating": 5,
        }
    return json.dumps(data, ensure_ascii=False)


def header(b, prefix):
    if b["logo"]:
        brand_visual = f'<img class="logo {b["logo_class"]}" src="{prefix}/businesses/{b["slug"]}/{b["logo"]}" alt="{E(b["logo_alt"])}">'
    else:
        brand_visual = f'<span class="mono" aria-hidden="true">{E(b["mono"])}</span>'
    cta_href = tel(b["phone"]) if b["phone"] else "#quote"
    cta_label = "Call" if b["phone"] else "Get quote"
    nav = [
        ("#services", "Services"),
        ("#finish", "Finish"),
        ("#quote", "Quote"),
        ("#area", "Area"),
    ]
    if b["gallery"] or b["hero_image"]:
        nav.insert(1, ("#work", "Work"))
    links = "".join(f'<a href="{href}">{label}</a>' for href, label in nav)
    drawer_links = "".join(
        f'<a href="{href}">{label}</a>' for href, label in nav
    )
    return f"""
<a class="skip" href="#content">Skip to content</a>
<header class="site-header">
  <a class="brand" href="#top">{brand_visual}<span class="brand-name">{E(b["name"])}</span></a>
  <nav class="desk-nav" aria-label="Primary">{links}</nav>
  <a class="cta header-cta" href="{cta_href}">{cta_label}<span class="long">{"" if b["phone"] else ""}</span></a>
  <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="drawer">
    <span class="bars" aria-hidden="true"><i></i><i></i><i></i></span>Menu
  </button>
</header>
<div class="drawer" id="drawer">
  {drawer_links}
  <div class="drawer-meta">
    <a class="cta" href="{cta_href}">{'Call ' + E(b['phone']) if b['phone'] else 'Get a quote'}</a>
    <a class="cta ghost" href="mailto:{E(b['email'])}">Email</a>
  </div>
</div>
"""


def hero(b, prefix):
    actions = []
    if b["phone"]:
        actions.append(f'<a class="cta" href="{tel(b["phone"])}">Call {E(b["phone"])}</a>')
        actions.append('<a class="cta ghost" href="#quote">Get a free quote</a>')
    else:
        actions.append('<a class="cta" href="#quote">Request a free quote</a>')
        actions.append(f'<a class="cta ghost" href="mailto:{E(b["email"])}">Email {E(b["email"])}</a>')
    stats = []
    if b["rating"] is not None:
        count = f' · {b["reviews"]} reviews' if b["reviews"] else ""
        stats.append(f'<div class="stat"><b>{b["rating"]}</b><span>{stars(b["rating"])}{count}</span></div>')
    stats.append(f'<div class="stat"><b>{E(b["city"])}</b><span>{E(b["state"])} · mobile</span></div>')
    if b["hours"]:
        stats.append(f'<div class="stat"><b>Hours</b><span>{E(b["hours"])}</span></div>')
    else:
        stats.append('<div class="stat"><b>Visit</b><span>We come to you</span></div>')
    if b["hero_image"]:
        visual = f'''<img class="hero-photo" src="{prefix}/businesses/{b["slug"]}/{b["hero_image"]}" alt="{E(b["hero_alt"])}">
        <div class="sheen" aria-hidden="true"></div>
        <p class="cap">{E(b["hero_cap"])}</p>'''
    else:
        visual = stage(b["vehicle"])
    mark = ""
    if b["logo"]:
        mark = f'<img class="hero-mark {b["logo_class"]}" src="{prefix}/businesses/{b["slug"]}/{b["logo"]}" alt="">'
    copy = f"""
<div class="hero-copy">
  {mark}
  <p class="kicker">{E(b["city"])}, {E(b["state"])}</p>
  <h1>{E(b["headline"])}</h1>
  <p class="lede">{E(b["lede"])}</p>
  <div class="hero-actions">{''.join(actions)}</div>
  <div class="stat-row">{''.join(stats)}</div>
</div>"""
    if b["hero"] == "overlay" and not b["hero_image"]:
        copy = f'<div class="panel">{copy}</div>'
        # panel wraps copy but copy already has hero-copy. Fix structure below.
    inner = f'<div class="hero-visual">{visual}</div>{copy}'
    if b["hero"] == "overlay" and not b["hero_image"]:
        inner = f'''<div class="hero-visual">{visual}</div>
        <div class="hero-copy"><div class="panel">
          <p class="kicker">{E(b["city"])}, {E(b["state"])}</p>
          <h1>{E(b["headline"])}</h1>
          <p class="lede">{E(b["lede"])}</p>
          <div class="hero-actions">{''.join(actions)}</div>
          <div class="stat-row">{''.join(stats)}</div>
        </div></div>'''
    return f'<section class="hero" id="top"><div class="hero-grid">{inner}</div></section>'


def marquee(b):
    bits = "".join(f"<span>{E(s)} <i>✦</i></span>" for s in b["services"])
    return f'<div class="marquee" aria-hidden="true"><div class="marquee-track">{bits}{bits}</div></div>'


def services_html(b):
    layout = b["services_layout"]
    if layout == "bento":
        cards = []
        for i, s in enumerate(b["services"], 1):
            cards.append(f'<article class="card"><div class="idx">0{i}</div><h3>{E(s)}</h3><p>Done at your home, work, or wherever the vehicle is parked.</p></article>')
        return f'<div class="bento">{"".join(cards)}</div>'
    if layout == "rows":
        rows = []
        for i, s in enumerate(b["services"], 1):
            rows.append(f'<article class="row"><div class="idx">0{i}</div><div><h3>{E(s)}</h3><p>Mobile, with the tools on the truck.</p></div></article>')
        return f'<div class="rows">{"".join(rows)}</div>'
    cards = []
    for i, s in enumerate(b["services"], 1):
        cards.append(f'<article class="rail-card"><div class="idx">0{i}</div><h3>{E(s)}</h3><p>At your driveway. Tell us the vehicle and we will quote it.</p></article>')
    return f'<div class="rail"><div class="rail-track">{"".join(cards)}</div></div>'


def gloss():
    return """
<div class="gloss" style="--pos:58%">
  <div class="gloss-pane gloss-dull"><span class="gloss-label">Road film</span></div>
  <div class="gloss-pane gloss-shine"><span class="gloss-label">Clear coat</span></div>
  <div class="gloss-handle" aria-hidden="true"></div>
  <input type="range" min="4" max="96" value="58" aria-label="Drag to compare dull paint with a glossy clear coat">
</div>
<p class="muted">Drag the finish. This is a gloss demo, not a photo of a customer's car.</p>
"""


def gallery(b, prefix):
    if not b["gallery"] and not b["hero_image"]:
        return ""
    figures = []
    seen = set()
    items = list(b["gallery"])
    if b["hero_image"] and not items:
        items = [(b["hero_image"], b["hero_alt"], b["hero_cap"])]
    for fn, alt, cap in items:
        if fn in seen:
            continue
        seen.add(fn)
        figures.append(
            f'<figure><img src="{prefix}/businesses/{b["slug"]}/{fn}" alt="{E(alt)}"><figcaption>{E(cap)}</figcaption></figure>'
        )
    credit = ""
    return f"""
<section id="work">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">Real work</p>
      <h2>Recent finishes.</h2>
      <p>Photos from {E(b["name"])}'s own public pages. Not stock, and not another shop's work.</p>
    </div>
    <div class="gal-grid">{''.join(figures)}</div>
    {credit}
  </div>
</section>"""


def highlights(b, prefix):
    cards = []
    for h in b["highlights"]:
        cards.append(f'<article class="hi"><p>{E(h)}</p></article>')
    badge = ""
    if b["badge"]:
        fn, alt, cap = b["badge"]
        badge = f'<figure class="hi"><img src="{prefix}/businesses/{b["slug"]}/{fn}" alt="{E(alt)}"><figcaption class="muted">{E(cap)}</figcaption></figure>'
    elif b.get("logo_real") and b["logo_real"] != b["logo"]:
        badge = f'<figure class="hi"><img src="{prefix}/businesses/{b["slug"]}/{b["logo_real"]}" alt="{E(b["logo_alt"])}"></figure>'
    return f'<div class="hi-grid">{"".join(cards)}{badge}</div>'


def picker(b):
    if b["prices"]:
        name, price, detail = b["prices"]["base"]
        base = f'''<button type="button" class="pick" data-single data-service="{E(name)}" data-price="{price}" aria-pressed="true">
          <span><strong>{E(detail)}</strong><br><span class="muted">{E(name)}</span></span>
          <span class="amt">${price}</span></button>'''
        addons = []
        for aname, aprice in b["prices"]["addons"]:
            addons.append(f'''<button type="button" class="pick" data-service="{E(aname)}" data-price="{aprice}" aria-pressed="false">
              <span>{E(aname)}</span><span class="amt">${aprice}</span></button>''')
        return f'''<div data-picker>
          <p class="kicker">Menu</p>
          <h2>Hand wash, then the extras.</h2>
          <p class="muted">$40 covers the exterior hand wash, clay bar, and bug and tar removal. Wax, rims, and tire dressing are $15 each.</p>
          <div class="picks" style="margin-top:14px">{base}</div>
          <div class="picks addons" style="margin-top:10px">{''.join(addons)}</div>
          <p class="total-line" data-total>From $40</p>
        </div>'''
    buttons = []
    for i, s in enumerate(b["services"]):
        pressed = "true" if i == 0 else "false"
        buttons.append(f'<button type="button" class="pick" data-service="{E(s)}" aria-pressed="{pressed}"><span>{E(s)}</span><span class="amt">+</span></button>')
    return f'''<div data-picker>
      <p class="kicker">Free quote</p>
      <h2>Tell us what you drive.</h2>
      <p class="muted">Pick the work. {E(b["name"])} will price it for the vehicle.</p>
      <div class="picks" style="margin-top:14px">{''.join(buttons)}</div>
    </div>'''


def quote(b):
    phone_field = f'''<label>Phone<input name="phone" type="tel" autocomplete="tel" {"required" if b["phone"] else ""} placeholder="Your mobile"></label>'''
    contact_btns = []
    if b["phone"]:
        contact_btns.append(f'<a class="cta" href="{tel(b["phone"])}">Call {E(b["phone"])}</a>')
    contact_btns.append(f'<a class="cta ghost" href="mailto:{E(b["email"])}">Email {E(b["email"])}</a>')
    return f"""
<section id="quote">
  <div class="wrap quote-grid">
    {picker(b)}
    <div class="quote-card">
      <form class="quote-form">
        <div class="form-grid two">
          <label>Name<input name="name" required autocomplete="name" placeholder="Your name"></label>
          {phone_field}
        </div>
        <div class="form-grid" style="margin-top:12px">
          <label>Email<input name="email" type="email" required autocomplete="email" placeholder="you@email.com"></label>
          <label>Vehicle<input name="vehicle" required placeholder="Year, make, model"></label>
          <label>Services<input id="serviceField" name="service" required value="{E(b['prices']['base'][0] if b['prices'] else b['services'][0])}"></label>
          <label>Where should we meet?<input name="place" placeholder="Home, work, or a cross street"></label>
          <label>Timing
            <select name="when">
              <option>Flexible</option>
              <option>Morning</option>
              <option>Afternoon</option>
              <option>Weekend</option>
            </select>
          </label>
          <label>Notes<textarea name="notes" placeholder="Pets, condition, anything we should know"></textarea></label>
          <button class="cta" type="submit">Submit quote request</button>
        </div>
      </form>
      <div class="confirm" hidden tabindex="-1" aria-live="polite">
        <div class="check" aria-hidden="true">✓</div>
        <h3>Request received.</h3>
        <p><strong data-fill="name"></strong>, the quote for <strong data-fill="service"></strong> on a <strong data-fill="vehicle"></strong> is held on this screen.</p>
        <p class="muted">Call or email {E(b["name"])} to lock the visit. This preview keeps your details here so nothing is lost.</p>
        <p><strong>Where:</strong> <span data-fill="place"></span><br>
           <strong>When:</strong> <span data-fill="when"></span><br>
           <strong>Phone:</strong> <span data-fill="phone"></span><br>
           <strong>Email:</strong> <span data-fill="email"></span><br>
           <strong>Notes:</strong> <span data-fill="notes"></span></p>
        <div class="hero-actions">{''.join(contact_btns)}<button type="button" class="cta ghost" data-edit>Edit request</button></div>
      </div>
    </div>
  </div>
</section>"""


def wordmark(text):
    return f'''<div class="wordmark" aria-hidden="true"><svg viewBox="0 0 1200 230" preserveAspectRatio="xMinYMid meet">
<defs><linearGradient id="wm" x1="0" x2="1" y1="0" y2="0">
<stop offset="0%" stop-color="var(--ink)"/><stop offset="62%" stop-color="var(--accent)"/><stop offset="100%" stop-color="var(--accent-2)"/>
</linearGradient></defs>
<text x="8" y="190" textLength="1184" lengthAdjust="spacingAndGlyphs">{E(text)}</text>
</svg></div>'''


def footer(b):
    services = "".join(f"<li>{E(s)}</li>" for s in b["services"])
    hours = E(b["hours"]) if b["hours"] else ("Email to schedule." if not b["phone"] else "Call or email to schedule.")
    if b.get("hours_note"):
        hours += f'<br><span class="muted">{E(b["hours_note"])}</span>'
    socials = []
    if b["phone"]:
        socials.append(f'<li><a href="{tel(b["phone"])}">Call {E(b["phone"])}</a></li>')
    socials.append(f'<li><a href="mailto:{E(b["email"])}">{E(b["email"])}</a></li>')
    if b["facebook"]:
        socials.append(f'<li><a href="{E(b["facebook"])}" rel="noopener">Facebook</a></li>')
    if b["instagram"]:
        socials.append(f'<li><a href="{E(b["instagram"])}" rel="noopener">Instagram</a></li>')
    if b["yelp"]:
        socials.append(f'<li><a href="{E(b["yelp"])}" rel="noopener">Yelp</a></li>')
    cta = f'<a class="cta" href="{tel(b["phone"])}">Call now</a>' if b["phone"] else '<a class="cta" href="#quote">Get a quote</a>'
    return f"""
<footer class="site-footer">
  <div class="footer-cta">
    <div>
      <p class="kicker" style="color:inherit">Last look</p>
      <h2>Ready for a showroom finish?</h2>
      <p>{E(b["name"])} comes to you in {E(b["area"])}.</p>
    </div>
    {cta}
  </div>
  <div class="foot-grid">
    <div>
      <h3>Services</h3>
      <ul>{services}</ul>
    </div>
    <div>
      <h3>Service area</h3>
      <p>{E(b["area"])}</p>
    </div>
    <div>
      <h3>Hours</h3>
      <p>{hours}</p>
    </div>
    <div>
      <h3>Contact</h3>
      <ul>{''.join(socials)}</ul>
    </div>
  </div>
  {wordmark(b["mark"])}
  <p class="legal">{E(b["name"])} · {E(b["city"])}, {E(b["state"])}. {E(b["review_line"])}</p>
</footer>"""


def page(b):
    prefix = "../assets"
    families = []
    for name in (b["display"], b["sans"], "Inter"):
        if name not in families:
            families.append(name)
    title = f'{b["name"]} | Mobile Detailing in {b["city"]}, {b["state"]}'
    desc = b["lede"]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="{b["bg"]}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{font_link(families)}" rel="stylesheet">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%2311100e'/%3E%3Cpath d='M6 20c2-8 6-12 10-13 4 1 8 5 10 13' stroke='%23f2c14e' fill='none' stroke-width='2'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{prefix}/site.css">
<style>{brand_style(b)}</style>
<script type="application/ld+json">{json_ld(b)}</script>
</head>
<body id="content" data-brand="{E(b["slug"])}" data-header="{b["header"]}" data-hero="{b["hero"]}" data-services="{b["services_layout"]}">
{header(b, prefix)}
{hero(b, prefix)}
{marquee(b)}
<section id="services">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">Services</p>
      <h2>The work, where you park.</h2>
      <p>{E(b["name"])} brings the detail to the vehicle.</p>
    </div>
    {services_html(b)}
  </div>
</section>
<section>
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">Why people rebook</p>
      <h2>The reason they get called back.</h2>
    </div>
    {highlights(b, prefix)}
  </div>
</section>
{gallery(b, prefix)}
<section id="finish">
  <div class="wrap">
    <div class="section-head">
      <p class="kicker">Gloss &amp; clarity</p>
      <h2>Drag the clear coat.</h2>
      <p>A hands-on look at dull film versus a corrected finish.</p>
    </div>
    {gloss()}
  </div>
</section>
{quote(b)}
<section id="area">
  <div class="wrap area-grid">
    <div>
      <p class="kicker">Service area</p>
      <h2>{E(b["area"])}</h2>
      <p class="lede">The shop comes to the vehicle. You do not drive across town for a bay.</p>
    </div>
    <article class="area-card">
      <h3>How a visit starts</h3>
      <p>Tell them the vehicle and where it sits. {"Call " + E(b["phone"]) + " or email " if b["phone"] else "Email "}{E(b["email"])}. {"Hours: " + E(b["hours"]) + "." if b["hours"] else "Hours are set when you book."}</p>
      <p class="muted">{E(b["review_line"])}</p>
    </article>
  </div>
</section>
{footer(b)}
<script src="{prefix}/site.js"></script>
</body>
</html>
"""


def showcase():
    cards = []
    for b in BUSINESSES:
        if b["logo"]:
            mark = f'<img class="logo {b["logo_class"]}" src="./assets/businesses/{b["slug"]}/{b["logo"]}" alt="">'
        else:
            mark = f'<span class="chip">{E(b["mono"])}</span>'
        cards.append(f'''<a class="project" style="--p:{b["accent"]};--pi:{b["accent_ink"]}" href="./{b["slug"]}/">
          <div class="topline">{mark}<span class="arrow">Open →</span></div>
          <h3>{E(b["name"])}</h3>
          <p>{E(b["city"])}, {E(b["state"])} · {E(b["services"][0])}</p>
        </a>''')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Detailing Demos | Ten mobile detailing sites</title>
<meta name="description" content="Ten standalone mobile auto detailing website demos. Each business stands on its own.">
<meta name="theme-color" content="#08090c">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{font_link(["Syne", "Outfit"])}" rel="stylesheet">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%2311100e'/%3E%3Cpath d='M6 20c2-8 6-12 10-13 4 1 8 5 10 13' stroke='%23f2c14e' fill='none' stroke-width='2'/%3E%3C/svg%3E">
<link rel="stylesheet" href="./assets/site.css">
<style>
:root {{
  --bg:#08090c; --bg-2:#14161c; --ink:#f6f3ec; --muted:#c9c3b6;
  --accent:#f4f1ea; --accent-2:#ff5c39; --accent-ink:#14120e;
  --display:"Syne","Arial Black",sans-serif; --sans:"Outfit","Segoe UI",sans-serif;
  --radius:22px; --mark:clamp(3rem, 18vw, 14rem);
}}
</style>
</head>
<body data-brand="showcase" data-header="pill" data-hero="split">
<a class="skip" href="#content">Skip to content</a>
<header class="site-header">
  <a class="brand" href="#top"><span class="mono">10</span><span class="brand-name">Detailing Demos</span></a>
  <nav class="desk-nav" aria-label="Primary">
    <a href="#work">The ten</a>
    <a href="./404.html">404</a>
  </nav>
  <a class="cta header-cta" href="#work">Open a site</a>
  <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="drawer"><span class="bars" aria-hidden="true"><i></i><i></i><i></i></span>Menu</button>
</header>
<div class="drawer" id="drawer">
  <a href="#work">The ten</a>
  <a href="./404.html">404 preview</a>
</div>
<section class="hero" id="top">
  <div class="hero-grid">
    <div class="hero-copy">
      <p class="kicker">Portfolio</p>
      <h1>Ten detailers. Ten sites with a pulse.</h1>
      <p class="lede">Standalone mobile-detailing websites for real local businesses. Open any card. That site does not point back here, and it does not mention the others.</p>
      <div class="hero-actions">
        <a class="cta" href="#work">Browse the ten</a>
        <a class="cta ghost" href="./404.html">Buff the 404</a>
      </div>
    </div>
    <div class="hero-visual">{stage("car")}</div>
  </div>
</section>
<div class="marquee" aria-hidden="true"><div class="marquee-track">
  <span>Floating glass headers <i>✦</i></span><span>Showroom footers <i>✦</i></span><span>Real logos where they exist <i>✦</i></span><span>A 404 you can polish <i>✦</i></span>
  <span>Floating glass headers <i>✦</i></span><span>Showroom footers <i>✦</i></span><span>Real logos where they exist <i>✦</i></span><span>A 404 you can polish <i>✦</i></span>
</div></div>
<section id="work">
  <div class="wrap">
    <div class="section-head" id="content">
      <p class="kicker">The book</p>
      <h2>Pick a driveway.</h2>
      <p>Each palette, type system, and layout belongs to that business. Facts on the page come only from the verified lead file.</p>
    </div>
    <div class="project-grid">{''.join(cards)}</div>
  </div>
</section>
<footer class="site-footer">
  <div class="footer-cta">
    <div>
      <p class="kicker" style="color:inherit">Lost on purpose</p>
      <h2>Ready for a showroom finish?</h2>
      <p>The custom 404 treats a missing page like a dull clear coat. Buff it.</p>
    </div>
    <a class="cta" href="./404.html">Open the 404</a>
  </div>
  {wordmark("DETAIL")}
  <p class="legal">Ten standalone demos for GitHub Pages. Business pages do not link back to this showcase.</p>
</footer>
<script src="./assets/site.js"></script>
</body>
</html>
"""


def main():
    (ROOT / "index.html").write_text(showcase(), encoding="utf-8")
    for b in BUSINESSES:
        folder = ROOT / b["slug"]
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(page(b), encoding="utf-8")
        print("wrote", b["slug"])
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    print("done", len(BUSINESSES))


if __name__ == "__main__":
    main()
