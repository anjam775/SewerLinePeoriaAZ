# STATUS — Peoria Sewer Pros (sewerlinerepairpeoriaaz.us)

**Last updated:** 2026-12-21 · **Current build:** Build 4 complete · **Repo:** github.com/anjam775/SewerLinePeoriaAZ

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

## Previous step — Build 3 (done)
- Hydro jetting, main drain cleaning, sewer backup repair, sewer cleanout installation; all 8 service pages live

## Current step — Build 4 (done)
- Research: local facts per area (Westbrook Village 1982–1993, Ventana Lakes 1986–2002, Fletcher Heights ~1998–2006, Vistancia opened 2004, Glendale incorporated 1910 / Catlin Court 1914, Sun City opened 1960 / Sun City West 1978–1997, EPCOR Sonoran Wastewater District, Orangeburg + cast iron in Sun City phase one, Surprise 30,848 → 143,148 people 2000–2020); Semrush demand for 30 area keywords (240 units)
- Locations hub `/locations/` + "Locations" in nav; footer service area now lists nearby cities
- 7 location pages (889–1,041 words each), each with quick answer, area history, local problems table linking to services, who is responsible (Peoria code / Glendale / EPCOR / Surprise), tips, 4 FAQs, sources, related services, nearby areas; Service schema with areaServed
- Area pills on home and every service page now link to the location pages
- Uniqueness: 5-word shingle overlap between any two location pages ≤ 12% (≥ 88% unique)
- Audit 0 issues; responsive 360/1280 px, no console errors; tighter mobile nav spacing
- North Peoria (85385) folded into the Fletcher Heights/Vistancia page

## Next step — Build 5: blog hub + first posts, glossary
1. Blog hub `/blog/` (Blog schema) + "Guides" in nav
2. First 4 posts (Blog Post Criteria doc): Who is responsible for the sewer line in Peoria? · Orangeburg pipe in West Valley homes (390/mo) · Trenchless vs. traditional sewer repair · Should you scope the sewer before buying a Peoria home?
3. Glossary `/glossary/` with 50+ sewer terms (DefinedTermSet)
4. Link posts ↔ service and location pages

## Later
- Blog hub + supporting posts; glossary (50+ terms)
- Launch: register domain, connect Cloudflare Pages, real phone, Resend variables, GSC/Bing/GA4

## Parked until real data exists
Real phone number · business email · social profiles · reviewer/owner bio · real job photos & case studies · reviews · price ranges (until LeadSmart reviews the site)
