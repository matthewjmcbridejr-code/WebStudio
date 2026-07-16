# Marius Web Demo Pages

Static owner-facing sales samples for `demo.usemarius.com`.

**Canonical source:** [`matthewjmcbridejr-code/WebStudio`](https://github.com/matthewjmcbridejr-code/WebStudio). This repository root is the production document root; older local `WEB/demo` snapshots are not authoritative.

**Full portfolio index:** `https://demo.usemarius.com/portfolio/`

The portfolio currently indexes **30 live route folders for 29 businesses**. `/cactus/` is the preserved alternate build for `/cactus-cooler-pools/`. Coverage is enforced with:

```bash
python3 _qa/check_portfolio.py
```

Host this `demo/` directory as the document root for the demo subdomain so these URLs resolve directly.

## Batch 1 (original)

- `https://demo.usemarius.com/acx-llc`
- `https://demo.usemarius.com/detail-central-pros`
- `https://demo.usemarius.com/thai-healing-skye-canyon`
- `https://demo.usemarius.com/legends-barber-skye-canyon`
- `https://demo.usemarius.com/desert-palms-landscaping`
- `https://demo.usemarius.com/odin-handyman`
- `https://demo.usemarius.com/skye-nail-lounge`
- `https://demo.usemarius.com/your-nail-salon-skye`
- `https://demo.usemarius.com/groomer-has-it`
- `https://demo.usemarius.com/pink-nails-hualapai`
- `https://demo.usemarius.com/cactus-cooler-pools`

## Batch 2 (2026-07-14) — verified presence, no branded site

Walk-in / call pitch targets. Real phones, addresses, and public ratings. Stock photos (Unsplash) until owner assets replace them.

**Re-verified 2026-07-14 (domain probe + directory search):** none of these 10 have a real branded website. Booking platforms only (Square/Booksy/Yocale/Fresha/Kalendir) or social/listings. False positives checked: `goodluckbarbers.com` = Singapore shop (not DTLV); `perezlawncare.com` = parked domain; `ace-barbershop.com` = Kansas City; `lousautorepairllc.com` = Michigan.

| Business | Slug | Phone | Why no site |
|---|---|---|---|
| Cheyenne Square Barber Shop | `cheyenne-square-barber` | (702) 399-2194 | Google/Yelp only · 4.9★ pipeline #1 |
| Good Luck Barber Studio | `good-luck-barber-studio` | (702) 704-3267 | Square.site only · 5.0★ DTLV |
| Valencia Nails & Spa | `valencia-nails-spa` | (702) 366-7084 | Yelp/Fresha · 230+ reviews |
| Raindrops Barber Shop | `raindrops-barber` | (702) 485-7407 | Booksy only · 5.0★ 270+ |
| Ace Barbershop DTLV | `ace-barbershop-dtlv` | (725) 206-9049 | IG + Kalendir · inclusive shop |
| Lou's Auto Repair LLC | `lous-auto-repair` | (702) 468-4148 | Yocale only · 4.9★ |
| Smaltz Mobile Detailing | `smaltz-mobile-detailing` | (702) 588-2401 | IG/FB/Yelp · 5.0★ 91+ |
| Perez Maintenance & Lawn Care | `perez-lawn-care` | (702) 769-8093 | Maps only · 4.9★ |
| Alterations Casa-Victoria | `casa-victoria-alterations` | (702) 994-1629 | Maps/Yelp only · 5.0★ |
| Lola's Alterations | `lolas-alterations-bonanza` | (702) 633-5259 | Maps/Yelp only · 4.9★ |

CSV: `../marius_web_batch2_demo_links.csv`  
Regenerate: `python3 demo/_build_batch2.py`

## Batch 3 (2026-07-14) — advanced CSS showcase

Five new no-branded-site prospects, each implemented as a distinct pure HTML/CSS experience with no JavaScript or UI libraries.

| Business | Slug | Phone | Visual direction |
|---|---|---|---|
| Las Vegas Books | `las-vegas-books` | (702) 758-5685 | Literary aurora + 3D book sculpture |
| Grooming by Darcy | `grooming-by-darcy` | (702) 396-3000 | Iridescent bubbles + glass pet card |
| Alex's Shoe & Jewelry Repair | `alexs-shoe-jewelry-repair` | (702) 436-1493 | Obsidian atelier + precision dial |
| Jova's Shoe Repair | `jovas-shoe-repair` | (702) 734-0002 | Stitched leather + heritage timeline |
| Tony's Alteration & Shoe Care | `tonys-alteration-shoe-care` | (702) 538-7670 | Kinetic measurement grid + fit card |

CSV: `../marius_web_batch3_demo_links.csv`

## Restored walk-in demos (2026-07-15)

| Business | Slug | Pitch angle |
|---|---|---|
| Bark Place Grooming | `bark-place-grooming-centennial` | Replace a parked advertised domain with a branded front door to Pawfinity booking |
| Nex Level Barbershop | `nex-level-barbershop-centennial` | Replace a weak third-party profile with a clean owner-led page and Booksy path |
| Nuevo San Salvador Restaurant | `nuevo-san-salvador` | Put the menu, 750+ reviews, location, and ordering path on one branded page |

If the hosting platform currently points `demo.usemarius.com` somewhere else, add or update the external DNS/hosting mapping outside this static workspace. No secrets or provider config are stored here.
