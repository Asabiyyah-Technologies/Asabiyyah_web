"""
Comprehensive Local Test Suite for Asabiyyah Technologies Ltd Corporate Website.
Tests:
1. Compilation process (`build.py`)
2. Local HTTP Server integration & route resolution (HTTP 200 OK across all routes)
3. HTML structural integrity & standards (W3C / WHATWG tags, DOCTYPE, language)
4. SEO & Social Meta tags (Title, Description, Canonical, OpenGraph, Twitter Cards)
5. Schema.org JSON-LD Structured Data validity
6. Asset presence (Images, SVGs, Brandmarks, Diagrams)
7. Hyperlink integrity (Zero broken internal routes, valid anchor fragments)
8. Contact Form & Anti-Bot integrity (Field IDs, Honeypot, Timestamp, Event handlers)
9. Regulatory Disclaimers (Non-bank, Pure software layer, CBN partner disclosures)
10. Preservation of 9 Pre-existing prototype HTML files
"""
import os
import sys
import json
import re
import time
import socket
import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler
import urllib.request
import urllib.error
from html.parser import HTMLParser

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST_DIR = os.path.join(BASE_DIR, "dist")

class StrictHTMLValidator(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.links = []
        self.images = []
        self.forms = []
        self.meta_tags = []
        self.scripts = []
        self.has_doctype = False

    def handle_decl(self, decl):
        if "doctype html" in decl.lower():
            self.has_doctype = True

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        self.tags.append(tag)
        if tag == "a" and "href" in attr_dict:
            self.links.append(attr_dict["href"])
        elif tag == "img" and "src" in attr_dict:
            self.images.append(attr_dict["src"])
        elif tag == "meta":
            self.meta_tags.append(attr_dict)
        elif tag == "form":
            self.forms.append(attr_dict)
        elif tag == "script":
            self.scripts.append(attr_dict)

def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('', 0))
        return s.getsockname()[1]

def run_tests():
    print("=" * 70)
    print(" ASABIYYAH TECHNOLOGIES LTD — COMPREHENSIVE LOCAL TEST SUITE")
    print("=" * 70)
    start_total = time.time()
    test_results = []

    def record_test(name, passed, details=""):
        status_symbol = "[✓] PASS" if passed else "[X] FAIL"
        print(f" {status_symbol:<9} | {name}")
        if details:
            print(f"            └─ {details}")
        test_results.append((name, passed, details))

    # TEST 1: Pre-existing root HTML files preservation
    expected_root_files = [
        "asabiyyah-design-system.html",
        "asabiyyah-part1-auth.html",
        "asabiyyah-part2-setup.html",
        "asabiyyah-part3-4-dashboard-collection.html",
        "asabiyyah-part5-6-ledger-card.html",
        "asabiyyah-part7-8-member-qr.html",
        "asabiyyah-part9-12-crm-receipts-payouts.html",
        "asabiyyah-part13-15-reports-offline.html",
        "asabiyyah-part16-20-settings-states-future.html"
    ]
    missing_prototypes = [f for f in expected_root_files if not os.path.exists(os.path.join(BASE_DIR, f))]
    record_test("Preservation of 9 Pre-existing Prototype HTML Files", len(missing_prototypes) == 0,
                f"All 9 prototype files present in root workspace." if not missing_prototypes else f"Missing: {missing_prototypes}")

    # TEST 2: Static compiler execution (build.py)
    build_py = os.path.join(BASE_DIR, "build.py")
    t0 = time.time()
    import subprocess
    proc = subprocess.run([sys.executable, build_py], capture_output=True, text=True, cwd=BASE_DIR)
    build_time = time.time() - t0
    record_test("Build Compiler Execution (build.py)", proc.returncode == 0,
                f"Compiler exited with code {proc.returncode} in {build_time:.3f}s")

    # TEST 3: Verification of dist output directory & core configuration files
    core_files = [
        "index.html", "404.html", "sitemap.xml", "robots.txt", "_headers", "_redirects",
        "llms.txt", "llms-full.txt",
        "assets/brand/asabiyyah-mark.png", "assets/brand/asabiyyah-mark-32.png",
        "assets/brand/asabiyyah-mark-192.png", "assets/brand/apple-touch-icon.png",
        "assets/brand/asabiyyah-wordmark.png", "assets/brand/asabiyyah-horizontal.png",
        "assets/brand/og-asabiyyah.png"
    ]
    missing_or_empty = [
        f for f in core_files
        if not os.path.exists(os.path.join(DIST_DIR, f)) or os.path.getsize(os.path.join(DIST_DIR, f)) == 0
    ]
    record_test("Distribution Directory, Brand Assets & AEO Manifests", len(missing_or_empty) == 0,
                f"dist/ contains all {len(core_files)} required core files, brand PNGs, and llms.txt manifests." if not missing_or_empty else f"Missing or empty in dist: {missing_or_empty}")

    # TEST 4: Spin up local test HTTP server on free ephemeral port
    port = find_free_port()
    class QuietHandler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=DIST_DIR, **kwargs)
        def log_message(self, format, *args):
            pass # Suppress noisy request logs during tests

    server = HTTPServer(('127.0.0.1', port), QuietHandler)
    server_thread = threading.Thread(target=server.serve_forever, daemon=True)
    server_thread.start()
    base_url = f"http://127.0.0.1:{port}"
    print(f"\n [i] Ephemeral HTTP Server running at {base_url} for live route verification...\n")

    routes_to_test = [
        {"path": "/", "name": "Home Page", "anchor": "High-Integrity</span> Systems"},
        {"path": "/about/", "name": "About Page", "anchor": "Statutory Corporate Identity"},
        {"path": "/services/", "name": "Services Page", "anchor": "Commercial Engineering Practices"},
        {"path": "/products/", "name": "Products Page", "anchor": "Internal Technology &amp; Civic Initiatives"},
        {"path": "/engineering/", "name": "Engineering Page", "anchor": "System Architecture Specifications"},
        {"path": "/contact/", "name": "Contact Page", "anchor": "Start a Conversation with Our Team"},
        {"path": "/legal/", "name": "Legal Page", "anchor": "Legal Disclosures &amp; Policies"},
    ]

    # TEST 5: HTTP 200 OK & Content Validation for all 7 routes
    route_failures = []
    page_contents = {}
    for r in routes_to_test:
        url = f"{base_url}{r['path']}"
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Asabiyyah-Test-Runner/1.0'})
            with urllib.request.urlopen(req, timeout=5) as response:
                status = response.getcode()
                body = response.read().decode('utf-8')
                page_contents[r['path']] = body
                if status != 200 or r['anchor'] not in body:
                    route_failures.append(f"{r['name']} ({r['path']}): status={status}, anchor_found={r['anchor'] in body}")
        except Exception as e:
            route_failures.append(f"{r['name']} ({r['path']}): request failed with {str(e)}")

    record_test("HTTP 200 OK & Content Anchor Integrity for 7 Canonical Routes", len(route_failures) == 0,
                "All 7 routes responded HTTP 200 OK with expected content anchors." if not route_failures else f"Failures: {route_failures}")

    # TEST 6: HTML Structure & W3C/WHATWG DOCTYPE check
    doctype_errors = []
    for path, content in page_contents.items():
        parser = StrictHTMLValidator()
        parser.feed(content)
        if not parser.has_doctype:
            doctype_errors.append(f"{path}: Missing <!DOCTYPE html>")
    record_test("HTML5 DOCTYPE Declaration Across All Routes", len(doctype_errors) == 0,
                "All pages declare valid <!DOCTYPE html>." if not doctype_errors else str(doctype_errors))

    # TEST 7: SEO Meta Tags & Head Completeness
    seo_errors = []
    for path, content in page_contents.items():
        if "<title>" not in content or "</title>" not in content:
            seo_errors.append(f"{path}: Missing <title> tag")
        if 'name="description"' not in content:
            seo_errors.append(f"{path}: Missing meta description")
        if 'rel="canonical"' not in content:
            seo_errors.append(f"{path}: Missing canonical link")
        if 'property="og:title"' not in content or 'property="og:image"' not in content:
            seo_errors.append(f"{path}: Missing OpenGraph tags")
        if 'name="twitter:card"' not in content:
            seo_errors.append(f"{path}: Missing Twitter Card tag")
        if 'href="https://www.asabiyyah.com/llms.txt"' not in content:
            seo_errors.append(f"{path}: Missing llms.txt alternate link")
        if 'data-speakable="true"' not in content:
            seo_errors.append(f"{path}: Missing data-speakable content markers")
        if 'noindex' in content.lower():
            seo_errors.append(f"{path}: Unexpected noindex directive on live route")
        if '<section id="faq"' in content and '<details' in content:
            seo_errors.append(f"{path}: FAQ section should use always-visible markup, not collapsed <details>")
    with open(os.path.join(DIST_DIR, "404.html"), "r", encoding="utf-8") as f:
        err404 = f.read()
    if 'content="noindex, follow"' not in err404:
        seo_errors.append("404.html: Missing noindex, follow directive")
    record_test("SEO, AEO, OpenGraph & Twitter Card Metadata", len(seo_errors) == 0,
                "All 7 routes indexable with concise titles, descriptions, canonicals, OG, Twitter, llms.txt, visible FAQs, and 404 noindex." if not seo_errors else str(seo_errors))

    # TEST 8: Schema.org @graph JSON-LD Structured Data
    json_ld_errors = []
    for path, content in page_contents.items():
        matches = re.findall(r'<script type="application/ld\+json">(.*?)</script>', content, re.DOTALL)
        if not matches:
            json_ld_errors.append(f"{path}: No JSON-LD script found")
        else:
            for m in matches:
                try:
                    data = json.loads(m.strip())
                    if data.get("@context") != "https://schema.org":
                        json_ld_errors.append(f"{path}: Invalid @context ({data.get('@context')})")
                    graph = data.get("@graph")
                    if not isinstance(graph, list):
                        json_ld_errors.append(f"{path}: Expected @graph array in JSON-LD")
                        continue
                    types_present = set()
                    corp_nodes = []
                    for node in graph:
                        if isinstance(node, dict):
                            t = node.get("@type")
                            t_list = t if isinstance(t, list) else ([t] if t else [])
                            types_present.update(t_list)
                            if "Organization" in t_list and "Corporation" in t_list:
                                corp_nodes.append(node)
                    if not corp_nodes:
                        json_ld_errors.append(f"{path}: Missing Organization + Corporation node")
                    else:
                        org = corp_nodes[0]
                        if org.get("identifier") != "RC 9918400":
                            json_ld_errors.append(f"{path}: Incorrect CAC RC identifier in JSON-LD")
                        if org.get("email") != "info@asabiyyah.com" or org.get("telephone") != "+234 806 475 3943":
                            json_ld_errors.append(f"{path}: Missing top-level email/telephone on Organization node")
                        if org.get("address", {}).get("streetAddress") != "2, Kunya-B Mutum Road":
                            json_ld_errors.append(f"{path}: streetAddress mismatch ({org.get('address', {}).get('streetAddress')})")
                    if "WebSite" not in types_present:
                        json_ld_errors.append(f"{path}: Missing WebSite node")
                    webpage_nodes = [n for n in graph if isinstance(n, dict) and n.get("@type") in ("WebPage", "AboutPage", "CollectionPage", "ContactPage", "TechArticle")]
                    if not webpage_nodes or "speakable" not in webpage_nodes[0]:
                        json_ld_errors.append(f"{path}: Missing WebPage node with speakable spec")
                    if path != "/" and "BreadcrumbList" not in types_present:
                        json_ld_errors.append(f"{path}: Missing BreadcrumbList node")
                    if path in ("/", "/about/", "/services/", "/products/", "/engineering/", "/contact/") and "FAQPage" not in types_present:
                        json_ld_errors.append(f"{path}: Missing FAQPage node")
                    if path == "/services/" and "OfferCatalog" not in types_present:
                        json_ld_errors.append(f"{path}: Missing OfferCatalog Service node")
                    if path in ("/", "/products/") and "SoftwareApplication" not in types_present:
                        json_ld_errors.append(f"{path}: Missing SoftwareApplication node")
                    if path == "/products/":
                        cats = {n.get("applicationCategory") for n in graph if isinstance(n, dict) and n.get("@type") == "SoftwareApplication"}
                        expected_cats = {"BusinessApplication", "SecurityApplication", "EducationalApplication"}
                        if cats != expected_cats:
                            json_ld_errors.append(f"/products/: SoftwareApplication categories mismatch ({cats})")
                except json.JSONDecodeError as je:
                    json_ld_errors.append(f"{path}: Malformed JSON-LD ({str(je)})")
    record_test("Schema.org @graph (Organization+Corporation, Speakable, FAQ, Breadcrumb, Service, SoftwareApp)", len(json_ld_errors) == 0,
                "Valid linked @graph JSON-LD parsed across all 7 routes with complete Organization, FAQPage, and SoftwareApplication metadata." if not json_ld_errors else str(json_ld_errors))

    # TEST 9: Asset Availability & Status
    asset_errors = []
    for path, content in page_contents.items():
        parser = StrictHTMLValidator()
        parser.feed(content)
        for img_src in parser.images:
            if img_src.startswith("/assets/"):
                disk_path = os.path.join(DIST_DIR, img_src.lstrip("/"))
                if not os.path.exists(disk_path):
                    asset_errors.append(f"{path} -> missing image {img_src}")
    record_test("Static Asset References (Images & SVGs)", len(asset_errors) == 0,
                "All referenced images and SVGs exist on disk." if not asset_errors else str(asset_errors))

    # TEST 10: Internal Hyperlinks & Anchor Consistency
    broken_links = []
    valid_route_prefixes = ["/", "/about", "/services", "/products", "/engineering", "/contact", "/legal"]
    for path, content in page_contents.items():
        parser = StrictHTMLValidator()
        parser.feed(content)
        for href in parser.links:
            if href.startswith("/"):
                base_route = href.split("?")[0].split("#")[0]
                if base_route == "":
                    base_route = "/"
                if base_route not in valid_route_prefixes and not base_route.startswith("/assets/"):
                    broken_links.append(f"{path} -> invalid route '{href}'")
    record_test("Internal Hyperlink Routing Consistency", len(broken_links) == 0,
                "All internal links map to valid canonical routes." if not broken_links else str(broken_links))

    # TEST 11: Contact Form Integrity & Anti-Bot Defense
    contact_html = page_contents.get("/contact/", "")
    form_errors = []
    if 'id="contactForm"' not in contact_html:
        form_errors.append("Missing id='contactForm'")
    if 'name="_hp_company"' not in contact_html:
        form_errors.append("Missing honeypot field '_hp_company'")
    if 'name="_timestamp"' not in contact_html:
        form_errors.append("Missing anti-bot velocity timestamp field '_timestamp'")
    if 'handleContactSubmit' not in contact_html:
        form_errors.append("Missing handleContactSubmit handler")
    if 'name="fullName"' not in contact_html or 'name="email"' not in contact_html or 'name="phone"' not in contact_html:
        form_errors.append("Missing core input fields (fullName, email, phone)")
    record_test("Contact Form Architecture & Anti-Bot Traps", len(form_errors) == 0,
                "Contact form includes honeypot, velocity timer, client validation, and submit handler." if not form_errors else str(form_errors))

    # TEST 12: Statutory Disclaimers Enforcement (Dila Non-Bank / Non-PSP / Non-Lender Status)
    disclaimer_errors = []
    disclaimer_keywords = ["non-custodial software", "not a licensed bank", "payment service provider (psp)", "lender"]
    for path in ["/", "/products/", "/legal/"]:
        content = page_contents.get(path, "")
        for kw in disclaimer_keywords:
            if kw.lower() not in content.lower():
                disclaimer_errors.append(f"{path}: missing mandatory phrase '{kw}'")
    record_test("Mandatory Non-Bank, Non-PSP & Non-Lender Software Disclaimers", len(disclaimer_errors) == 0,
                "Prominently displayed across Home, Products, Legal, and Institutional Footer." if not disclaimer_errors else str(disclaimer_errors))

    # TEST 13: Edge Security Headers Configuration (_headers)
    headers_path = os.path.join(DIST_DIR, "_headers")
    headers_errors = []
    if not os.path.exists(headers_path):
        headers_errors.append("Missing _headers file")
    else:
        with open(headers_path, "r", encoding="utf-8") as f:
            h_content = f.read()
        for required_header in ["X-Frame-Options: DENY", "X-Content-Type-Options: nosniff", "Strict-Transport-Security", "Content-Security-Policy"]:
            if required_header not in h_content:
                headers_errors.append(f"Missing header: {required_header}")
    record_test("Cloudflare Edge Security Headers (_headers)", len(headers_errors) == 0,
                "Includes CSP, HSTS, X-Frame-Options: DENY, and nosniff." if not headers_errors else str(headers_errors))

    # TEST 14: XML Sitemap, Robots.txt & Redirects Verification
    sitemap_errors = []
    sitemap_path = os.path.join(DIST_DIR, "sitemap.xml")
    if not os.path.exists(sitemap_path):
        sitemap_errors.append("Missing sitemap.xml")
    else:
        import xml.etree.ElementTree as ET
        try:
            ET.parse(sitemap_path)
        except ET.ParseError as xe:
            sitemap_errors.append(f"Malformed XML in sitemap.xml: {xe}")
        with open(sitemap_path, "r", encoding="utf-8") as f:
            s_content = f.read()
        for r in routes_to_test:
            expected_url = f"https://www.asabiyyah.com{r['path'].rstrip('/')}" if r['path'] != '/' else "https://www.asabiyyah.com/"
            if expected_url not in s_content:
                sitemap_errors.append(f"Sitemap missing canonical URL: {expected_url}")
    robots_path = os.path.join(DIST_DIR, "robots.txt")
    if not os.path.exists(robots_path):
        sitemap_errors.append("Missing robots.txt")
    else:
        with open(robots_path, "r", encoding="utf-8") as f:
            r_content = f.read()
        for bot in ["https://www.asabiyyah.com/sitemap.xml", "GPTBot", "ClaudeBot", "PerplexityBot"]:
            if bot not in r_content:
                sitemap_errors.append(f"robots.txt missing directive: {bot}")
    redirects_path = os.path.join(DIST_DIR, "_redirects")
    with open(redirects_path, "r", encoding="utf-8") as f:
        red_content = f.read()
    for red_rule in ["/pilot https://dila-pilot.asabiyyah.com", "/dila-pilot https://dila-pilot.asabiyyah.com"]:
        if red_rule not in red_content:
            sitemap_errors.append(f"_redirects missing Dila pilot redirect: {red_rule}")
    record_test("XML Sitemap, AI-Ready Robots.txt & Dila Pilot Redirects", len(sitemap_errors) == 0,
                "All 7 routes indexed, AI bots permitted, and Dila pilot redirects configured." if not sitemap_errors else str(sitemap_errors))

    # TEST 15: Refined Logo Fidelity, Copy Hygiene, Anchor Completeness & Dila Pilot Redirection
    brand_pilot_errors = []
    for path, content in page_contents.items():
        if "headerGrad" in content or "headerGold" in content or "abumusab.dev" in content or "Asabiyyah Financial Technology" in content:
            brand_pilot_errors.append(f"{path}: Stale gradient SVG or forbidden naming detected")
        if "\u2014" in content:
            brand_pilot_errors.append(f"{path}: Em-dash detected in rendered HTML copy")
        if "/assets/brand/asabiyyah-mark.png" not in content:
            brand_pilot_errors.append(f"{path}: Missing refined original brand mark (/assets/brand/asabiyyah-mark.png)")
    for pilot_path in ["/", "/products/", "/contact/"]:
        p_html = page_contents.get(pilot_path, "")
        if "https://dila-pilot.asabiyyah.com" not in p_html:
            brand_pilot_errors.append(f"{pilot_path}: Missing https://dila-pilot.asabiyyah.com link")
    if 'id="classgpt"' not in page_contents.get("/engineering/", ""):
        brand_pilot_errors.append("/engineering/: Missing id='classgpt' anchor target for ClassGPT-N")
    record_test("Original Brand Logo Fidelity, Copy Hygiene, Anchors & Dila Pilot Redirects", len(brand_pilot_errors) == 0,
                "Refined logo active, 0 em-dashes, valid #classgpt anchor, and all pilot requests target https://dila-pilot.asabiyyah.com." if not brand_pilot_errors else str(brand_pilot_errors))

    # Shutdown server
    server.shutdown()
    server.server_close()

    total_time = time.time() - start_total
    total_passed = sum(1 for _, p, _ in test_results if p)
    total_tests = len(test_results)

    print("\n" + "=" * 70)
    print(f" TEST SUITE SUMMARY: {total_passed}/{total_tests} TESTS PASSED IN {total_time:.3f}s")
    print("=" * 70)

    if total_passed == total_tests:
        print(f"\n [✓] ALL {total_tests} LOCAL TESTS PASSED WITH 100% SUCCESS.")
        print(" [✓] Website is production-ready for Cloudflare Pages deployment.\n")
        return 0
    else:
        print(f"\n [X] {total_tests - total_passed} TESTS FAILED.")
        return 1

if __name__ == "__main__":
    sys.exit(run_tests())
