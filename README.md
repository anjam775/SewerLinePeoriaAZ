# Peoria Sewer Pros

Static referral site for sewer line repair in Peoria, AZ — sewerlinerepairpeoriaaz.us.

- Edit pages in `scripts/content/*.html` (JSON meta block + HTML body). Shared values (brand, phone, domain) live in `SITE` in `scripts/build.py`.
- Static files (CSS, JS, images, `_headers`, robots) live in `static/`.
- Build: `python3 scripts/build.py` → writes the site to `public/`.
- Audit: `python3 scripts/audit.py` → must report `ISSUES: 0` before pushing.
- Cloudflare Pages: no build command, output directory `public`. The `functions/` folder provides `/api/lead` (set `RESEND_API_KEY` and `LEAD_TO_EMAIL`).
- Progress: see `STATUS.md` and `RECORD_REGISTER.md`.
