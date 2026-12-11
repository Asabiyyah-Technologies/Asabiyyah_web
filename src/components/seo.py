"""
SEO, AEO & Head Metadata Component
Generates search- and answer-engine optimized meta tags, Open Graph, Twitter cards,
refined brand favicons, AI-discovery links (llms.txt), and linked Schema.org @graph JSON-LD.
"""
import html as html_lib
import json


def build_organization_node(base_url="https://www.asabiyyah.com"):
    return {
        "@type": ["Organization", "Corporation"],
        "@id": f"{base_url}/#organization",
        "name": "Asabiyyah Technologies Ltd",
        "legalName": "ASABIYYAH TECHNOLOGIES LTD",
        "alternateName": "Asabiyyah",
        "slogan": "Building Technology That Matters.",
        "url": f"{base_url}/",
        "email": "info@asabiyyah.com",
        "telephone": "+234 806 475 3943",
        "logo": {
            "@type": "ImageObject",
            "@id": f"{base_url}/#logo",
            "url": f"{base_url}/assets/brand/asabiyyah-horizontal.png",
            "contentUrl": f"{base_url}/assets/brand/asabiyyah-horizontal.png",
            "width": 940,
            "height": 240,
            "caption": "Asabiyyah Technologies Ltd Official Corporate Logo"
        },
        "image": f"{base_url}/assets/brand/og-asabiyyah.png",
        "description": (
            "African technology and software engineering company incorporated in Nigeria under CAMA 2020 "
            "(RC 9918400), building custom software engineering, applied AI and intelligent systems, "
            "business process automation, data engineering and analytics, digital infrastructure, "
            "and offline-first multilingual technology."
        ),
        "foundingDate": "2026-10-07",
        "identifier": "RC 9918400",
        "taxID": "2621713612761",
        "sameAs": [
            "https://github.com/Asabiyyah-Technologies"
        ],
        "knowsAbout": [
            "Custom Software Engineering",
            "AI and Intelligent Systems",
            "Business Process Automation",
            "Data Engineering and Analytics",
            "Digital Infrastructure",
            "Offline-First and Multilingual Technology",
            "Double-Entry Cooperative Ledger Software",
            "Nigerian Civic Scam and Phishing Detection"
        ],
        "areaServed": [
            {"@type": "Country", "name": "Nigeria"},
            {"@type": "Place", "name": "Africa"}
        ],
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "2, Kunya-B Mutum Road",
            "addressLocality": "Babura Town",
            "addressRegion": "Jigawa State",
            "postalCode": "732104",
            "addressCountry": "NG"
        },
        "founder": [
            {
                "@type": "Person",
                "name": "Muhammad Auwal Aliyu",
                "jobTitle": "Co-Founder & Chief Executive Officer (CEO)",
                "sameAs": [
                    "https://github.com/MaAbumusAb",
                    "https://www.linkedin.com/in/muhammad-auwal-aliyu"
                ]
            },
            {
                "@type": "Person",
                "name": "Sulaiman Sabo",
                "jobTitle": "Co-Founder & Chief Technology Officer (CTO)"
            },
            {
                "@type": "Person",
                "name": "Mahmud Rabiu Zakariyya",
                "jobTitle": "Co-Founder & Chief Operating Officer (COO)"
            }
        ],
        "contactPoint": {
            "@type": "ContactPoint",
            "telephone": "+234 806 475 3943",
            "contactType": "corporate correspondence",
            "email": "info@asabiyyah.com",
            "areaServed": ["NG", "Africa"],
            "availableLanguage": ["English", "Hausa"]
        }
    }


def render_head(
    title="Building Technology That Matters",
    description="",
    canonical_path="/",
    page_type="WebPage",
    json_ld=None,
    extra_graph_nodes=None,
    keywords="",
    noindex=False,
    extra_meta_tags=None
):
    base_url = "https://www.asabiyyah.com"
    normalized_path = "/" if canonical_path in ("", "/") else canonical_path.rstrip("/")
    full_url = f"{base_url}/" if normalized_path == "/" else f"{base_url}{normalized_path}"
    full_title = (
        title
        if ("Asabiyyah Technologies Ltd" in title or "Asabiyyah" in title)
        else f"{title} | Asabiyyah Technologies Ltd"
    )
    og_image = f"{base_url}/assets/brand/og-asabiyyah.png"

    esc_title = html_lib.escape(full_title, quote=True)
    esc_desc = html_lib.escape(description, quote=True)
    esc_keywords = html_lib.escape(
        keywords
        or "Asabiyyah Technologies Ltd, African software engineering, custom software Nigeria, AI intelligent systems, business process automation, data engineering analytics, offline-first multilingual technology, Dila Adashe ledger, AMANA SHIELD, ClassGPT-N",
        quote=True,
    )
    extra_meta_tags_html = "".join(
        f'  <meta name="{html_lib.escape(name, quote=True)}" content="{html_lib.escape(content, quote=True)}">\n'
        for name, content in (extra_meta_tags or [])
    )
    robots_content = (
        "noindex, follow"
        if noindex
        else "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"
    )

    if json_ld is not None:
        active_json_ld = json_ld
    else:
        graph_nodes = [
            build_organization_node(base_url),
            {
                "@type": "WebSite",
                "@id": f"{base_url}/#website",
                "url": f"{base_url}/",
                "name": "Asabiyyah Technologies Ltd",
                "alternateName": "Asabiyyah",
                "inLanguage": "en",
                "publisher": {"@id": f"{base_url}/#organization"}
            },
            {
                "@type": page_type,
                "@id": f"{full_url}#webpage",
                "url": full_url,
                "name": full_title,
                "description": description,
                "inLanguage": "en",
                "isPartOf": {"@id": f"{base_url}/#website"},
                "about": {"@id": f"{base_url}/#organization"},
                "primaryImageOfPage": {
                    "@type": "ImageObject",
                    "url": og_image,
                    "width": 1200,
                    "height": 630
                },
                "speakable": {
                    "@type": "SpeakableSpecification",
                    "cssSelector": ["h1", "[data-speakable='true']"]
                }
            }
        ]
        if extra_graph_nodes:
            for node in extra_graph_nodes:
                if node:
                    graph_nodes.append(node)

        active_json_ld = {
            "@context": "https://schema.org",
            "@graph": graph_nodes
        }

    json_ld_string = json.dumps(active_json_ld, indent=2, ensure_ascii=False)

    return f"""<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc_title}</title>
  <meta name="description" content="{esc_desc}">
{extra_meta_tags_html}  <meta name="keywords" content="{esc_keywords}">
  <meta name="author" content="Asabiyyah Technologies Ltd">
  <meta name="robots" content="{robots_content}">
  <meta name="theme-color" content="#0D1B3E">
  <meta name="geo.region" content="NG-JI">
  <meta name="geo.placename" content="Babura, Jigawa State, Nigeria">
  <link rel="canonical" href="{full_url}">
  <link rel="alternate" type="text/plain" href="{base_url}/llms.txt" title="LLMs.txt: AI-Readable Corporate Summary">

  <!-- Open Graph / Facebook / LinkedIn / WhatsApp -->
  <meta property="og:type" content="website">
  <meta property="og:locale" content="en_NG">
  <meta property="og:url" content="{full_url}">
  <meta property="og:title" content="{esc_title}">
  <meta property="og:description" content="{esc_desc}">
  <meta property="og:image" content="{og_image}">
  <meta property="og:image:url" content="{og_image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:type" content="image/png">
  <meta property="og:image:alt" content="Asabiyyah Technologies Ltd: Building Technology That Matters">
  <meta property="og:site_name" content="Asabiyyah Technologies Ltd">

  <!-- Twitter -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:url" content="{full_url}">
  <meta name="twitter:title" content="{esc_title}">
  <meta name="twitter:description" content="{esc_desc}">
  <meta name="twitter:image" content="{og_image}">
  <meta name="twitter:image:alt" content="Asabiyyah Technologies Ltd: Building Technology That Matters">

  <!-- Refined Brand Favicons -->
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/brand/asabiyyah-mark-32.png">
  <link rel="icon" type="image/png" sizes="192x192" href="/assets/brand/asabiyyah-mark-192.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/assets/brand/apple-touch-icon.png">

  <!-- Resource Hints & Typography: Inter & Plus Jakarta Sans -->
  <link rel="preconnect" href="https://cdn.tailwindcss.com">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap" rel="stylesheet">

  <!-- Tailwind CSS Engine -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          colors: {{
            asbSurface: {{
              base: '#FFFFFF',
              soft: '#F7F8FA',
              warm: '#FAFAF7',
            }},
            asbNavy: {{
              950: '#071324',
              900: '#0D1B3E',
              800: '#0D2B4E',
              700: '#1B2A4A',
              600: '#2C3E5F',
            }},
            asbGold: {{
              900: '#78350F',
              700: '#B45309',
              600: '#C8960C',
              500: '#C8A951',
              400: '#D4B96A',
              100: '#FEF3C7',
              50: '#FFFBEB',
            }},
          }},
          fontFamily: {{
            sans: ['Inter', '-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'Roboto', 'sans-serif'],
            display: ['"Plus Jakarta Sans"', 'Inter', '-apple-system', 'BlinkMacSystemFont', 'sans-serif'],
            mono: ['"JetBrains Mono"', 'monospace'],
          }},
        }}
      }}
    }}
  </script>

  <style>
    :root {{
      --asb-surface-base: #FFFFFF;
      --asb-surface-soft: #F7F8FA;
      --asb-surface-warm: #FAFAF7;
      --asb-navy: #1B2A4A;
      --asb-navy-dark: #0D1B3E;
      --asb-gold: #C8A951;
    }}
    body {{
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      color: #0F172A;
      background-color: #FFFFFF;
      text-rendering: optimizeLegibility;
      -webkit-font-smoothing: antialiased;
    }}
    .font-display {{
      font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
    }}
    .font-mono {{
      font-family: 'JetBrains Mono', monospace;
    }}
    /* Custom scrollbars */
    ::-webkit-scrollbar {{
      width: 8px;
      height: 8px;
    }}
    ::-webkit-scrollbar-track {{
      background: #F7F8FA;
    }}
    ::-webkit-scrollbar-thumb {{
      background: #CBD5E1;
      border-radius: 4px;
    }}
    ::-webkit-scrollbar-thumb:hover {{
      background: #94A3B8;
    }}
  </style>

  <!-- Schema.org @graph Structured Data (SEO + AEO) -->
  <script type="application/ld+json">
{json_ld_string}
  </script>
</head>"""
