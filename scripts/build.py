#!/usr/bin/env python3
"""Static site builder for Peoria Sewer Pros.

Reads page fragments from scripts/content/*.html (each starts with a JSON
meta block inside <!--META ... -->) and writes clean-folder HTML to the repo
root. Run from anywhere:  python3 scripts/build.py

Every brand, phone and domain value lives in SITE below, so swapping the
phone number is a one-line change followed by a rebuild.
"""
import json
import re
import pathlib
import datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / "scripts" / "content"
STATIC = ROOT / "static"
OUT = ROOT / "public"

SITE = {
    "brand": "Peoria Sewer Pros",
    "domain": "https://sewerlinerepairpeoriaaz.us",
    # TODO before launch: replace with the LeadSmart tracking number.
    "phone_display": "(800) 555-0199",
    "phone_tel": "+18005550199",
    "owner": "Anjam Javed",
    "city": "Peoria",
    "state": "AZ",
    "state_full": "Arizona",
    "county": "Maricopa County",
    "updated": "2026-12-21",
    "updated_human": "December 21, 2026",
}

# Navigation and footer. Service and location links are added to NAV once
# those pages exist (Build 2 onward), so no link ever points at a missing page.
NAV = [
    ("/", "Home"),
    ("/services/", "Services"),
    ("/locations/", "Locations"),
    ("/about/", "About"),
    ("/contact/", "Contact"),
]

# All planned services. A card links only when its page has been built.
SERVICES = [
    ("sewer-line-replacement", "Sewer line replacement", "Replacing a failing line from the house to the city connection, usually with PVC pipe."),
    ("trenchless-sewer-repair", "Trenchless sewer repair", "Pipe lining or pipe bursting through small access pits instead of a full trench."),
    ("sewer-camera-inspection", "Sewer camera inspection", "A video scope run through the line to find roots, sags, cracks and the exact depth."),
    ("sewer-root-removal", "Sewer root removal", "Cutting out roots that entered the line through joints and cracks, then checking the damage."),
    ("hydro-jetting", "Hydro jetting", "High-pressure water that scours grease, scale and root debris from the pipe walls."),
    ("main-drain-cleaning", "Main drain cleaning", "Clearing a main line clog with a sewer machine through the cleanout."),
    ("sewer-backup-repair", "Sewer backup repair", "Urgent help when wastewater comes up through tubs, showers or floor drains."),
    ("sewer-cleanout-installation", "Sewer cleanout installation", "Adding or fixing the capped access pipe that lets a provider reach the main line."),
]
# Location pages: (slug, label, short description). Linked when built.
LOCATIONS = [
    ("old-town-peoria", "Old Town &amp; South Peoria (85345)", "The city's oldest streets, with the oldest sewer lines and mature trees."),
    ("central-west-peoria", "Central &amp; West Peoria (85381, 85382)", "1980s to 2000s subdivisions around 83rd Avenue, Bell Road and Loop 101."),
    ("westbrook-village-ventana-lakes", "Westbrook Village &amp; Ventana Lakes (85382)", "55+ communities built from 1982 to 2002, with HOA rules to plan around."),
    ("fletcher-heights-vistancia", "Fletcher Heights, Vistancia &amp; North Peoria (85383)", "Newer master-planned homes, from 1998 onward, near Lake Pleasant."),
    ("glendale", "Glendale (nearby)", "Peoria's neighbor to the east, from historic central streets to Arrowhead."),
    ("sun-city", "Sun City &amp; Sun City West (nearby)", "Del Webb retirement communities built from 1960, served by EPCOR wastewater."),
    ("surprise", "Surprise (nearby)", "A fast-growing city west of Peoria, mostly built since 2000."),
]
BUILT = set()  # filled in main() with every built path
FOOTER_LINKS = [
    ("/about/", "About"),
    ("/contact/", "Contact"),
    ("/disclaimer/", "Disclaimer"),
    ("/editorial-policy/", "Editorial policy"),
    ("/privacy-policy/", "Privacy policy"),
    ("/terms/", "Terms of use"),
    ("/accessibility/", "Accessibility"),
]

PHONE_ICON = ('<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="currentColor">'
              '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>')

LOGO_SVG = ('<svg aria-hidden="true" width="34" height="34" viewBox="0 0 40 40">'
            '<rect width="40" height="40" rx="9" fill="#0f3d3e"/>'
            '<path d="M8 15h14a6 6 0 0 1 6 6v11" fill="none" stroke="#f2a25c" stroke-width="5" stroke-linecap="round"/>'
            '<circle cx="28" cy="32" r="3" fill="#ffffff"/></svg>')


def call_button(cls="btn btn-call", label=None):
    label = label or f"Call {SITE['phone_display']}"
    return f'<a class="{cls}" href="tel:{SITE["phone_tel"]}">{PHONE_ICON}<span>{label}</span></a>'


def expand(text):
    """Replace {{tokens}} in fragments."""
    tokens = {
        "BRAND": SITE["brand"],
        "PHONE": SITE["phone_display"],
        "TEL": SITE["phone_tel"],
        "DOMAIN": SITE["domain"],
        "OWNER": SITE["owner"],
        "UPDATED": SITE["updated_human"],
        "CALL_BUTTON": call_button(),
        "CALL_BUTTON_LIGHT": call_button("btn btn-light"),
    }
    for k, v in tokens.items():
        text = text.replace("{{" + k + "}}", v)
    text = text.replace("{{SERVICE_CARDS}}", service_cards([s[0] for s in SERVICES]))
    text = text.replace("{{AREA_PILLS}}", area_pills())
    text = text.replace("{{LOCATION_CARDS}}", location_cards([l[0] for l in LOCATIONS]))
    text = re.sub(r"\{\{NEARBY:([a-z0-9,-]+)\}\}", lambda m: location_cards(m.group(1).split(",")), text)
    text = re.sub(r"\{\{RELATED:([a-z0-9,-]+)\}\}", lambda m: service_cards(m.group(1).split(",")), text)
    return text


def unlink_unbuilt(html):
    """Turn links to planned-but-unbuilt pages into plain text."""
    def fix(m):
        href = m.group(1)
        if href.startswith(("/services/", "/locations/")) and href not in BUILT:
            return m.group(2)
        return m.group(0)
    return re.sub(r'<a href="(/[^"#]*)">(.*?)</a>', fix, html)


def area_pills():
    items = []
    for slug, label, _ in LOCATIONS:
        href = f"/locations/{slug}/"
        items.append(f'<li><a href="{href}">{label}</a></li>' if href in BUILT else f"<li>{label}</li>")
    return '<ul class="pill-list">' + "".join(items) + "</ul>"


def location_cards(slugs):
    out = []
    for slug in slugs:
        s = next(x for x in LOCATIONS if x[0] == slug)
        href = f"/locations/{slug}/"
        title = f'<a href="{href}">{s[1]}</a>' if href in BUILT else s[1]
        out.append(f'<div class="card"><h3>{title}</h3><p>{s[2]}</p></div>')
    return '<div class="cards">' + "".join(out) + "</div>"


def service_cards(slugs):
    out = []
    for slug in slugs:
        s = next(x for x in SERVICES if x[0] == slug)
        href = f"/services/{slug}/"
        title = f'<a href="{href}">{s[1]}</a>' if href in BUILT else s[1]
        out.append(f'<div class="card"><h3>{title}</h3><p>{s[2]}</p></div>')
    return '<div class="cards">' + "".join(out) + "</div>"


def disclosure():
    return (f'<p class="disclosure"><strong>Referral disclosure:</strong> {SITE["brand"]} is a referral service '
            'and does not perform plumbing, sewer or drain work. Calls may be connected to independent, '
            'participating local service providers and may be recorded for quality and training. Providers are '
            'responsible for their own licenses, insurance, pricing and work. '
            f'{SITE["brand"]} may be compensated when calls are connected. '
            '<a href="/disclaimer/">Read the full disclaimer</a>.</p>')


def header(path):
    links = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if href == path else ""}>{label}</a></li>'
        for href, label in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap head-row">
    <a class="logo" href="/" aria-label="{SITE['brand']} home">{LOGO_SVG}<span>Peoria <b>Sewer</b> Pros</span></a>
    <nav aria-label="Main"><ul class="nav">{links}</ul></nav>
    {call_button("btn btn-call head-call")}
  </div>
</header>'''


def breadcrumb_html(crumbs):
    if not crumbs:
        return ""
    items = ['<li><a href="/">Home</a></li>']
    for i, (href, label) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            items.append(f'<li aria-current="page">{label}</li>')
        else:
            items.append(f'<li><a href="{href}">{label}</a></li>')
    return f'<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'


def breadcrumb_schema(path, crumbs):
    if not crumbs:
        return None
    elems = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE["domain"] + "/"}]
    for i, (href, label) in enumerate(crumbs, start=2):
        elems.append({"@type": "ListItem", "position": i, "name": label, "item": SITE["domain"] + href})
    return {"@type": "BreadcrumbList", "@id": SITE["domain"] + path + "#breadcrumb", "itemListElement": elems}


def footer():
    links = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in FOOTER_LINKS)
    year = datetime.date.fromisoformat(SITE["updated"]).year
    return f'''<section class="call-band" aria-label="Call {SITE['brand']}">
  <div class="wrap band-row">
    <div><h2 class="band-title">Sewer line trouble in Peoria?</h2>
    <p>Call to be connected with an independent local sewer and drain provider.</p></div>
    {call_button("btn btn-light")}
  </div>
</section>
<footer class="site-footer">
  <div class="wrap foot-grid">
    <div>
      <a class="logo logo-foot" href="/">{LOGO_SVG}<span>Peoria <b>Sewer</b> Pros</span></a>
      <p>A referral service connecting Peoria, Arizona homeowners with independent local sewer line and drain providers.</p>
      <p><a class="foot-phone" href="tel:{SITE['phone_tel']}">{SITE['phone_display']}</a></p>
    </div>
    <nav aria-label="Footer"><h2 class="foot-h">Company</h2><ul class="foot-links">{links}</ul></nav>
    <div><h2 class="foot-h">Service area</h2>
      <p>Peoria, Arizona (ZIP codes 85345, 85381, 85382, 85383 and 85385), plus nearby Glendale, Sun City, Sun City West and Surprise. See <a href="/locations/">all locations</a>.</p>
    </div>
  </div>
  <div class="wrap">{disclosure()}
    <p class="copy">&copy; {year} {SITE['brand']}. All rights reserved.</p>
  </div>
</footer>
<div class="mobile-call">{call_button("btn btn-call", "Call now: " + SITE['phone_display'])}</div>'''


def org_nodes():
    d = SITE["domain"]
    return [
        {
            "@type": "Organization",
            "@id": d + "/#organization",
            "name": SITE["brand"],
            "url": d + "/",
            "logo": d + "/assets/img/logo.svg",
            "telephone": SITE["phone_tel"],
            "publishingPrinciples": d + "/editorial-policy/",
        },
        {
            "@type": "WebSite",
            "@id": d + "/#website",
            "url": d + "/",
            "name": SITE["brand"],
            "publisher": {"@id": d + "/#organization"},
            "inLanguage": "en-US",
        },
    ]


def render(meta, body):
    path = meta["path"]
    d = SITE["domain"]
    url = d + path
    crumbs = meta.get("crumbs", [])
    graph = []
    if meta.get("org", True):
        graph += org_nodes()
    webpage = {
        "@type": meta.get("pageType", "WebPage"),
        "@id": url + "#webpage",
        "url": url,
        "name": meta["title"],
        "description": meta["description"],
        "isPartOf": {"@id": d + "/#website"},
        "inLanguage": "en-US",
        "dateModified": SITE["updated"],
    }
    if crumbs:
        webpage["breadcrumb"] = {"@id": url + "#breadcrumb"}
    for k in ("about", "mentions", "citation"):
        if k in meta:
            webpage[k] = meta[k]
    graph.append(webpage)
    bc = breadcrumb_schema(path, crumbs)
    if bc:
        graph.append(bc)
    graph += meta.get("extraSchema", [])
    if meta.get("service"):
        sv = meta["service"]
        graph.append({
            "@type": "Service",
            "@id": url + "#service",
            "name": sv["name"],
            "serviceType": sv.get("serviceType", sv["name"]),
            "description": meta["description"],
            "url": url,
            "provider": {"@id": d + "/#business"},
            "areaServed": {"@type": "City", "name": "Peoria", "sameAs": "https://en.wikipedia.org/wiki/Peoria,_Arizona",
                           "containedInPlace": {"@type": "AdministrativeArea", "name": "Maricopa County"}},
            "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": SITE["phone_tel"], "contactType": "customer service"}},
        })
    if meta.get("place"):
        pl = meta["place"]
        graph.append({
            "@type": "Service",
            "@id": url + "#service",
            "name": f"Sewer line repair in {pl['name']}",
            "serviceType": "Sewer line repair",
            "description": meta["description"],
            "url": url,
            "provider": {"@id": d + "/#business"},
            "areaServed": {k: v for k, v in {"@type": pl.get("type", "Place"), "name": pl["name"], "sameAs": pl.get("sameAs"),
                           "containedInPlace": {"@type": "AdministrativeArea", "name": "Maricopa County"}}.items() if v},
            "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": SITE["phone_tel"], "contactType": "customer service"}},
        })
    if meta.get("sources"):
        webpage["citation"] = [{"@type": "CreativeWork", "name": n, "url": u} for n, u in meta["sources"]]
        src = "".join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in meta["sources"])
        body = body.replace("{{SOURCES}}", f'''<h2>Sources</h2><ul class="sources">{src}</ul>
<p class="note">Last reviewed {SITE["updated_human"]}. This page is general information, not professional plumbing or legal advice. See the <a href="/editorial-policy/">editorial policy</a>.</p>''')
    if meta.get("faq"):
        graph.append({
            "@type": "FAQPage",
            "@id": url + "#faq",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", expand(a))}}
                for q, a in meta["faq"]
            ],
        })
        faq_html = "".join(f"<details><summary>{q}</summary><p>{expand(a)}</p></details>" for q, a in meta["faq"])
        body = body.replace("{{FAQ}}", f'<div class="faq">{faq_html}</div>')
    schema = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False)

    robots = meta.get("robots", "index,follow")
    canonical = "" if robots.startswith("noindex") else f'<link rel="canonical" href="{url}">'
    og_image = d + "/assets/img/og-default.png"
    html = f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{meta["title"]}</title>
<meta name="description" content="{meta["description"]}">
<meta name="robots" content="{robots}">
{canonical}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE["brand"]}">
<meta property="og:title" content="{meta["title"]}">
<meta property="og:description" content="{meta["description"]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{meta["title"]}">
<meta name="twitter:description" content="{meta["description"]}">
<meta name="twitter:image" content="{og_image}">
<meta name="theme-color" content="#0f3d3e">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<style>{CRITICAL_CSS}</style>
<link rel="preload" href="/assets/css/site.css" as="style" onload="this.onload=null;this.rel='stylesheet'">
<noscript><link rel="stylesheet" href="/assets/css/site.css"></noscript>
<script type="application/ld+json">
{schema}
</script>
</head>
<body>
{header(path)}
{breadcrumb_html(crumbs)}
<main id="main">
{unlink_unbuilt(expand(body))}
</main>
{footer()}
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''
    return html


CRITICAL_CSS = (ROOT / "scripts" / "critical.css").read_text().strip() if (ROOT / "scripts" / "critical.css").exists() else ""


def parse(fragment_path):
    raw = fragment_path.read_text()
    m = re.match(r"\s*<!--META\s*(\{.*?\})\s*-->\s*(.*)", raw, re.S)
    if not m:
        raise SystemExit(f"Missing META block in {fragment_path}")
    meta = json.loads(m.group(1))
    return meta, m.group(2)


def main():
    import shutil
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(STATIC, OUT)
    built = []
    frags = [(f, *parse(f)) for f in sorted(CONTENT.glob("*.html"))]
    BUILT.update(m["path"] for _, m, _ in frags)
    for frag, meta, body in frags:
        meta["description"] = expand(meta["description"])
        meta["title"] = expand(meta["title"])
        # Allow {{TEL}} etc. inside schema blocks.
        if "extraSchema" in meta:
            meta["extraSchema"] = json.loads(expand(json.dumps(meta["extraSchema"])))
        out_path = meta.get("file") or (meta["path"].strip("/") + "/index.html" if meta["path"] != "/" else "index.html")
        dest = OUT / out_path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(render(meta, body))
        built.append((meta["path"], meta.get("robots", "index,follow"), meta.get("priority", "0.5")))
    # sitemap.xml
    urls = []
    for path, robots, prio in built:
        if robots.startswith("noindex"):
            continue
        urls.append(f"  <url><loc>{SITE['domain']}{path}</loc><lastmod>{SITE['updated']}</lastmod><priority>{prio}</priority></url>")
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls) + "\n</urlset>\n")
    print(f"Built {len(built)} pages; sitemap has {len(urls)} URLs.")


if __name__ == "__main__":
    main()
