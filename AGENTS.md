# WebStudio repository rules

- This repository is the source of truth for the production document root at `https://demo.usemarius.com/`.
- Each business demo lives at `<slug>/index.html` with route-local assets or shared files under `assets/`.
- `portfolio/index.html` must link every demo route folder. The legacy `/cactus/` route is an alternate build and remains visible alongside `/cactus-cooler-pools/`.
- Before deployment, run `python3 _qa/check_portfolio.py` and confirm it reports complete coverage.
- Run `python3 _qa/check.py` when upgrading individual demos. Existing failures are upgrade backlog; do not claim the full gate is green until all reported pages are fixed.
- Deploy this repository root to the Vercel project serving `demo.usemarius.com`; do not deploy the older `/home/matt/workspaces/WEB/demo` snapshot.
- Preserve the speculative-demo disclaimers, owner contact information, and noindex behavior unless Matt explicitly changes the sales model.
