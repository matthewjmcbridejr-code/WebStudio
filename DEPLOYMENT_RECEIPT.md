# Deployment Receipt

Deployed to Vercel on 2026-07-07.

- Vercel project: `mariushosting/usemarius-demo`
- Production alias: `https://usemarius-demo.vercel.app`
- Custom domain added in Vercel: `demo.usemarius.com`
- DNS provider: Namecheap / registrar-servers.com
- DNS record added: `A demo 76.76.21.21`

Verification:

- `https://usemarius-demo.vercel.app/<slug>/` returned `200` for all 10 demos.
- `https://demo.usemarius.com/<slug>/` returned `200` for all 10 demos when resolved to `76.76.21.21`.
- Direct local resolver may briefly cache the earlier NXDOMAIN response; public resolvers and authoritative Namecheap DNS return `76.76.21.21`.
