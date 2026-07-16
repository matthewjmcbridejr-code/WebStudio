# Deployment Receipt

Latest production deployment: 2026-07-15.

- Canonical source: `matthewjmcbridejr-code/WebStudio`
- Active Vercel project: `mariushosting/usemarius-demos`
- Production deployment: `dpl_DJakHw8Py9BN1H4Qqcb9M3ZTrDcA`
- Production URL: `https://usemarius-demos-cp967p7a7-mariushosting.vercel.app`
- Custom domain: `https://demo.usemarius.com`
- Production status: `Ready`

Portfolio inventory in this release:

- 30 live demo route folders
- 29 distinct Las Vegas businesses
- 11 searchable/filterable categories
- `/cactus/` retained and labeled as the alternate Cactus Cooler build
- Bark Place Grooming, Nex Level Barbershop, and Nuevo San Salvador restored to the portfolio

Verification:

- `python3 _qa/check_portfolio.py` reports complete coverage of all 30 route folders.
- All 30 demo routes and `/portfolio/` returned HTTP `200` from `demo.usemarius.com` after promotion.
- The live portfolio rendered 30 cards with the expected first routes for Bark Place, Nuevo San Salvador, and Nex Level.
- Portfolio search and category filtering were exercised locally; desktop and 390px mobile layouts had no horizontal overflow.
- Browser console error scan on the live portfolio returned no errors.

Upgrade backlog note:

- `_qa/check.py` is not yet a green whole-site gate. Its current failures identify older demo copy, duplicate template families, missing `data-cta` attributes, and one remaining Unsplash dependency that should be handled in the next upgrade pass.
