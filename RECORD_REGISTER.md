# Record Register — Peoria Sewer Pros

Every step is logged here, newest last. Format: # · date · step · what was done · result / files · next.

| # | Date | Step | What was done | Result / files | Next |
|---|---|---|---|---|---|
| 1 | 2026-12-21 | Coverage check | Pulled plumbing coverage (Helpful-tortoise `coverage`) for top-paying ZIPs; 8,000 rows sorted by top payout | Orange County CA and West Valley AZ clusters pay most; Peoria 85345 $106.40 | Keyword demand check |
| 2 | 2026-12-21 | Nano-niche list | Pulled approved plumbing nano niches (`nano_niches`, service = plumbing) | 40 sub-niches; sewer, water heater, leak, repipe tested | Semrush checks |
| 3 | 2026-12-21 | Semrush demand | `phrase_these` for 6 niches × 10 cities, then long-tail checks (820 API units) | "sewer line repair peoria az" 480/mo KD 3; cluster ≈ 830/mo, all KD ≤ 15 | SERP check |
| 4 | 2026-12-21 | SERP check | `phrase_organic` top 10 for the primary keyword | Weak SERP: Yelp Q&A, directories, Facebook post, thin pages (300–1,000 words) | Owner approval |
| 5 | 2026-12-21 | Owner decisions | Brand Peoria Sewer Pros; domain sewerlinerepairpeoriaaz.us; LeadSmart referral routing; first build = website + legal pages; repo anjam775/SewerLinePeoriaAZ | Intake confirmed; phone pending | Research |
| 6 | 2026-12-21 | Local & legal research | Peoria City Code §25-107 + Water FAQ (owner owns lateral to main); AZ ROC R-37/C-37/CR-37; A.R.S. §13-3005 one-party consent; §18-552 45-day breach notice; no AZ comprehensive privacy law; housing age data | Facts used on home + legal pages | Build 1 |
| 7 | 2026-12-21 | Build 1 — setup | Static build system (`scripts/build.py`, `scripts/audit.py`), CSS/JS, output to `public/` for Cloudflare Pages | Build + audit run clean | Pages |
| 8 | 2026-12-21 | Build 1 — pages | Home, About, Contact (form), Disclaimer, Editorial policy, Privacy, Terms, Accessibility, 404 | 9 pages, sitemap 8 URLs | Tech files |
| 9 | 2026-12-21 | Build 1 — technical | JSON-LD, sitemap, robots, `_headers`, manifest, favicons, OG image, `/api/lead` Resend function | All in `static/`, `functions/` | Audit |
| 10 | 2026-12-21 | Build 1 — audit | Automated audit + browser check at 360 and 1280 px | 0 issues; fixed 8 found in the first pass (banned words, meta length, mobile header padding) | Push |
| 11 | 2026-12-21 | Build 1 — push | Committed and pushed all files to GitHub | Build 1 live in repo | Build 2: plan tables + service pages |
| 12 | 2026-12-21 | Build 2 — keyword research | Semrush `phrase_fullsearch` "sewer peoria" + `phrase_these` for 36 service/location keywords (1,150 units) | Found sewer pipe repair/replacement peoria az (70 each), sewer line inspection peoria az (50), trenchless sewer line replacement peoria az (50) | SERPs |
| 13 | 2026-12-21 | Build 2 — SERPs & benchmarks | `phrase_organic` top 10 for 4 keywords (400 units); fetched competitor pages | Polar Bear ~550, Robins ~2,000, Action ~450, Mr. Rooter ~1,000 words | Plan |
| 14 | 2026-12-21 | Build 2 — plan | `PLAN.md`: sitemap + keyword map, clusters, locations, blog map, competitor gaps, word targets; summary sent to owner | Plan in repo | Pages |
| 15 | 2026-12-21 | Build 2 — build system | Added Services nav, SERVICES list, auto-linking cards, unbuilt-link unwrapping, Service schema, sources block | `scripts/build.py` | Pages |
| 16 | 2026-12-21 | Build 2 — pages | Services hub + sewer line replacement, trenchless sewer repair, sewer camera inspection, sewer root removal | 14 pages built, sitemap 13 URLs | Audit |
| 17 | 2026-12-21 | Build 2 — audit | Automated audit, duplicate-sentence scan, browser check 360/1280 | Fixed 4 long metas, 1 banned phrase, 1 duplicate sentence; trenchless page expanded to 2,129 words; final 0 issues | Push |
| 18 | 2026-12-21 | Build 2 — push | Committed and pushed all files | Build 2 in repo | Build 3: hydro jetting, main drain cleaning, sewer backup, cleanout |
| 19 | 2026-12-21 | Build 3 — SERPs & benchmarks | `phrase_organic` top 10 for hydro jetting peoria az, drain cleaning peoria az, sewer backup in house, sewer cleanout installation (400 units); fetched 4 competitor pages | Benchmarks ~1,500 / ~1,300 / ~350 / ~230 words | Pages |
| 20 | 2026-12-21 | Build 3 — pages | Hydro jetting, main drain cleaning, sewer backup repair, sewer cleanout installation | 18 pages built, sitemap 17 URLs | Audit |
| 21 | 2026-12-21 | Build 3 — audit | Audit + duplicate scan + inbound-link count | Fixed 4 long metas; hydro page expanded to 1,580 words; reworded 3 repeated sentences; added 2 links so the cleanout page has 3 in-text inbound links; 0 issues | Push |
| 22 | 2026-12-21 | Build 3 — plan update | PLAN.md: all service rows marked built; belly content noted under main drain cleaning | — | Push |
| 23 | 2026-12-21 | Build 3 — push | Committed and pushed all files | Build 3 in repo | Build 4: location pages |
| 24 | 2026-12-22 | Build 4 — local research | Web research for each area (community build years, history, wastewater provider, pipe materials); rejected a "Glendale sewer lateral program" result because it was Glendale, Missouri | Facts with sources for 7 pages | Demand |
| 25 | 2026-12-22 | Build 4 — demand | Semrush `phrase_these` for 30 area keywords (240 units) | drain cleaning glendale az 260, plumber sun city az 320, plumber surprise az 590, orangeburg sewer pipe 390 | Plan |
| 26 | 2026-12-22 | Build 4 — plan | Dropped separate North Peoria page (85385: $54.25 payout, no demand) and folded it into Fletcher Heights/Vistancia; PLAN.md locations table updated | 7 location pages | Build system |
| 27 | 2026-12-22 | Build 4 — build system | LOCATIONS list, Locations nav, linked area pills, NEARBY cards, location Service schema, footer service area | `scripts/build.py` | Pages |
| 28 | 2026-12-22 | Build 4 — pages | Locations hub + Old Town & South Peoria, Central & West Peoria, Westbrook Village & Ventana Lakes, Fletcher Heights/Vistancia/North Peoria, Glendale, Sun City & Sun City West, Surprise | 26 pages built, sitemap 25 URLs | Audit |
| 29 | 2026-12-22 | Build 4 — audit | Audit, 5-word shingle uniqueness test, browser check 360/1280 | Fixed 3 long metas; max overlap 12%; mobile nav gap tightened; 0 issues | Push |
| 30 | 2026-12-22 | Build 4 — push | Committed and pushed all files | Build 4 in repo | Build 5: blog + glossary |
| 31 | 2026-12-22 | Build 5 — criteria | Read "Blog Post Criteria & SEO Writing Prompt" doc (13 sections) | Rules applied to all posts | Keywords |
| 32 | 2026-12-22 | Build 5 — keyword validation | Semrush `phrase_these` (22 terms, 190 units), `phrase_questions` × 4 (1,280 units), `phrase_organic` × 4 (400 units) | 4 primaries validated; question H2s chosen | Benchmarks |
| 33 | 2026-12-22 | Build 5 — benchmarks & sources | Fetched sewerpros, City of Ann Arbor, Wikipedia (Orangeburg), Roto-Rooter, InterNACHI; re-checked Peoria Sec. 25-107 | Targets: ≥1,000 / ≥1,600 / ≥800 / ≥900 words | Build system |
| 34 | 2026-12-22 | Build 5 — build system | Post layout, byline, cover generator (JPG + WebP), BlogPosting schema, author box, related cards, Helpful guides, glossary page + auto-links, page labels | `scripts/build.py`, `scripts/glossary.json` | Pages |
| 35 | 2026-12-22 | Build 5 — pages | Blog hub, glossary (55 terms), 4 guides | 32 pages built, sitemap 31 URLs | Audit |
| 36 | 2026-12-22 | Build 5 — audit | Audit, FK grade, glossary-link cap, inbound links, duplicate scan, browser 360/768/1280 | Fixed 3 "licensed for" phrases, 1 banned phrase, FK 9.1 → 8.5, glossary links capped at 4, 8 repeated sentences reworded, nav made scrollable; 0 issues | Push |
| 37 | 2026-12-22 | Build 5 — push | Committed and pushed all files | Build 5 in repo | Launch prep |
