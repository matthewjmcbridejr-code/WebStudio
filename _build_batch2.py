#!/usr/bin/env python3
"""Generate 10 high-end Marius Web Studio demo sites for verified no-website LV leads."""
from __future__ import annotations
import html
import os
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parent

# Hard block: never regenerate businesses already in the demo portfolio
PORTFOLIO_BLOCKLIST = {
    "acx-llc", "detail-central-pros", "thai-healing-skye-canyon",
    "legends-barber-skye-canyon", "desert-palms-landscaping", "odin-handyman",
    "skye-nail-lounge", "your-nail-salon-skye", "groomer-has-it",
    "pink-nails-hualapai", "cactus-cooler-pools", "cactus",
    # name fragments for safety
    "acx", "detail central", "thai healing", "legends barber",
    "desert palms", "odin handyman", "skye nail", "your nail salon",
    "groomer has it", "pink nails", "cactus cooler",
}


# Unsplash image sets by category (real public Unsplash URLs)
IMG = {
    "barber": {
        "hero": "https://images.unsplash.com/photo-1503951914875-452162b0f3f1?auto=format&fit=crop&w=1800&q=80",
        "hero2": "https://images.unsplash.com/photo-1621605815971-fbc98d665033?auto=format&fit=crop&w=900&q=80",
        "g1": "https://images.unsplash.com/photo-1599351431202-1e0f0137899a?auto=format&fit=crop&w=900&q=80",
        "g2": "https://images.unsplash.com/photo-1622286342621-4bd786c2447c?auto=format&fit=crop&w=900&q=80",
        "g3": "https://images.unsplash.com/photo-1585747860715-2ba37e788b70?auto=format&fit=crop&w=900&q=80",
        "g4": "https://images.unsplash.com/photo-1593702288056-7927b442d0fa?auto=format&fit=crop&w=900&q=80",
        "g5": "https://images.unsplash.com/photo-1519415943484-9fa1873496d4?auto=format&fit=crop&w=1200&q=80",
        "svc1": "https://images.unsplash.com/photo-1621605815971-fbc98d665033?auto=format&fit=crop&w=700&q=80",
        "svc2": "https://images.unsplash.com/photo-1503951914875-452162b0f3f1?auto=format&fit=crop&w=700&q=80",
        "svc3": "https://images.unsplash.com/photo-1599351431202-1e0f0137899a?auto=format&fit=crop&w=700&q=80",
    },
    "nails": {
        "hero": "https://images.unsplash.com/photo-1604654894610-df63bc536371?auto=format&fit=crop&w=1800&q=80",
        "hero2": "https://images.unsplash.com/photo-1519014816548-bf5fe059798b?auto=format&fit=crop&w=900&q=80",
        "g1": "https://images.unsplash.com/photo-1610992015732-2449b76344bc?auto=format&fit=crop&w=900&q=80",
        "g2": "https://images.unsplash.com/photo-1632345031435-8727f6897d53?auto=format&fit=crop&w=900&q=80",
        "g3": "https://images.unsplash.com/photo-1607779097040-26e80aa78e66?auto=format&fit=crop&w=900&q=80",
        "g4": "https://images.unsplash.com/photo-1522337360788-8b13dee7a37e?auto=format&fit=crop&w=900&q=80",
        "g5": "https://images.unsplash.com/photo-1604654894610-df63bc536371?auto=format&fit=crop&w=1200&q=80",
        "svc1": "https://images.unsplash.com/photo-1610992015732-2449b76344bc?auto=format&fit=crop&w=700&q=80",
        "svc2": "https://images.unsplash.com/photo-1632345031435-8727f6897d53?auto=format&fit=crop&w=700&q=80",
        "svc3": "https://images.unsplash.com/photo-1607779097040-26e80aa78e66?auto=format&fit=crop&w=700&q=80",
    },
    "auto": {
        "hero": "https://images.unsplash.com/photo-1486262715619-67b85e0b08d3?auto=format&fit=crop&w=1800&q=80",
        "hero2": "https://images.unsplash.com/photo-1625047509248-ec889cbff17f?auto=format&fit=crop&w=900&q=80",
        "g1": "https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?auto=format&fit=crop&w=900&q=80",
        "g2": "https://images.unsplash.com/photo-1487754180451-c456f719a1fc?auto=format&fit=crop&w=900&q=80",
        "g3": "https://images.unsplash.com/photo-1619642751034-765dfdf7c58e?auto=format&fit=crop&w=900&q=80",
        "g4": "https://images.unsplash.com/photo-1632823471565-1ecdf5c6e7b4?auto=format&fit=crop&w=900&q=80",
        "g5": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=1200&q=80",
        "svc1": "https://images.unsplash.com/photo-1487754180451-c456f719a1fc?auto=format&fit=crop&w=700&q=80",
        "svc2": "https://images.unsplash.com/photo-1625047509248-ec889cbff17f?auto=format&fit=crop&w=700&q=80",
        "svc3": "https://images.unsplash.com/photo-1619642751034-765dfdf7c58e?auto=format&fit=crop&w=700&q=80",
    },
    "detail": {
        "hero": "https://images.unsplash.com/photo-1601362840469-51e4d8d58785?auto=format&fit=crop&w=1800&q=80",
        "hero2": "https://images.unsplash.com/photo-1520340356584-f9917d1eea6f?auto=format&fit=crop&w=900&q=80",
        "g1": "https://images.unsplash.com/photo-1607860108855-64acf2078ed9?auto=format&fit=crop&w=900&q=80",
        "g2": "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?auto=format&fit=crop&w=900&q=80",
        "g3": "https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?auto=format&fit=crop&w=900&q=80",
        "g4": "https://images.unsplash.com/photo-1542362567-b07e54358753?auto=format&fit=crop&w=900&q=80",
        "g5": "https://images.unsplash.com/photo-1617531653332-bd46c24f2068?auto=format&fit=crop&w=1200&q=80",
        "svc1": "https://images.unsplash.com/photo-1607860108855-64acf2078ed9?auto=format&fit=crop&w=700&q=80",
        "svc2": "https://images.unsplash.com/photo-1619642751034-765dfdf7c58e?auto=format&fit=crop&w=700&q=80",
        "svc3": "https://images.unsplash.com/photo-1486262715619-67b85e0b08d3?auto=format&fit=crop&w=700&q=80",
    },
    "lawn": {
        "hero": "https://images.unsplash.com/photo-1558904541-efa843a96f01?auto=format&fit=crop&w=1800&q=80",
        "hero2": "https://images.unsplash.com/photo-1416879595882-3373a0480b5b?auto=format&fit=crop&w=900&q=80",
        "g1": "https://images.unsplash.com/photo-1592419044706-39796d40f98c?auto=format&fit=crop&w=900&q=80",
        "g2": "https://images.unsplash.com/photo-1585320806297-9794b3e4eeae?auto=format&fit=crop&w=900&q=80",
        "g3": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?auto=format&fit=crop&w=900&q=80",
        "g4": "https://images.unsplash.com/photo-1464226184884-fa280b87c399?auto=format&fit=crop&w=900&q=80",
        "g5": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1200&q=80",
        "svc1": "https://images.unsplash.com/photo-1558904541-efa843a96f01?auto=format&fit=crop&w=700&q=80",
        "svc2": "https://images.unsplash.com/photo-1416879595882-3373a0480b5b?auto=format&fit=crop&w=700&q=80",
        "svc3": "https://images.unsplash.com/photo-1592419044706-39796d40f98c?auto=format&fit=crop&w=700&q=80",
    },
    "tailor": {
        "hero": "https://images.unsplash.com/photo-1558171813-4c088753af8f?auto=format&fit=crop&w=1800&q=80",
        "hero2": "https://images.unsplash.com/photo-1594938298603-c8148c4dae35?auto=format&fit=crop&w=900&q=80",
        "g1": "https://images.unsplash.com/photo-1507679799987-c73779587ccf?auto=format&fit=crop&w=900&q=80",
        "g2": "https://images.unsplash.com/photo-1489987707025-afc232f7ea0f?auto=format&fit=crop&w=900&q=80",
        "g3": "https://images.unsplash.com/photo-1558769132-cb1aea458c5e?auto=format&fit=crop&w=900&q=80",
        "g4": "https://images.unsplash.com/photo-1441986300917-64674bd600d8?auto=format&fit=crop&w=900&q=80",
        "g5": "https://images.unsplash.com/photo-1556905055-8f358a7a47b2?auto=format&fit=crop&w=1200&q=80",
        "svc1": "https://images.unsplash.com/photo-1594938298603-c8148c4dae35?auto=format&fit=crop&w=700&q=80",
        "svc2": "https://images.unsplash.com/photo-1558171813-4c088753af8f?auto=format&fit=crop&w=700&q=80",
        "svc3": "https://images.unsplash.com/photo-1507679799987-c73779587ccf?auto=format&fit=crop&w=700&q=80",
    },
}

BUSINESSES = [
    {
        "slug": "cheyenne-square-barber",
        "name": "Cheyenne Square Barber Shop",
        "short": "Cheyenne Square",
        "tagline": "Traditional cuts. Sharp fades. North Las Vegas classic.",
        "headline": "Walk in looking ordinary.",
        "headline_em": "Walk out looking sharp.",
        "lede": "Cheyenne Square Barber Shop on Civic Center Drive — trusted local barbers with a 4.9-star Google reputation. Classic cuts, fades, and real chair-side craft.",
        "category": "barber",
        "phone": "(702) 399-2194",
        "tel": "+17023992194",
        "address": "3250 Civic Center Dr, North Las Vegas, NV 89030",
        "area": "North Las Vegas · Civic Center",
        "rating": "4.9",
        "reviews": "43+",
        "hours": "Call for today's hours · Walk-ins welcome when chairs open",
        "presence": "Google & Yelp listings only — no branded website",
        "angle": "Turn 4.9-star reputation into direct bookings instead of lost Google clicks.",
        "services": [
            ("Signature Cut", "Clean classic cut with attention to line-up and finish", "Call"),
            ("Skin Fade", "Tight blend from skin to length — modern shop standard", "Call"),
            ("Beard Shape-Up", "Line, shape, and clean edges for a finished look", "Call"),
            ("Kids Cut", "Patient chair time for younger clients", "Call"),
        ],
        "pills": ["4.9★ Google", "Walk-ins", "Fades & classics", "North Las Vegas"],
        "marquee": ["Skin fades", "Classic cuts", "Beard line-ups", "Walk-ins welcome", "4.9-star shop", "Civic Center Dr"],
        "accent": "#e8b86d",
        "accent2": "#f5d79a",
        "bg": "#0c0a08",
        "panel": "#16120e",
        "fonts": ("DM Sans", "Playfair Display"),
        "cta": "Book a chair",
        "nav": [("Services", "services"), ("Gallery", "gallery"), ("Why us", "why"), ("Visit", "visit")],
        "process": [
            ("Sit down", "Tell your barber the look — photo or words work."),
            ("Cut & blend", "Classic technique, modern fade precision."),
            ("Finish", "Hot towel / edge clean-up so it photographs clean."),
            ("Book again", "A site makes rebooking one tap — not a search hunt."),
        ],
        "roi": "One extra cut or regular client per week can cover a managed website plan.",
    },
    {
        "slug": "good-luck-barber-studio",
        "name": "Good Luck Barber Studio",
        "short": "Good Luck",
        "tagline": "Downtown LV barber studio · free parking · sharp work.",
        "headline": "Good luck finding a fresher cut",
        "headline_em": "downtown.",
        "lede": "Good Luck Barber Studio at 616 S Las Vegas Blvd — 5-star energy, free parking, and barbers who take the craft seriously. Right now you only have a bare Square page.",
        "category": "barber",
        "phone": "(702) 704-3267",
        "tel": "+17027043267",
        "address": "616 S Las Vegas Blvd Ste B, Las Vegas, NV 89101",
        "area": "Downtown Las Vegas",
        "rating": "5.0",
        "reviews": "53+",
        "hours": "Tue–Sat 9:00am–6:00pm · Mon closed · Sun by appointment (select barbers)",
        "presence": "Square.site template only — no branded website",
        "angle": "Upgrade the Square placeholder into a fade gallery + book CTA that wins 'barber near me'.",
        "services": [
            ("Studio Cut", "Precision cut tailored to face shape and hair type", "Call"),
            ("Fade Package", "Skin-to-length blend with clean line-up", "Call"),
            ("Cut + Beard", "Full head + beard sculpt for a complete reset", "Call"),
            ("Appointment Priority", "Call/text to lock a chair with your barber", "Call"),
        ],
        "pills": ["5.0★", "Free parking", "DTLV", "Tue–Sat"],
        "marquee": ["Downtown LV", "Free parking", "5-star studio", "Fades", "Line-ups", "Walk-ins & appts"],
        "accent": "#7c5cff",
        "accent2": "#b8a4ff",
        "bg": "#08080f",
        "panel": "#12121c",
        "fonts": ("Inter", "Syne"),
        "cta": "Call the studio",
        "nav": [("Services", "services"), ("Gallery", "gallery"), ("Why us", "why"), ("Visit", "visit")],
        "process": [
            ("Pick your barber", "Evan, Jimmy, Nacho & crew — call for availability."),
            ("Show the look", "Reference photos make the cut cleaner, faster."),
            ("Chair time", "Tue–Sat flow with free parking on site."),
            ("Stay booked", "A real site keeps regulars from forgetting the number."),
        ],
        "roi": "53 five-star reviews deserve a site that converts — not a bare booking template.",
    },
    {
        "slug": "valencia-nails-spa",
        "name": "Valencia Nails & Spa",
        "short": "Valencia Nails",
        "tagline": "Full-service nails on N Eastern · late hours · walk-ins.",
        "headline": "Nails that stop the scroll.",
        "headline_em": "A salon site that books them.",
        "lede": "Valencia Nails & Spa at 568 N Eastern Ave — hundreds of reviews, Instagram energy, and long evening hours. Clients currently land on Yelp/Fresha instead of a branded salon site.",
        "category": "nails",
        "phone": "(702) 366-7084",
        "tel": "+17023667084",
        "address": "568 N Eastern Ave Ste B, Las Vegas, NV 89101",
        "area": "East Las Vegas · N Eastern",
        "rating": "4.1+",
        "reviews": "230+",
        "hours": "Mon–Sat 9:00am–11:00pm · Sun 10:00am–8:00pm",
        "presence": "Yelp / Fresha / Instagram — no branded website (menu historically a Google Doc)",
        "angle": "230+ reviews + late hours = demand. A photo-first site turns searches into seat fills.",
        "services": [
            ("Gel Manicure", "Long-wear color with clean cuticle work", "Call"),
            ("Acrylic / Extensions", "Full sets and fills built for durability", "Call"),
            ("Dip Powder", "Strong color without the UV wait for many clients", "Call"),
            ("Pedicure Escape", "Soak, detail, polish — evening-friendly hours", "Call"),
        ],
        "pills": ["230+ reviews", "Open late", "Gel & acrylic", "Walk-ins"],
        "marquee": ["Gel", "Acrylic", "Dip", "Pedicures", "Open late", "N Eastern Ave", "Lashes & nails"],
        "accent": "#ff4d8d",
        "accent2": "#ffb3d1",
        "bg": "#10080c",
        "panel": "#1a1014",
        "fonts": ("Outfit", "Cormorant Garamond"),
        "cta": "Call to book",
        "nav": [("Services", "services"), ("Gallery", "gallery"), ("Hours", "visit"), ("Book", "visit")],
        "process": [
            ("Call or walk in", "Late hours make after-work sets easy."),
            ("Pick the set", "Gel, acrylic, dip, art — show inspo photos."),
            ("Sit & style", "Photo-ready nails before you leave."),
            ("Rebook faster", "A real menu online stops price/texting friction."),
        ],
        "roi": "A few extra gel sets or fills per month covers a managed site plan easily.",
    },
    {
        "slug": "raindrops-barber",
        "name": "Raindrops Barber Shop",
        "short": "Raindrops",
        "tagline": "Charleston Blvd craft · clean shop · serious barbers.",
        "headline": "Fresh cuts.",
        "headline_em": "Zero drought in the chair.",
        "lede": "Raindrops Barber Shop at 1829 E Charleston Blvd — strong review volume and a Booksy link, but no branded website that owns the story, gallery, and call-to-action.",
        "category": "barber",
        "phone": "(702) 485-7407",
        "tel": "+17024857407",
        "address": "1829 E Charleston Blvd #103, Las Vegas, NV 89104",
        "area": "East Charleston · Downtown corridor",
        "rating": "5.0",
        "reviews": "270+",
        "hours": "Daily hours vary · Call/text to confirm · Appts recommended",
        "presence": "Booksy booking page + listings — no branded website",
        "angle": "270+ five-star signals + Booksy only = huge chance to own Google clicks with a real brand site.",
        "services": [
            ("Adult Haircut", "Full service cut with blend and finish", "From $40*"),
            ("Kids Haircut", "Youth cuts with careful line work", "From $35*"),
            ("Shape-Up", "Quick edge-up when you need a refresh", "Call"),
            ("Beard Work", "Shape and clean for a complete look", "Call"),
        ],
        "pills": ["5.0★", "270+ reviews", "Booksy + walk-ins", "Charleston"],
        "marquee": ["Fades", "Line-ups", "Beards", "Kids cuts", "5-star shop", "E Charleston"],
        "accent": "#3dd6c6",
        "accent2": "#8af0e4",
        "bg": "#070b0c",
        "panel": "#0e1618",
        "fonts": ("Manrope", "Space Grotesk"),
        "cta": "Call Raindrops",
        "nav": [("Services", "services"), ("Gallery", "gallery"), ("Why us", "why"), ("Visit", "visit")],
        "process": [
            ("Reserve or walk in", "Appts recommended at peak; call to check."),
            ("Talk the cut", "Texture, length, and fade height locked in."),
            ("Execute", "Clean shop standards, consistent finish."),
            ("Return clients", "Website = always-on shop card in their pocket."),
        ],
        "roi": "*Sample menu prices from public Booksy listing — confirm on call. Site pays for itself with a few extra weekly chairs.",
        "price_note": True,
    },
    {
        "slug": "ace-barbershop-dtlv",
        "name": "Ace Barbershop DTLV",
        "short": "Ace DTLV",
        "tagline": "Woman-owned · LGBTQ+ friendly · downtown fades.",
        "headline": "Ace level fades.",
        "headline_em": "Downtown energy.",
        "lede": "Ace Barbershop on E Charleston — Black-owned, Latina-owned, woman-owned, LGBTQ+ friendly. Walk-ins accepted, appointments prioritized. Online presence is Instagram + a bare booking tool.",
        "category": "barber",
        "phone": "(725) 206-9049",
        "tel": "+17252069049",
        "address": "1203 E Charleston Blvd #160, Las Vegas, NV 89104",
        "area": "Downtown / E Charleston",
        "rating": "5.0",
        "reviews": "40+",
        "hours": "Tue–Sat daytime hours · Mon closed · Call/text to confirm",
        "presence": "Instagram + Kalendir booking — no branded website",
        "angle": "Strong identity story + IG following deserves a real site, not just a link-in-bio.",
        "services": [
            ("Signature Fade", "Crisp blend with clean line-up", "Call/Text"),
            ("All-Over Cut", "Even length, clean finish", "Call/Text"),
            ("Shape-Up", "Edge-up refresh between full cuts", "Call/Text"),
            ("Walk-In Friendly", "Appts prioritized — walk-ins when chairs open", "Call/Text"),
        ],
        "pills": ["Woman-owned", "LGBTQ+ friendly", "Walk-ins", "DTLV"],
        "marquee": ["Fades", "Line-ups", "Inclusive shop", "Walk-ins welcome", "E Charleston", "Call/Text 725"],
        "accent": "#ff6b35",
        "accent2": "#ffb089",
        "bg": "#0a0808",
        "panel": "#161110",
        "fonts": ("Inter", "Archivo Black"),
        "cta": "Call/Text Ace",
        "nav": [("Services", "services"), ("Gallery", "gallery"), ("Why us", "why"), ("Visit", "visit")],
        "process": [
            ("Call or text", "(725) 206-9049 — appts prioritized."),
            ("Walk in if open", "Chairs fill fast; text ahead when you can."),
            ("Get the cut", "Inclusive shop, serious barbering."),
            ("Share the look", "Site + gallery turns IG love into bookings."),
        ],
        "roi": "Identity-forward brands convert harder with a real homepage — not only Instagram.",
    },
    {
        "slug": "lous-auto-repair",
        "name": "Lou's Auto Repair LLC",
        "short": "Lou's Auto",
        "tagline": "Honest diagnostics & repair · Las Vegas valley.",
        "headline": "Broke down?",
        "headline_em": "Call Lou — not a chain.",
        "lede": "Lou's Auto Repair LLC at 222 S 17th Street — 4.9-star mobile and shop service with Instagram proof. Public booking is a bare Yocale page. Breakdown searches reward the most credible result.",
        "category": "auto",
        "phone": "(702) 468-4148",
        "tel": "+17024684148",
        "address": "222 S 17th St, Las Vegas, NV 89101",
        "area": "Central Las Vegas · mobile-capable",
        "rating": "4.9",
        "reviews": "10+",
        "hours": "Mon–Sat daytime service · Call for same-day availability",
        "presence": "Yocale booking + Instagram/Facebook — no real branded website",
        "angle": "Make 'mechanic near me' trust you instantly with services, hours, and tap-to-call.",
        "services": [
            ("Diagnostics", "Find the real issue before you pay for parts", "Call"),
            ("Brakes & Suspension", "Safe stops and confident handling", "Call"),
            ("Maintenance", "Oil, fluids, filters — keep it reliable", "Call"),
            ("Mobile / Shop", "Flexible service when you can't wait at a dealer", "Call"),
        ],
        "pills": ["4.9★", "Diagnostics", "Mobile + shop", "Tap-to-call"],
        "marquee": ["Brakes", "Diagnostics", "Suspension", "Oil service", "Honest quotes", "Las Vegas"],
        "accent": "#f5a623",
        "accent2": "#ffd27a",
        "bg": "#0b0c10",
        "panel": "#14161d",
        "fonts": ("IBM Plex Sans", "Barlow Condensed"),
        "cta": "Call Lou now",
        "nav": [("Services", "services"), ("Gallery", "gallery"), ("Why us", "why"), ("Contact", "visit")],
        "process": [
            ("Call with symptoms", "Noise, light, leak — describe what you feel."),
            ("Diagnose", "Honest testing before the parts roulette."),
            ("Approve & repair", "Clear next steps, no mystery invoices."),
            ("Drive confident", "A website captures emergencies 24/7 while you work."),
        ],
        "roi": "One booked diagnostic or brake job can cover months of a managed website.",
    },
    {
        "slug": "smaltz-mobile-detailing",
        "name": "Smaltz Mobile Detailing",
        "short": "Smaltz",
        "tagline": "We come to you · Las Vegas · Henderson · Summerlin.",
        "headline": "Showroom shine.",
        "headline_em": "At your driveway.",
        "lede": "Smaltz Mobile Detailing — perfect 5-star reputation, 90+ reviews, Instagram-first business. Cars, trucks, SUVs, boats, RVs. No branded website means quote requests die in DMs.",
        "category": "detail",
        "phone": "(702) 588-2401",
        "tel": "+17025882401",
        "address": "Mobile · Las Vegas Valley (Hacienda Ave base area 89118)",
        "area": "Las Vegas · Henderson · Boulder City · Summerlin",
        "rating": "5.0",
        "reviews": "91+",
        "hours": "Approx 7:00am–7:00pm · Call/text to schedule",
        "presence": "Instagram + Facebook + Yelp — no branded website",
        "angle": "Detailing sells on photos + convenience. A gallery + quote form kills phone tag.",
        "services": [
            ("Maintenance Wash", "Keep the daily driver clean between full details", "Text"),
            ("Full Interior", "Deep vacuum, plastics, glass, odor-conscious clean", "Text"),
            ("Exterior Detail", "Foam, decon, wheels, gloss finish", "Text"),
            ("Premium / Specialty", "Boats, RVs, aircraft — ask for package options", "Text"),
        ],
        "pills": ["5.0★", "91+ reviews", "Mobile", "Valley-wide"],
        "marquee": ["Mobile detail", "Interior deep clean", "Exterior gloss", "SUVs & trucks", "Boats & RVs", "Call/Text 702"],
        "accent": "#2ad9e6",
        "accent2": "#c6ff3d",
        "bg": "#06080c",
        "panel": "#0e1218",
        "fonts": ("Inter", "Outfit"),
        "cta": "Text for a quote",
        "nav": [("Packages", "services"), ("Gallery", "gallery"), ("Why us", "why"), ("Book", "visit")],
        "process": [
            ("Text photos", "Send vehicle type + condition for a faster quote."),
            ("Pick a package", "Wash, interior, full detail, or specialty."),
            ("We roll to you", "Home or work — no waiting room."),
            ("Reveal", "Before/after content you can post (and we can feature)."),
        ],
        "roi": "One ceramic-level or full detail booking can pay for setup + months of hosting.",
    },
    {
        "slug": "perez-lawn-care",
        "name": "Perez Maintenance & Lawn Care",
        "short": "Perez Lawn",
        "tagline": "Desert-smart lawn & property maintenance · Las Vegas.",
        "headline": "Yards that look cared for.",
        "headline_em": "Quotes that convert.",
        "lede": "Perez Maintenance & Lawn Care — 4.9 stars and 30+ reviews with zero website. Homeowners vet crews online before letting anyone through the gate.",
        "category": "lawn",
        "phone": "(702) 769-8093",
        "tel": "+17027698093",
        "address": "Serving Las Vegas (841 Crazyhorse Way area · 89110)",
        "area": "Las Vegas valley lawn routes",
        "rating": "4.9",
        "reviews": "30+",
        "hours": "Seasonal crew hours · Call for estimate windows",
        "presence": "Google listing only — no website",
        "angle": "Before/after gallery + quote form lets Perez book more yards and raise prices with proof.",
        "services": [
            ("Lawn Mowing", "Consistent cuts on a reliable route schedule", "Quote"),
            ("Cleanup & Debris", "Leaf, trash, and seasonal resets", "Quote"),
            ("Maintenance Plans", "Weekly/biweekly property care homeowners trust", "Quote"),
            ("Irrigation Check", "Catch desert-waste issues before the bill spikes", "Quote"),
        ],
        "pills": ["4.9★", "30+ reviews", "Maintenance plans", "Local crew"],
        "marquee": ["Mowing", "Cleanups", "Desert lawns", "Curb appeal", "Reliable routes", "Free quotes"],
        "accent": "#5dce6a",
        "accent2": "#b8f0a8",
        "bg": "#071009",
        "panel": "#0f1a12",
        "fonts": ("Nunito Sans", "Fraunces"),
        "cta": "Request a quote",
        "nav": [("Services", "services"), ("Gallery", "gallery"), ("Why us", "why"), ("Quote", "visit")],
        "process": [
            ("Call or form", "Share address + yard size + how often you need service."),
            ("Walkthrough", "We confirm scope and a clear quote."),
            ("On the route", "Show up, cut clean, leave it sharp."),
            ("Stay booked", "Recurring plans = predictable income + happy HOAs."),
        ],
        "roi": "One new monthly yard account can cover the website for the whole year.",
    },
    {
        "slug": "casa-victoria-alterations",
        "name": "Alterations Casa-Victoria",
        "short": "Casa-Victoria",
        "tagline": "Expert alterations & fittings · W Charleston.",
        "headline": "The dress fits.",
        "headline_em": "The site should too.",
        "lede": "Alterations Casa-Victoria at 2202 W Charleston Blvd — 5-star tailor work for zippers, hems, formalwear, and clever redesigns. Urgent 'tailor near me' searches currently find directories, not you.",
        "category": "tailor",
        "phone": "(702) 994-1629",
        "tel": "+17029941629",
        "address": "2202 W Charleston Blvd Ste 15, Las Vegas, NV 89102",
        "area": "West Charleston",
        "rating": "5.0",
        "reviews": "10+",
        "hours": "Call for fitting hours · Appointment-friendly",
        "presence": "Yelp / Maps only — no website",
        "angle": "Urgent alteration searches convert on turnaround + map + phone. Own that page.",
        "services": [
            ("Hemming", "Pants, dresses, formalwear — clean finish", "Call"),
            ("Zippers & Repairs", "Rescue the piece you already love", "Call"),
            ("Take-In / Let-Out", "Structure that flatters without looking 'altered'", "Call"),
            ("Special Occasion", "Event timelines need a real contact path", "Call"),
        ],
        "pills": ["5.0★", "Formalwear", "Repairs", "W Charleston"],
        "marquee": ["Hemming", "Zippers", "Bridal/event", "Take-ins", "Repairs", "Custom fits"],
        "accent": "#c9a227",
        "accent2": "#f0d78c",
        "bg": "#0c0a0f",
        "panel": "#16121a",
        "fonts": ("Libre Franklin", "Cormorant"),
        "cta": "Call for a fitting",
        "nav": [("Services", "services"), ("Gallery", "gallery"), ("Why us", "why"), ("Visit", "visit")],
        "process": [
            ("Call with the piece", "Describe fabric, event date, and the fix."),
            ("Fitting", "Pin, mark, and set expectations."),
            ("Craft", "Clean stitch work you don't notice — you only notice the fit."),
            ("Pickup", "Ready for the photo, the aisle, or the interview."),
        ],
        "roi": "A few wedding or formal jobs a month make a site an easy yes.",
    },
    {
        "slug": "lolas-alterations-bonanza",
        "name": "Lola's Alterations",
        "short": "Lola's",
        "tagline": "Skilled, fast, affordable · East Charleston / swap-meet known.",
        "headline": "Need it fixed today?",
        "headline_em": "Lola's got the needle.",
        "lede": "Lola's Alterations — 4.9 stars and 30+ reviews from clients who praise speed, ingenuity, and fair prices. Strong word-of-mouth, zero website for Google searchers to book ahead.",
        "category": "tailor",
        "phone": "(702) 633-5259",
        "tel": "+17026335259",
        "address": "1720 E Charleston Blvd (area / booth listings vary) · Las Vegas, NV 89104",
        "area": "East Charleston corridor",
        "rating": "4.9",
        "reviews": "32+",
        "hours": "Call ahead — confirm booth/shop hours before you drive",
        "presence": "Google/Yelp only — no website",
        "angle": "Map + hours + services page turns swap-meet foot traffic and Google into planned visits.",
        "services": [
            ("Jeans & Jackets", "Everyday fixes done right — often same-visit when possible", "Call"),
            ("Hems & Tapers", "Clean length and silhouette adjustments", "Call"),
            ("Zippers & Buttons", "Small repairs that save the whole garment", "Call"),
            ("Custom Tweaks", "Creative fixes when off-the-rack almost fits", "Call"),
        ],
        "pills": ["4.9★", "Fast turnaround", "Affordable", "Local favorite"],
        "marquee": ["Hems", "Zippers", "Jeans", "Jackets", "Quick fixes", "Fair prices"],
        "accent": "#e85d75",
        "accent2": "#ffb3c1",
        "bg": "#0f0a0c",
        "panel": "#1a1215",
        "fonts": ("Source Sans 3", "Fraunces"),
        "cta": "Call Lola",
        "nav": [("Services", "services"), ("Gallery", "gallery"), ("Why us", "why"), ("Visit", "visit")],
        "process": [
            ("Call first", "Confirm location/hours — booth setups can vary."),
            ("Bring the piece", "Say the deadline; get a straight answer."),
            ("Expert hands", "Clients rave about clever, fast work."),
            ("Wear it out", "A website captures referrals before they forget the name."),
        ],
        "roi": "Referrals already exist — a site captures them when friends search later.",
    },
]


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def google_fonts_link(f1: str, f2: str) -> str:
    q1 = f1.replace(" ", "+")
    q2 = f2.replace(" ", "+")
    return (
        f"https://fonts.googleapis.com/css2?family={q1}:wght@400;500;600;700;800"
        f"&family={q2}:wght@500;600;700;800&display=swap"
    )


def build_css(b: dict) -> str:
    f1, f2 = b["fonts"]
    return f"""/* {b['name']} — Marius Web Studio premium demo */
:root {{
  --bg: {b['bg']};
  --panel: {b['panel']};
  --elev: color-mix(in srgb, {b['panel']} 80%, white 6%);
  --accent: {b['accent']};
  --accent2: {b['accent2']};
  --text: #f2f0ec;
  --muted: #9a968c;
  --dim: #6a665e;
  --edge: rgba(255,255,255,0.08);
  --edge2: rgba(255,255,255,0.14);
  --glow: color-mix(in srgb, {b['accent']} 45%, transparent);
  --radius: 18px;
  --font: "{f1}", system-ui, sans-serif;
  --display: "{f2}", Georgia, serif;
  --container: 1120px;
  --header-h: 72px;
  --ease: cubic-bezier(0.22, 1, 0.36, 1);
  --sticky: 68px;
}}
*,*::before,*::after{{box-sizing:border-box}}
html{{scroll-behavior:smooth;scroll-padding-top:calc(var(--header-h) + 56px)}}
body{{margin:0;font-family:var(--font);font-size:16px;line-height:1.6;color:var(--text);background:var(--bg);-webkit-font-smoothing:antialiased;overflow-x:hidden;padding-bottom:var(--sticky)}}
@media(min-width:900px){{body{{padding-bottom:0}}}}
img{{max-width:100%;display:block;height:auto}}
a{{color:inherit;text-decoration:none}}
button,input,textarea,select{{font:inherit;color:inherit}}
h1,h2,h3{{font-family:var(--display);line-height:1.1;letter-spacing:-0.03em;font-weight:700;margin:0 0 .45em}}
h1{{font-size:clamp(2.35rem,6.2vw,3.85rem);font-weight:800}}
h2{{font-size:clamp(1.75rem,3.8vw,2.55rem)}}
h3{{font-size:1.2rem}}
p{{margin:0 0 1em}} p:last-child{{margin-bottom:0}}
.container{{width:min(100% - 2rem,var(--container));margin-inline:auto}}
.scroll-progress{{position:fixed;top:0;left:0;height:3px;width:0;z-index:2000;background:linear-gradient(90deg,var(--accent),var(--accent2));box-shadow:0 0 12px var(--glow)}}
.owner-preview{{background:#0a1a12;color:#b8e6c8;font-size:.78rem;padding:.55rem 1rem;text-align:center;border-bottom:1px solid rgba(143,209,79,.25);line-height:1.5}}
.owner-preview strong{{color:#d4f5c8}}
.owner-preview a{{color:#7ee0ff;margin-left:.35rem;text-decoration:underline;text-underline-offset:2px}}
.demo-ribbon{{background:#1a1408;color:#f0c878;text-align:center;font-size:.72rem;font-weight:600;padding:.4rem 1rem;border-bottom:1px solid rgba(240,200,120,.2)}}
.site-header{{position:sticky;top:0;z-index:1000;background:color-mix(in srgb,var(--bg) 82%,transparent);backdrop-filter:blur(16px) saturate(1.3);-webkit-backdrop-filter:blur(16px) saturate(1.3);border-bottom:1px solid var(--edge)}}
.header-row{{display:flex;align-items:center;gap:1rem;min-height:var(--header-h)}}
.logo{{display:flex;align-items:center;gap:.7rem;margin-right:auto}}
.logo-mark{{width:40px;height:40px;border-radius:12px;background:linear-gradient(145deg,rgba(255,255,255,.14),transparent 50%),linear-gradient(135deg,var(--panel),var(--bg));border:1px solid var(--edge2);box-shadow:0 0 22px var(--glow);position:relative;flex-shrink:0}}
.logo-mark::after{{content:"";position:absolute;inset:10px;border-radius:4px;background:linear-gradient(135deg,var(--accent),var(--accent2));box-shadow:0 0 12px var(--glow)}}
.logo-text{{display:flex;flex-direction:column;line-height:1.1}}
.logo-text strong{{font-family:var(--display);font-size:1.02rem}}
.logo-text em{{font-size:.68rem;letter-spacing:.12em;text-transform:uppercase;font-style:normal;color:var(--muted);font-family:var(--font)}}
.nav-desktop{{display:none;gap:1.3rem}}
.nav-desktop a{{font-size:.9rem;font-weight:500;color:var(--muted);transition:color .2s}}
.nav-desktop a:hover{{color:var(--text)}}
.header-call{{display:none}}
.nav-toggle{{width:42px;height:42px;border-radius:10px;border:1px solid var(--edge);background:var(--panel);display:grid;place-items:center;gap:5px;cursor:pointer;padding:0}}
.nav-toggle span{{display:block;width:18px;height:2px;background:var(--text);border-radius:2px;transition:transform .25s var(--ease),opacity .2s}}
.nav-toggle[aria-expanded="true"] span:nth-child(1){{transform:translateY(3.5px) rotate(45deg)}}
.nav-toggle[aria-expanded="true"] span:nth-child(2){{opacity:0}}
.nav-toggle[aria-expanded="true"] span:nth-child(3){{transform:translateY(-3.5px) rotate(-45deg)}}
.nav-mobile{{display:grid;gap:.25rem;padding:0 1rem 1rem;border-bottom:1px solid var(--edge);background:var(--bg)}}
.nav-mobile[hidden]{{display:none}}
.nav-mobile a{{padding:.75rem 0;border-bottom:1px solid var(--edge);color:var(--muted)}}
.btn{{display:inline-flex;align-items:center;justify-content:center;gap:.45rem;border-radius:999px;padding:.72rem 1.25rem;font-weight:600;font-size:.92rem;border:1px solid transparent;cursor:pointer;transition:transform .2s var(--ease),box-shadow .2s,background .2s,border-color .2s;white-space:nowrap}}
.btn:hover{{transform:translateY(-1px)}}
.btn-accent{{background:linear-gradient(135deg,var(--accent),color-mix(in srgb,var(--accent) 70%,var(--accent2)));color:#111;box-shadow:0 8px 28px var(--glow)}}
.btn-accent:hover{{box-shadow:0 12px 36px var(--glow)}}
.btn-ghost{{background:transparent;border-color:var(--edge2);color:var(--text)}}
.btn-ghost:hover{{border-color:var(--accent);color:var(--accent2)}}
.btn-sm{{padding:.55rem 1rem;font-size:.85rem}}
.btn-lg{{padding:.9rem 1.45rem;font-size:1rem}}
.btn-block{{width:100%}}
.pulse{{width:8px;height:8px;border-radius:50%;background:currentColor;box-shadow:0 0 0 0 currentColor;animation:pulse 1.8s infinite}}
@keyframes pulse{{70%{{box-shadow:0 0 0 10px transparent}}100%{{box-shadow:0 0 0 0 transparent}}}}
@media(min-width:900px){{
  .nav-desktop{{display:flex}}
  .header-call{{display:inline-flex}}
  .nav-toggle{{display:none}}
}}
.hero{{position:relative;min-height:min(92vh,820px);display:grid;align-items:center;padding:3.5rem 0 4rem;overflow:hidden}}
.hero-media{{position:absolute;inset:0;z-index:0}}
.hero-media img{{width:100%;height:100%;object-fit:cover;transform:scale(1.04);animation:ken 22s var(--ease) infinite alternate}}
@keyframes ken{{to{{transform:scale(1.12) translate(-1.5%,-1%)}}}}
.hero-overlay{{position:absolute;inset:0;background:
  linear-gradient(120deg, color-mix(in srgb,var(--bg) 92%,transparent) 0%, color-mix(in srgb,var(--bg) 55%,transparent) 48%, color-mix(in srgb,var(--bg) 78%,transparent) 100%),
  radial-gradient(ellipse 60% 50% at 70% 40%, var(--glow), transparent 70%);
}}
.hero-grain{{position:absolute;inset:0;opacity:.07;background-image:url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");pointer-events:none}}
.hero-grid{{position:relative;z-index:1;display:grid;gap:2rem}}
@media(min-width:960px){{.hero-grid{{grid-template-columns:1.15fr .85fr;align-items:center;gap:3rem}}}}
.eyebrow{{display:inline-flex;align-items:center;gap:.5rem;font-size:.78rem;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--accent2);margin-bottom:1rem}}
.eyebrow .dot{{width:8px;height:8px;border-radius:50%;background:var(--accent);box-shadow:0 0 12px var(--glow);animation:pulse 2s infinite}}
.gradient-text{{background:linear-gradient(120deg,var(--accent),var(--accent2),#fff);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}}
.lede{{font-size:1.08rem;color:var(--muted);max-width:36rem}}
.hero-ctas{{display:flex;flex-wrap:wrap;gap:.75rem;margin:1.4rem 0 1.2rem}}
.trust-pills{{display:flex;flex-wrap:wrap;gap:.5rem;list-style:none;padding:0;margin:0}}
.trust-pills li{{font-size:.78rem;font-weight:600;padding:.4rem .75rem;border-radius:999px;border:1px solid var(--edge);background:rgba(255,255,255,.03);color:var(--muted)}}
.hero-card{{background:color-mix(in srgb,var(--panel) 88%,transparent);border:1px solid var(--edge2);border-radius:calc(var(--radius) + 6px);overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.45);backdrop-filter:blur(12px);transform:translateY(12px);opacity:0;animation:rise .9s var(--ease) .2s forwards}}
@keyframes rise{{to{{transform:none;opacity:1}}}}
.hero-card-photo{{position:relative}}
.hero-card-photo img{{width:100%;aspect-ratio:16/10;object-fit:cover}}
.badge-float{{position:absolute;left:1rem;bottom:1rem;background:rgba(0,0,0,.65);backdrop-filter:blur(8px);border:1px solid var(--edge2);padding:.4rem .7rem;border-radius:999px;font-size:.75rem;font-weight:600;color:var(--accent2)}}
.hero-card-body{{padding:1.15rem 1.2rem 1.3rem}}
.mini-stats{{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin-bottom:1rem}}
.mini-stats strong{{display:block;font-family:var(--display);font-size:1.55rem;color:var(--accent2)}}
.mini-stats span{{font-size:.75rem;color:var(--muted)}}
.marquee{{overflow:hidden;border-block:1px solid var(--edge);background:color-mix(in srgb,var(--panel) 70%,transparent);padding:.85rem 0}}
.marquee-track{{display:flex;gap:1.5rem;width:max-content;animation:marquee 28s linear infinite;font-weight:600;font-size:.85rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}}
.marquee-track span:nth-child(even){{color:var(--accent)}}
@keyframes marquee{{to{{transform:translateX(-50%)}}}}
.section{{padding:5rem 0}}
.section-alt{{background:linear-gradient(180deg,color-mix(in srgb,var(--panel) 55%,transparent),transparent);border-block:1px solid var(--edge)}}
.section-head{{max-width:40rem;margin-bottom:2.5rem}}
.section-lead{{color:var(--muted);font-size:1.05rem}}
.pkg-grid{{display:grid;gap:1.25rem}}
@media(min-width:800px){{.pkg-grid{{grid-template-columns:repeat(3,1fr)}}}}
.pkg{{background:var(--panel);border:1px solid var(--edge);border-radius:var(--radius);overflow:hidden;display:flex;flex-direction:column;transition:transform .35s var(--ease),border-color .25s,box-shadow .35s}}
.pkg:hover{{transform:translateY(-6px);border-color:color-mix(in srgb,var(--accent) 45%,var(--edge));box-shadow:0 24px 50px rgba(0,0,0,.35)}}
.pkg-hot{{border-color:color-mix(in srgb,var(--accent) 55%,var(--edge));box-shadow:0 0 0 1px color-mix(in srgb,var(--accent) 25%,transparent),0 20px 50px rgba(0,0,0,.3);position:relative}}
.pkg-tag{{position:absolute;top:1rem;right:1rem;z-index:2;background:var(--accent);color:#111;font-size:.68rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;padding:.35rem .6rem;border-radius:999px}}
.pkg-media img{{width:100%;aspect-ratio:16/11;object-fit:cover;transition:transform .6s var(--ease)}}
.pkg:hover .pkg-media img{{transform:scale(1.05)}}
.pkg-body{{padding:1.2rem 1.2rem 1.35rem;display:flex;flex-direction:column;flex:1;gap:.55rem}}
.pkg-price{{font-family:var(--display);font-size:1.35rem;color:var(--accent2);margin:0}}
.pkg-body p{{color:var(--muted);font-size:.95rem}}
.pkg-body ul{{margin:0 0 .8rem;padding-left:1.1rem;color:var(--muted);font-size:.9rem;flex:1}}
.pkg-body li{{margin:.25rem 0}}
.gallery-grid{{display:grid;grid-template-columns:repeat(2,1fr);gap:.85rem}}
@media(min-width:800px){{.gallery-grid{{grid-template-columns:repeat(4,1fr);grid-template-rows:auto}}}}
.gal{{position:relative;border-radius:14px;overflow:hidden;border:1px solid var(--edge);aspect-ratio:1;margin:0}}
.gal-lg{{grid-column:span 2;grid-row:span 2;aspect-ratio:auto;min-height:280px}}
.gal-wide{{grid-column:span 2;aspect-ratio:21/9}}
.gal img{{width:100%;height:100%;object-fit:cover;transition:transform .7s var(--ease)}}
.gal:hover img{{transform:scale(1.07)}}
.gal figcaption{{position:absolute;left:0;right:0;bottom:0;padding:.75rem 1rem;background:linear-gradient(transparent,rgba(0,0,0,.75));font-size:.8rem;font-weight:600;color:var(--accent2)}}
.why-grid{{display:grid;gap:1rem}}
@media(min-width:800px){{.why-grid{{grid-template-columns:repeat(3,1fr)}}}}
.why-card{{padding:1.4rem;border-radius:var(--radius);background:var(--panel);border:1px solid var(--edge);transition:border-color .25s,transform .3s var(--ease)}}
.why-card:hover{{border-color:color-mix(in srgb,var(--accent) 40%,var(--edge));transform:translateY(-3px)}}
.why-card .ic{{display:grid;place-items:center;width:42px;height:42px;border-radius:12px;background:color-mix(in srgb,var(--accent) 18%,transparent);color:var(--accent2);font-weight:800;margin-bottom:1rem}}
.why-card p{{color:var(--muted);font-size:.95rem}}
.process{{list-style:none;margin:0;padding:0;display:grid;gap:1rem}}
@media(min-width:800px){{.process{{grid-template-columns:repeat(4,1fr)}}}}
.process li{{background:var(--panel);border:1px solid var(--edge);border-radius:var(--radius);padding:1.25rem;position:relative;overflow:hidden}}
.step-num{{font-family:var(--display);font-size:2rem;color:color-mix(in srgb,var(--accent) 55%,transparent);line-height:1;display:block;margin-bottom:.6rem}}
.process h3{{margin-bottom:.35rem}}
.process p{{color:var(--muted);font-size:.92rem}}
.visit-grid{{display:grid;gap:1.5rem}}
@media(min-width:860px){{.visit-grid{{grid-template-columns:1.1fr .9fr}}}}
.visit-card,.quote-card{{background:var(--panel);border:1px solid var(--edge);border-radius:calc(var(--radius) + 4px);padding:1.5rem}}
.visit-card h3,.quote-card h3{{margin-bottom:.8rem}}
.meta-list{{list-style:none;margin:0;padding:0;display:grid;gap:.85rem}}
.meta-list li{{display:grid;gap:.15rem;padding-bottom:.85rem;border-bottom:1px solid var(--edge)}}
.meta-list strong{{font-size:.75rem;letter-spacing:.1em;text-transform:uppercase;color:var(--accent2)}}
.meta-list span,.meta-list a{{color:var(--muted)}}
.meta-list a:hover{{color:var(--accent2)}}
.quote-card label{{display:grid;gap:.35rem;font-size:.85rem;color:var(--muted);margin-bottom:.85rem}}
.quote-card input,.quote-card select,.quote-card textarea{{width:100%;padding:.75rem .9rem;border-radius:12px;border:1px solid var(--edge);background:var(--bg);color:var(--text)}}
.quote-card input:focus,.quote-card select:focus,.quote-card textarea:focus{{outline:none;border-color:var(--accent);box-shadow:0 0 0 3px var(--glow)}}
.quote-card textarea{{min-height:100px;resize:vertical}}
.form-note{{font-size:.78rem;color:var(--dim);margin-top:.75rem}}
.rating-band{{display:flex;flex-wrap:wrap;gap:1.5rem;align-items:center;padding:1.5rem;border-radius:var(--radius);border:1px solid var(--edge);background:linear-gradient(120deg,color-mix(in srgb,var(--accent) 12%,var(--panel)),var(--panel))}}
.rating-band .big{{font-family:var(--display);font-size:3rem;line-height:1;color:var(--accent2)}}
.rating-band .stars{{color:var(--accent);letter-spacing:.15em;font-size:1.1rem}}
.final{{padding:5rem 0;text-align:center;position:relative;overflow:hidden}}
.final::before{{content:"";position:absolute;inset:20% 10%;background:radial-gradient(circle,var(--glow),transparent 65%);pointer-events:none}}
.final .container{{position:relative}}
.final p{{color:var(--muted);max-width:34rem;margin:0 auto 1.5rem}}
footer{{border-top:1px solid var(--edge);padding:2.5rem 0 6rem;color:var(--muted);font-size:.9rem}}
@media(min-width:900px){{footer{{padding-bottom:2.5rem}}}}
footer .logo-text strong{{font-size:1.1rem;color:var(--text)}}
.footer-grid{{display:grid;gap:1.2rem}}
@media(min-width:700px){{.footer-grid{{grid-template-columns:1.2fr 1fr 1fr;align-items:start}}}}
footer a:hover{{color:var(--accent2)}}
.footer-sample{{margin-top:1.5rem;padding-top:1rem;border-top:1px solid var(--edge);font-size:.8rem;color:var(--dim)}}
.sticky-cta{{position:fixed;left:0;right:0;bottom:0;z-index:900;display:flex;gap:.5rem;padding:.65rem .85rem;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(14px);border-top:1px solid var(--edge)}}
.sticky-cta .btn{{flex:1}}
@media(min-width:900px){{.sticky-cta{{display:none}}}}
.reveal{{opacity:0;transform:translateY(22px);transition:opacity .7s var(--ease),transform .7s var(--ease)}}
.reveal.in{{opacity:1;transform:none}}
.reveal.d1{{transition-delay:.08s}}
.reveal.d2{{transition-delay:.16s}}
.reveal.d3{{transition-delay:.24s}}
@media(prefers-reduced-motion:reduce){{
  *,*::before,*::after{{animation-duration:.01ms !important;animation-iteration-count:1 !important;transition-duration:.01ms !important}}
  .hero-media img{{animation:none}}
  .reveal{{opacity:1;transform:none}}
}}
"""


def build_js() -> str:
    return """(() => {
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const bar = document.getElementById("scroll-progress");
  const onScroll = () => {
    if (!bar) return;
    const h = document.documentElement;
    const max = h.scrollHeight - h.clientHeight;
    bar.style.width = `${max > 0 ? (h.scrollTop / max) * 100 : 0}%`;
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  const toggle = document.querySelector(".nav-toggle");
  const mobile = document.getElementById("mobile-nav");
  if (toggle && mobile) {
    toggle.addEventListener("click", () => {
      const open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      mobile.hidden = open;
    });
    mobile.querySelectorAll("a").forEach((a) => {
      a.addEventListener("click", () => {
        toggle.setAttribute("aria-expanded", "false");
        mobile.hidden = true;
      });
    });
  }

  const reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            e.target.classList.add("in");
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -30px 0px" }
    );
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("in"));
  }

  const counters = document.querySelectorAll("[data-count]");
  let counted = false;
  const runCounts = () => {
    if (counted) return;
    counted = true;
    counters.forEach((el) => {
      const target = Number(el.getAttribute("data-count")) || 0;
      const prefix = el.getAttribute("data-prefix") || "";
      const suffix = el.getAttribute("data-suffix") || "";
      const decimals = el.getAttribute("data-decimals");
      if (reduce) {
        el.textContent = decimals
          ? `${prefix}${target.toFixed(Number(decimals))}${suffix}`
          : `${prefix}${target}${suffix}`;
        return;
      }
      const start = performance.now();
      const dur = 1100;
      const tick = (now) => {
        const t = Math.min(1, (now - start) / dur);
        const eased = 1 - Math.pow(1 - t, 3);
        const val = target * eased;
        el.textContent = decimals
          ? `${prefix}${val.toFixed(Number(decimals))}${suffix}`
          : `${prefix}${Math.round(val)}${suffix}`;
        if (t < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    });
  };
  const stats = document.querySelector(".mini-stats") || document.querySelector(".rating-band");
  if (stats && "IntersectionObserver" in window) {
    const cio = new IntersectionObserver(
      ([e]) => {
        if (e.isIntersecting) {
          runCounts();
          cio.disconnect();
        }
      },
      { threshold: 0.35 }
    );
    cio.observe(stats);
  } else {
    runCounts();
  }

  const form = document.getElementById("demo-form");
  if (form) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const tel = form.getAttribute("data-tel");
      const note = document.getElementById("form-status");
      if (note) {
        note.textContent = "Sample form only — connecting you by phone is the fastest path for the real business.";
      }
      if (tel) window.location.href = `tel:${tel}`;
    });
  }
})();
"""


def build_html(b: dict) -> str:
    imgs = IMG[b["category"]]
    f1, f2 = b["fonts"]
    fonts = google_fonts_link(f1, f2)
    slug = b["slug"]
    nav = b["nav"]
    marquee = b["marquee"]
    marquee_html = "".join(f"<span>{esc(x)}</span><span>✦</span>" for x in marquee + marquee)

    services_html = []
    for i, (title, desc, price) in enumerate(b["services"][:3]):
        hot = " pkg-hot" if i == 1 else ""
        tag = '<span class="pkg-tag">Most requested</span>' if i == 1 else ""
        img = imgs[f"svc{i+1}"]
        delay = f" d{i}" if i else ""
        services_html.append(f"""
          <article class="pkg{hot} reveal{delay}">
            {tag}
            <div class="pkg-media">
              <img src="{img}" alt="{esc(title)} — sample photo" loading="lazy" width="700" height="440" />
            </div>
            <div class="pkg-body">
              <h3>{esc(title)}</h3>
              <p class="pkg-price">{esc(price)}</p>
              <p>{esc(desc)}</p>
              <ul>
                <li>Local Las Vegas service</li>
                <li>Tap-to-call from any phone</li>
                <li>Replace with your real menu/pricing</li>
              </ul>
              <a class="btn {'btn-accent' if i==1 else 'btn-ghost'} btn-block" href="tel:{b['tel']}">{esc(b['cta'])}</a>
            </div>
          </article>""")

    process_html = []
    for i, (t, d) in enumerate(b["process"]):
        delay = f" d{i}" if i else ""
        process_html.append(f"""
          <li class="reveal{delay}">
            <span class="step-num">0{i+1}</span>
            <h3>{esc(t)}</h3>
            <p>{esc(d)}</p>
          </li>""")

    pills = "".join(f"<li>{esc(p)}</li>" for p in b["pills"])
    nav_desktop = "".join(f'<a href="#{n[1]}">{esc(n[0])}</a>' for n in nav)
    nav_mobile = "".join(f'<a href="#{n[1]}">{esc(n[0])}</a>' for n in nav)

    rating_num = b["rating"].replace("+", "").replace("★", "")
    try:
        rating_f = float(rating_num)
    except ValueError:
        rating_f = 5.0

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc(b['name'])} | Las Vegas — Marius Web Studio sample</title>
  <meta name="description" content="{esc(b['lede'][:155])}" />
  <meta name="robots" content="noindex, nofollow" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="preconnect" href="https://images.unsplash.com" />
  <link href="{fonts}" rel="stylesheet" />
  <link rel="stylesheet" href="/{slug}/styles.css" />
</head>
<body>
  <div class="scroll-progress" id="scroll-progress" aria-hidden="true"></div>

  <div class="owner-preview">
    <strong>Business owner preview:</strong>
    Sample site — how {esc(b['short'])} could convert local searches into calls.
    First month free · $75/mo managed · Setup special $399
    <a href="tel:+19102645761">Call/text Matt: 910-264-5761</a>
    <a href="mailto:matt@usemarius.com">matt@usemarius.com</a>
    <a href="https://usemarius.com">usemarius.com</a>
  </div>
  <div class="demo-ribbon" role="note">Speculative sample · not the official {esc(b['name'])} website · Real public listing info used where possible</div>

  <header class="site-header">
    <div class="container header-row">
      <a href="#top" class="logo">
        <span class="logo-mark" aria-hidden="true"></span>
        <span class="logo-text">
          <strong>{esc(b['short'])}</strong>
          <em>{esc(b['area'].split('·')[0].strip())}</em>
        </span>
      </a>
      <nav class="nav-desktop" aria-label="Primary">{nav_desktop}</nav>
      <a class="btn btn-accent btn-sm header-call" href="tel:{b['tel']}">
        <span class="pulse" aria-hidden="true"></span>{esc(b['phone'])}
      </a>
      <button class="nav-toggle" type="button" aria-label="Menu" aria-expanded="false" aria-controls="mobile-nav">
        <span></span><span></span><span></span>
      </button>
    </div>
    <nav class="nav-mobile" id="mobile-nav" hidden>
      {nav_mobile}
      <a class="btn btn-accent" href="tel:{b['tel']}">Call {esc(b['phone'])}</a>
    </nav>
  </header>

  <main id="top">
    <section class="hero">
      <div class="hero-media" aria-hidden="true">
        <img src="{imgs['hero']}" alt="" width="1800" height="1200" fetchpriority="high" />
        <div class="hero-overlay"></div>
        <div class="hero-grain"></div>
      </div>
      <div class="container hero-grid">
        <div class="hero-copy">
          <p class="eyebrow"><span class="dot"></span>{esc(b['area'])}</p>
          <h1>{esc(b['headline'])} <span class="gradient-text">{esc(b['headline_em'])}</span></h1>
          <p class="lede">{esc(b['lede'])}</p>
          <div class="hero-ctas">
            <a class="btn btn-accent btn-lg" href="tel:{b['tel']}">{esc(b['cta'])} · {esc(b['phone'])}</a>
            <a class="btn btn-ghost btn-lg" href="#services">See services</a>
          </div>
          <ul class="trust-pills">{pills}</ul>
        </div>
        <aside class="hero-card">
          <div class="hero-card-photo">
            <img src="{imgs['hero2']}" alt="{esc(b['name'])} style sample" width="900" height="560" />
            <span class="badge-float">{esc(b['rating'])}★ · {esc(b['reviews'])} public reviews</span>
          </div>
          <div class="hero-card-body">
            <div class="mini-stats">
              <div>
                <strong data-count="{rating_f}" data-decimals="1">{b['rating']}</strong>
                <span>listed rating</span>
              </div>
              <div>
                <strong data-count="{min(int(''.join(c for c in b['reviews'] if c.isdigit()) or '0'), 999)}">0</strong>
                <span>review signals</span>
              </div>
            </div>
            <a class="btn btn-accent btn-block" href="tel:{b['tel']}">Tap to call</a>
          </div>
        </aside>
      </div>
    </section>

    <div class="marquee" aria-hidden="true">
      <div class="marquee-track">{marquee_html}</div>
    </div>

    <section class="section" id="services">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Services</p>
          <h2>Clear offers. <span class="gradient-text">Faster yes.</span></h2>
          <p class="section-lead">Sample service framing for {esc(b['name'])}. Swap copy and pricing for the real menu — layout already converts.</p>
        </div>
        <div class="pkg-grid">
          {''.join(services_html)}
        </div>
      </div>
    </section>

    <section class="section section-alt" id="gallery">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Gallery</p>
          <h2>Proof that photographs well</h2>
          <p class="section-lead">High-quality stock placeholders matching the trade. Drop in real shop/job photos — same grid, instant credibility.</p>
        </div>
        <div class="gallery-grid">
          <figure class="gal gal-lg reveal">
            <img src="{imgs['g5']}" alt="Feature work sample" loading="lazy" />
            <figcaption>Hero work</figcaption>
          </figure>
          <figure class="gal reveal d1">
            <img src="{imgs['g1']}" alt="Detail sample 1" loading="lazy" />
            <figcaption>Close-up craft</figcaption>
          </figure>
          <figure class="gal reveal d2">
            <img src="{imgs['g2']}" alt="Detail sample 2" loading="lazy" />
            <figcaption>Finish quality</figcaption>
          </figure>
          <figure class="gal reveal">
            <img src="{imgs['g3']}" alt="Detail sample 3" loading="lazy" />
            <figcaption>Atmosphere</figcaption>
          </figure>
          <figure class="gal gal-wide reveal d1">
            <img src="{imgs['g4']}" alt="Wide sample" loading="lazy" />
            <figcaption>Brand moment</figcaption>
          </figure>
        </div>
      </div>
    </section>

    <section class="section" id="why">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Why a real site</p>
          <h2>You already have demand signals</h2>
          <p class="section-lead">{esc(b['presence'])}. {esc(b['angle'])}</p>
        </div>
        <div class="rating-band reveal" style="margin-bottom:2rem">
          <div>
            <div class="big" data-count="{rating_f}" data-decimals="1">{b['rating']}</div>
            <div class="stars">★★★★★</div>
          </div>
          <div>
            <strong style="display:block;font-size:1.15rem;margin-bottom:.35rem">{esc(b['reviews'])} public reviews · {esc(b['rating'])} rating</strong>
            <span style="color:var(--muted)">Ratings pulled from public listings for pitch context. Not fabricated testimonials.</span>
          </div>
        </div>
        <div class="why-grid">
          <article class="why-card reveal">
            <div class="ic">01</div>
            <h3>Own the click</h3>
            <p>Google and Maps send people somewhere. A branded page beats a bare directory when they’re deciding who to call.</p>
          </article>
          <article class="why-card reveal d1">
            <div class="ic">02</div>
            <h3>Tap-to-call everywhere</h3>
            <p>Mobile visitors convert on the phone button. Sticky call CTA + clear services remove friction.</p>
          </article>
          <article class="why-card reveal d2">
            <div class="ic">03</div>
            <h3>Look as good as the work</h3>
            <p>{esc(b['roi'])}</p>
          </article>
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">How it works</p>
          <h2>Simple path from stranger to customer</h2>
        </div>
        <ol class="process">
          {''.join(process_html)}
        </ol>
      </div>
    </section>

    <section class="section" id="visit">
      <div class="container visit-grid">
        <div class="visit-card reveal">
          <h3>Visit / contact</h3>
          <ul class="meta-list">
            <li><strong>Business</strong><span>{esc(b['name'])}</span></li>
            <li><strong>Phone</strong><a href="tel:{b['tel']}">{esc(b['phone'])}</a></li>
            <li><strong>Address</strong><span>{esc(b['address'])}</span></li>
            <li><strong>Hours</strong><span>{esc(b['hours'])}</span></li>
            <li><strong>Area</strong><span>{esc(b['area'])}</span></li>
            <li><strong>Online today</strong><span>{esc(b['presence'])}</span></li>
          </ul>
          <p style="margin-top:1rem"><a class="btn btn-accent" href="tel:{b['tel']}">Call {esc(b['phone'])}</a></p>
        </div>
        <div class="quote-card reveal d1">
          <h3>Sample quote / book form</h3>
          <form id="demo-form" data-tel="{b['tel']}">
            <label>Name<input name="name" type="text" placeholder="Your name" required /></label>
            <label>Phone<input name="phone" type="tel" placeholder="(702) 000-0000" required /></label>
            <label>What do you need?
              <select name="need">
                <option>General question</option>
                <option>Book / appointment</option>
                <option>Price quote</option>
                <option>Something else</option>
              </select>
            </label>
            <label>Details<textarea name="details" placeholder="Tell us what you need…"></textarea></label>
            <button class="btn btn-accent btn-block" type="submit">Submit sample → call business</button>
            <p class="form-note" id="form-status">Demo form routes to a phone call. On a live site this would SMS/email the owner via Marius.</p>
          </form>
        </div>
      </div>
    </section>

    <section class="final">
      <div class="container">
        <p class="eyebrow reveal" style="justify-content:center">{esc(b['tagline'])}</p>
        <h2 class="reveal">{esc(b['headline'])} <span class="gradient-text">{esc(b['headline_em'])}</span></h2>
        <p class="reveal">{esc(b['angle'])}</p>
        <a class="btn btn-accent btn-lg reveal" href="tel:{b['tel']}">{esc(b['cta'])} · {esc(b['phone'])}</a>
      </div>
    </section>
  </main>

  <footer>
    <div class="container footer-grid">
      <div>
        <div class="logo" style="margin-bottom:.75rem">
          <span class="logo-mark" aria-hidden="true"></span>
          <span class="logo-text"><strong>{esc(b['short'])}</strong><em>Las Vegas</em></span>
        </div>
        <p>{esc(b['address'])}</p>
      </div>
      <div>
        <p><strong style="color:var(--text)">Call</strong><br /><a href="tel:{b['tel']}">{esc(b['phone'])}</a></p>
      </div>
      <div>
        <p><strong style="color:var(--text)">Hours</strong><br />{esc(b['hours'])}</p>
      </div>
    </div>
    <div class="container footer-sample">
      Sample preview by Marius Web Studio · not affiliated as the official site ·
      <a href="https://usemarius.com">usemarius.com</a> ·
      <a href="mailto:matt@usemarius.com">matt@usemarius.com</a> ·
      <a href="tel:+19102645761">910-264-5761</a>
    </div>
  </footer>

  <div class="sticky-cta" aria-label="Quick call">
    <a class="btn btn-accent" href="tel:{b['tel']}">Call {esc(b['phone'])}</a>
    <a class="btn btn-ghost" href="#visit">Book / visit</a>
  </div>

  <script src="/{slug}/script.js"></script>
</body>
</html>
"""


def main():
    js = build_js()
    rows = []
    for b in BUSINESSES:
        slug = b["slug"].lower()
        name = b["name"].lower()
        if slug in PORTFOLIO_BLOCKLIST or any(x in name or x in slug for x in PORTFOLIO_BLOCKLIST):
            print(f"SKIP portfolio existing: {b['slug']}")
            continue
        d = ROOT / b["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(build_html(b), encoding="utf-8")
        (d / "styles.css").write_text(build_css(b), encoding="utf-8")
        (d / "script.js").write_text(js, encoding="utf-8")
        rows.append(b)
        print(f"built {b['slug']}")

    # append CSV + README notes
    csv_path = ROOT.parent / "marius_web_batch2_demo_links.csv"
    with csv_path.open("w", encoding="utf-8") as f:
        f.write("Business,Category,Phone,Address,Demo Slug,Live Demo URL,Online Presence,Rating,Reviews,Pitch Angle\n")
        for b in rows:
            url = f"https://demo.usemarius.com/{b['slug']}/"
            f.write(
                f"\"{b['name']}\",\"{b['category']}\",\"{b['phone']}\",\"{b['address']}\","
                f"\"{b['slug']}\",\"{url}\",\"{b['presence']}\",\"{b['rating']}\",\"{b['reviews']}\",\"{b['angle']}\"\n"
            )
    print(f"wrote {csv_path}")


if __name__ == "__main__":
    main()
