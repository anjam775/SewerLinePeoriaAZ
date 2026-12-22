# STATUS — Peoria Sewer Pros (sewerlinerepairpeoriaaz.us)

**Last updated:** 2026-12-21 · **Current build:** Build 1 complete · **Repo:** github.com/anjam775/SewerLinePeoriaAZ

## Project at a glance

| Item | Value |
|---|---|
| Niche | Sewer line repair & replacement (plumbing nano niche) |
| City | Peoria, Arizona (Maricopa County) |
| Brand | Peoria Sewer Pros |
| Domain | sewerlinerepairpeoriaaz.us (not yet registered/connected) |
| Primary keyword | sewer line repair peoria az — 480/mo, KD 3 (Semrush, Dec 2026) |
| Call routing | LeadSmart network — referral framing, LeadSmart wording rules |
| Phone | **Placeholder (800) 555-0199** — swap in `scripts/build.py` → `SITE` before launch |
| Business type | Service-area business; no address, hours, email, years or 24/7 shown |
| Owner on legal pages | Anjam Javed |
| Hosting | Cloudflare Pages — no build command, **build output directory: `public`** |
| Form | Contact form → `/api/lead` (Pages Function) → Resend. Needs `RESEND_API_KEY`, `LEAD_TO_EMAIL` (optional `LEAD_FROM_EMAIL`) |
| Criteria | "Local Service Site SEO Criteria & AI Prompt" and "Blog Post Criteria & SEO Writing Prompt" (Claude docs) |

## Previous step
- Niche & city selection (Dec 21): plumbing coverage data (Helpful-tortoise) + Semrush keyword checks across 10 high-payout cities → Peoria AZ sewer lines picked. Peoria ZIP 85345 top payout $106.40; 85381/85382/85383 $82; 85380/85385 $54.25.

## Current step — Build 1 (done)
- Build system: `scripts/build.py` (fragments in `scripts/content/` → `public/`), `scripts/audit.py` self-audit
- Home page (1,741 words incl. FAQ) — H1 "Sewer Line Repair in Peoria, AZ"; 8 service cards; referral how-it-works; local challenges; process; warning signs; cost factors (no prices); areas served; hiring checklist; 7 FAQs
- Trust & legal: About, Contact (call + form), Disclaimer, Editorial policy, Privacy (A.R.S. §13-3005, §18-552, §44-1271), Terms (Arizona law, Maricopa County venue), Accessibility, 404
- Technical: JSON-LD (Organization, WebSite, Plumber/LocalBusiness with OfferCatalog, WebPage about/mentions, BreadcrumbList, FAQPage), sitemap.xml, robots.txt, `_headers` (security + CSP + pages.dev noindex), manifest, favicons, OG image
- Audit: 0 issues (links, H1/heading order, title ≤60, meta ≤155, JSON-LD, banned wording, single phone, disclosure on every page). Responsive check at 360 / 1280 px: no horizontal scroll, no console errors

## Next step — Build 2: research plan + first service pages
1. Plan tables for approval (per criteria §1): sitemap & slugs, keyword map, clusters, location list, blog map, competitor gap summary
2. Service pages in batches (proposed 8): sewer line replacement, trenchless sewer repair, sewer camera inspection, sewer root removal, hydro jetting, main drain cleaning, sewer backup repair, sewer cleanout installation — each benchmarked against the Semrush top 10, 15+ terms, sources section
3. Add Services hub + nav dropdown; link home service cards to the new pages

## Later
- Location pages (Old Town Peoria, Westbrook Village/Ventana Lakes, Fletcher Heights/Vistancia, north Peoria; nearby Glendale, Surprise, Sun City)
- Blog hub + supporting posts; glossary (50+ terms)
- Launch: register domain, connect Cloudflare Pages, real phone, Resend variables, GSC/Bing/GA4

## Parked until real data exists
Real phone number · business email · social profiles · reviewer/owner bio · real job photos & case studies · reviews · price ranges (until LeadSmart reviews the site)
