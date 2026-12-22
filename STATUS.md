# STATUS — Peoria Sewer Pros (sewerlinerepairpeoriaaz.us)

**Last updated:** 2026-12-21 · **Current build:** Build 5 complete · **Repo:** github.com/anjam775/SewerLinePeoriaAZ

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

## Previous step — Build 4 (done)
- Locations hub + 7 location pages; area pills linked site-wide

## Current step — Build 5 (done)
- Followed the "Blog Post Criteria & SEO Writing Prompt" doc
- Semrush (1,870 units): `phrase_these` for 22 candidates, `phrase_questions` for 4 seeds, `phrase_organic` top 10 for 4 primaries; competitor pages fetched for word benchmarks; Peoria City Code Sec. 25-107 re-checked (adds: right-of-way work needs a contractor licensed for it + Engineering Department permit)
- Blog hub `/blog/` (Blog schema), "Guides" in nav, guides + glossary in footer
- 4 guides, each with short answer, byline (Published/Updated/min read), 1200×630 cover (WebP + JPG), question H2s from Semrush, tables/steps/checklists, Peoria/AZ section, mid and final CTA, Local note (3–4 location links), Related reading (3 guide links), "When should you call…" H2, 4–5 FAQs (FAQPage), sources, author box, 2 related cards, BlogPosting schema with citation:
  - Who is responsible for sewer line repair — 1,682 words, FK 8.2
  - Orangeburg pipe — 1,788 words, FK 8.4
  - Trenchless sewer repair pros and cons — 1,702 words, FK 8.5
  - Sewer scope inspection — 1,463 words, FK 8.4
- Glossary `/glossary/`: 55 terms, A–Z jump links, DefinedTermSet schema; posts auto-link up to 4 glossary terms (manual links counted)
- "Helpful guides" cards on the home page and the 3 supported service pages; in-text links to guides added on home, replacement, trenchless, camera inspection, backup and Sun City pages → each guide has 5–6 in-text inbound links
- Audit 0 issues; reworded 8 sentences that repeated across pages; mobile nav now a single scrollable row; checked at 360 / 768 / 1280 px, no console errors

## Next step — Launch prep (Build 6)
1. Owner inputs needed: domain registered (sewerlinerepairpeoriaaz.us), LeadSmart tracking number, Resend API key + LEAD_TO_EMAIL
2. Swap phone in `scripts/build.py`, rebuild, final audit
3. Connect Cloudflare Pages (output dir `public`), custom domain, Resend variables; check pages.dev noindex header
4. Submit to Google Search Console + Bing, add analytics
5. Then: 4 more guides (roots, backups, cleanouts, jetting vs snaking) with Semrush validation

## Later
- Launch: register domain, connect Cloudflare Pages, real phone, Resend variables, GSC/Bing/GA4

## Parked until real data exists
Real phone number · business email · social profiles · reviewer/owner bio · real job photos & case studies · reviews · price ranges (until LeadSmart reviews the site)
