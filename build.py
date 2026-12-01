#!/usr/bin/env python3
"""
Asabiyyah Technologies Ltd — Static Site Compiler
Builds the production static site into `dist/` from Python page templates and JSON datasets.
Outputs clean directory routes, XML image sitemap, and AEO AI-discovery files (llms.txt / llms-full.txt).
"""
import os
import sys
import json
import shutil
import time
from datetime import datetime
from xml.sax.saxutils import escape as xml_escape

# Enforce UTF-8 encoding for Windows terminals
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIST_DIR = os.path.join(BASE_DIR, "dist")
PUBLIC_DIR = os.path.join(BASE_DIR, "public")
DATA_DIR = os.path.join(BASE_DIR, "src", "data")

# Import Page Generators
sys.path.insert(0, BASE_DIR)
from src.pages.home import render_home_page
from src.pages.about import render_about_page
from src.pages.services import render_services_page
from src.pages.products import render_products_page
from src.pages.engineering import render_engineering_page
from src.pages.contact import render_contact_page
from src.pages.legal import render_legal_page
from src.pages.not_found import render_404_page


def load_json(filename):
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def generate_sitemap(routes, output_path):
    base_url = "https://www.asabiyyah.com"
    today = datetime.now().strftime("%Y-%m-%d")

    xml_entries = []
    for r in routes:
        loc = f"{base_url}{r['path']}" if r["path"] != "/" else f"{base_url}/"
        images_xml = ""
        for img in r.get("images", []):
            images_xml += f"""
    <image:image>
      <image:loc>{base_url}{img['loc']}</image:loc>
      <image:title>{xml_escape(img['title'])}</image:title>
      <image:caption>{xml_escape(img['caption'])}</image:caption>
    </image:image>"""

        xml_entries.append(f"""  <url>
    <loc>{loc}</loc>
    <lastmod>{today}</lastmod>
    <changefreq>{r.get('changefreq', 'monthly')}</changefreq>
    <priority>{r.get('priority', '0.8')}</priority>{images_xml}
  </url>""")

    joined_entries = "\n".join(xml_entries)
    xml_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
{joined_entries}
</urlset>"""

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(xml_content)


def generate_llms_files(company_data, services_data, products_data, team_data, faqs_data):
    """Generate concise /llms.txt and comprehensive /llms-full.txt for AI Answer Engines (AEO)."""
    base_url = "https://www.asabiyyah.com"
    addr = company_data["registered_address"]
    contact = company_data["contact"]

    services_lines = "\n".join([
        f"- [{s['title']}]({base_url}/services#{s['slug']}): {s['description']}"
        for s in services_data
    ])

    products_lines = []
    for p in products_data:
        target_url = p["cta_link"] if p["cta_link"].startswith("http") else f"{base_url}/products#{p['slug']}"
        products_lines.append(
            f"- [{p['full_title']}]({base_url}/products#{p['slug']}) ({p['status']}): {p['description']} Action URL: {target_url}"
        )

    llms_concise = f"""# {company_data['public_name']}

> {company_data['mission']} Corporate Motto: "{company_data['tagline']}"

## Statutory Corporate Facts
- **Legal Entity Name:** {company_data['legal_name']}
- **Registration Authority:** Corporate Affairs Commission (CAC), Federal Republic of Nigeria ({company_data['act']})
- **Registration Number:** RC {company_data['rc_number']}
- **Tax Identification Number (TIN):** {company_data['tin']}
- **Incorporation Date:** {company_data['incorporation_date']}
- **Authorized Share Capital:** {company_data['share_capital']} ({company_data['share_capital_words']})
- **Registered Office:** {addr['street']}, {addr['town']}, {addr['state']}, {addr['country']} ({addr['post_code']})
- **Official Contact:** {contact['email']} | {contact['phone']} | {base_url}/

## Key Pages
- [Home]({base_url}/): Corporate overview, philosophy, six core capabilities, commercial practices, and product spotlights.
- [About Us]({base_url}/about): Ibn Khaldun *'Asabiyyah* philosophy, CAMA 2020 corporate registry table, co-founder leadership, and regional hubs.
- [Commercial Services]({base_url}/services): Custom software engineering, AI and intelligent systems, business process automation, data engineering and analytics, digital infrastructure, and offline-first multilingual technology.
- [Products & Initiatives]({base_url}/products): Dila (offline-first, English and Hausa Adashe ledger), AMANA SHIELD, ClassGPT-N, and ResolveIQ.
- [System Architecture]({base_url}/engineering): Offline-first SQLite synchronization, grounded AI uncertainty abstention, double-entry SQL schemas, and ClassGPT-N local inference.
- [Contact]({base_url}/contact): Corporate project inquiry desk, FAQ, and Babura head office details.
- [Legal Disclosures]({base_url}/legal): Statutory CAC disclosures, non-custodial software disclaimers, and NDPR/NDPA privacy policy.

## Commercial Engineering Practices
{services_lines}

## Products & Initiatives
{chr(10).join(products_lines)}
- **Dila Regulatory Boundary:** Dila operates strictly as an offline-first, English and Hausa non-custodial software infrastructure tool. It is NOT a licensed bank, payment service provider (PSP), lender, or deposit-taking institution; all transactions route through CBN-licensed commercial banks and regulated payment providers.
- **Dila Pilot Onboarding Portal:** https://dila-pilot.asabiyyah.com

## Founding Leadership
""" + "\n".join([
        f"- **{t['name']}**: {t['role']} ({t['equity_share']} Equity). {t['summary']}"
        for t in team_data
    ]) + f"""

## Optional Extended Documentation
- [Complete AI-Readable Reference Corpus]({base_url}/llms-full.txt)
"""

    # Build full verbose reference corpus
    faq_sections = []
    for section_key, items in faqs_data.items():
        faq_sections.append(f"### FAQ Section: {section_key.title()}")
        for item in items:
            faq_sections.append(f"**Q: {item['question']}**\nA: {item['answer']}")
            if item.get("action_url"):
                faq_sections.append(f"Direct Portal: {item['action_url']}")
            faq_sections.append("")

    full_sections = [llms_concise, "\n---\n\n## Detailed Commercial Practices"]
    for s in services_data:
        full_sections.append(f"### {s['title']} ({base_url}/services#{s['slug']})")
        full_sections.append(f"{s['tagline']}\n\n{s['description']}")
        full_sections.append("**Problems Solved:** " + "; ".join(s.get("problems_solved", [])))
        full_sections.append("**Deliverables:** " + "; ".join(s.get("deliverables", [])))
        full_sections.append("**Ideal Clients:** " + "; ".join(s.get("ideal_clients", [])))
        full_sections.append("**Technologies:** " + ", ".join(s.get("technologies", [])) + "\n")

    full_sections.append("---\n\n## Detailed Product & R&D Portfolio")
    for p in products_data:
        full_sections.append(f"### {p['full_title']} [{p['status']}]")
        full_sections.append(f"{p['tagline']}\n\n{p['description']}")
        full_sections.append(f"**Target Audience:** {p['target_audience']}")
        if p.get("regulatory_disclaimer"):
            full_sections.append(f"**Regulatory Notice:** {p['regulatory_disclaimer']}")
        feats = "; ".join([f"{f['title']} ({f['description']})" for f in p.get("key_features", [])])
        full_sections.append(f"**Key Capabilities:** {feats}")
        full_sections.append(f"**Action Link:** {p['cta_link']}\n")

    full_sections.append("---\n\n## Verified Frequently Asked Questions\n" + "\n".join(faq_sections))

    with open(os.path.join(DIST_DIR, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(llms_concise.strip() + "\n")

    with open(os.path.join(DIST_DIR, "llms-full.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(full_sections).strip() + "\n")


def build():
    start_time = time.time()
    print("==================================================================")
    print(" ASABIYYAH TECHNOLOGIES LTD — STATIC SITE COMPILER")
    print(" Building production artifacts for Cloudflare Pages...")
    print("==================================================================")

    # 1. Clean and Recreate dist directory
    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)
    os.makedirs(DIST_DIR, exist_ok=True)
    print(" [✓] Initialized fresh dist/ output directory.")

    # 2. Load Single-Source-of-Truth Datasets
    company_data = load_json("company.json")
    services_data = load_json("services.json")
    products_data = load_json("products.json")
    team_data = load_json("team.json")
    faqs_data = load_json("faqs.json")
    print(f" [✓] Loaded corporate datasets ({len(services_data)} practices, {len(products_data)} products, {len(team_data)} leaders, {len(faqs_data)} FAQ sets).")

    # 3. Define Routes and Output Destinations
    routes = [
        {
            "name": "Home",
            "path": "/",
            "out_file": os.path.join(DIST_DIR, "index.html"),
            "renderer": lambda: render_home_page(company_data, services_data, products_data, team_data, faqs_data),
            "priority": "1.0",
            "changefreq": "weekly",
            "images": [
                {
                    "loc": "/assets/brand/asabiyyah-horizontal.png",
                    "title": "Asabiyyah Technologies Ltd Official Logo",
                    "caption": "Asabiyyah Technologies Ltd: Building Technology That Matters"
                },
                {
                    "loc": "/assets/brand/og-asabiyyah.png",
                    "title": "Asabiyyah Technologies Ltd Corporate Social Card",
                    "caption": "Custom Enterprise Software, Applied AI, Process Automation & Offline Infrastructure"
                }
            ]
        },
        {
            "name": "About",
            "path": "/about",
            "out_file": os.path.join(DIST_DIR, "about", "index.html"),
            "renderer": lambda: render_about_page(company_data, team_data, faqs_data),
            "priority": "0.9",
            "changefreq": "monthly"
        },
        {
            "name": "Services",
            "path": "/services",
            "out_file": os.path.join(DIST_DIR, "services", "index.html"),
            "renderer": lambda: render_services_page(company_data, services_data, faqs_data),
            "priority": "0.9",
            "changefreq": "monthly"
        },
        {
            "name": "Products",
            "path": "/products",
            "out_file": os.path.join(DIST_DIR, "products", "index.html"),
            "renderer": lambda: render_products_page(company_data, products_data, faqs_data),
            "priority": "0.9",
            "changefreq": "monthly",
            "images": [
                {
                    "loc": "/assets/products/dila/dila_product_lockup_asabiyyah.svg",
                    "title": "Dila: Community Savings & Adashe Ledger by Asabiyyah",
                    "caption": "Offline-first, English and Hausa non-custodial double-entry ledger software"
                }
            ]
        },
        {
            "name": "Engineering",
            "path": "/engineering",
            "out_file": os.path.join(DIST_DIR, "engineering", "index.html"),
            "renderer": lambda: render_engineering_page(company_data, faqs_data),
            "priority": "0.8",
            "changefreq": "monthly"
        },
        {
            "name": "Contact",
            "path": "/contact",
            "out_file": os.path.join(DIST_DIR, "contact", "index.html"),
            "renderer": lambda: render_contact_page(company_data, faqs_data),
            "priority": "0.8",
            "changefreq": "monthly"
        },
        {
            "name": "Legal",
            "path": "/legal",
            "out_file": os.path.join(DIST_DIR, "legal", "index.html"),
            "renderer": lambda: render_legal_page(company_data),
            "priority": "0.5",
            "changefreq": "yearly"
        },
    ]

    # 4. Compile Pages
    for route in routes:
        os.makedirs(os.path.dirname(route["out_file"]), exist_ok=True)
        html_content = route["renderer"]()
        with open(route["out_file"], "w", encoding="utf-8") as f:
            f.write(html_content)
        size_kb = os.path.getsize(route["out_file"]) / 1024
        print(f" [✓] Compiled route: {route['path']:<15} -> {os.path.relpath(route['out_file'], BASE_DIR)} ({size_kb:.1f} KB)")

    # 4b. Compile Branded 404 Page (noindex, excluded from sitemap)
    not_found_path = os.path.join(DIST_DIR, "404.html")
    with open(not_found_path, "w", encoding="utf-8") as f:
        f.write(render_404_page(company_data))
    print(f" [✓] Compiled 404 fallback -> dist/404.html ({os.path.getsize(not_found_path) / 1024:.1f} KB)")

    # 5. Copy Static Public Assets
    assets_src = os.path.join(PUBLIC_DIR, "assets")
    assets_dest = os.path.join(DIST_DIR, "assets")
    if os.path.exists(assets_src):
        shutil.copytree(assets_src, assets_dest)
        print(" [✓] Copied public/assets/ -> dist/assets/")

    # 6. Copy Root Cloudflare Configuration Files
    for filename in ["_headers", "_redirects", "robots.txt"]:
        src_path = os.path.join(PUBLIC_DIR, filename)
        if os.path.exists(src_path):
            shutil.copy2(src_path, os.path.join(DIST_DIR, filename))
            print(f" [✓] Copied {filename} -> dist/{filename}")

    # 7. Generate XML Sitemap & AEO llms.txt Corpus
    sitemap_path = os.path.join(DIST_DIR, "sitemap.xml")
    generate_sitemap(routes, sitemap_path)
    print(f" [✓] Generated sitemap.xml with {len(routes)} canonical URLs.")

    generate_llms_files(company_data, services_data, products_data, team_data, faqs_data)
    print(" [✓] Generated dist/llms.txt and dist/llms-full.txt for AI answer engines (AEO).")

    elapsed = time.time() - start_time
    print("==================================================================")
    print(f" PRODUCTION BUILD COMPLETED SUCCESSFULLY IN {elapsed:.3f}s")
    print(f" Output Location: {DIST_DIR}")
    print(" Ready for Cloudflare Pages Free deployment or local preview.")
    print("==================================================================")


if __name__ == "__main__":
    build()
